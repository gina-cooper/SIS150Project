class SmartLight:
    def __init__(self):
        self.is_on = False
        self.brightness = 0  # Brightness ranges from 0 to 100

    def turn_on(self):
        self.is_on = True
        print("The light is now ON.")

    def turn_off(self):
        self.is_on = False
        print("The light is now OFF.")

    def set_brightness(self, level):
        if 0 <= level <= 100:
            self.brightness = level
            print(f"Brightness set to {self.brightness}%.")
        else:
            print("Error: Brightness must be between 0 and 100.")

    def display_status(self):
        status = "ON" if self.is_on else "OFF"
        print(f"Light Status: {status}")
        print(f"Brightness: {self.brightness}%")
        print("-" * 30)


# Create an object (instance) of the SmartLight class
living_room_light = SmartLight()

# Test the class
living_room_light.display_status()

living_room_light.turn_on()
living_room_light.set_brightness(75)
living_room_light.display_status()

living_room_light.set_brightness(120)   # Invalid brightness
living_room_light.turn_off()
living_room_light.display_status()