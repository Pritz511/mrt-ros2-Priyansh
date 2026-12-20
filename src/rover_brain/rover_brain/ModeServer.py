import rclpy
from rclpy.node import Node
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from std_srvs.srv import Trigger
from rover_interfaces.srv import SetMode

class ModeServer(Node):
	def __init__(self):
		super().__init__('mode_server')
		self.mode = 'IDLE'
		self.check_client = self.create_client(Trigger, '/self_check', callback_group=MutuallyExclusiveCallbackGroup())
		self.create_service(SetMode, '/set_mode', self.on_set_mode)

	async def on_set_mode(self, request, response):
		if request.mode == 'AUTONOMOUS':
			result = await self.check_client.call_async(Trigger.Request())
			if not result.success:
				response.success = False
				response.message = 'self check failed'
				return response
		self.mode = request.mode
		response.success = True
		response.message = f'mode is now {self.mode}'
		return response
		
def main_mode():
	rclpy.init()
	rclpy.spin(ModeServer())
