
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
      
    def check_speed(self, speed):
      self.speed = speed
      print(f"device {self.device_id} has speed {self.speed} ")
      if self.speed == 0 and self.is_on:
        self.toggle

    def toggle(self):
        self.is_on = not self.is_on
        super().toggle()
        print("child class toggle function")

if __name__ == "__main__":
  device_id = "device a"
  fan_id = "smart fan"
  device = SmartDevice(device_id)
  fan = SmartFan(fan_id)  

  device.toggle()

  fan.check_speed(3)


