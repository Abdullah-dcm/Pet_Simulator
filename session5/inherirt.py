class SmartDevice:
  def __init__(self, device_id):
    self.device_id = device_id
    self.is_on = False

  def toggle(self):
    self.is_on = not self.is_on
    if self.is_on:
      print(f"device{self.device_id}turned on")
    else:
      print(f"device{self.device_id}turned off")





