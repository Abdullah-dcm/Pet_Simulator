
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

# Example usage
if __name__ == "__main__":
    device1 = SmartDevice("001")
    device2 = SmartDevice("002")
    
    device1.toggle()  # Turn on device 001
    device2.toggle()  # Turn on device 002
    device1.toggle()  # Turn off device 001
