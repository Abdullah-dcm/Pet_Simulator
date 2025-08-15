
class SmartDevice:
    def __init__(self, device_id):
        self.device_id = device_id
        self.is_on = False

    def toggle(self):
        self.is_on = not self.is_on
        if self.is_on:
            print(f"Device {self.device_id} turned on")
        else:
            print(f"Device {self.device_id} turned off")
class SmartFan(SmartDevice):
    def __init__(self, device_id):
      self.speed = 1
      super().__init__(device_id)
  def __init__(self, device_id):
    self.speed = 1
    super().__init__(device_id)
