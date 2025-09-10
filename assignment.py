# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Child class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # call parent constructor
        self.storage = storage
        self.battery = battery

    # Method to simulate calling
    def make_call(self, number):
        print(f"{self.device_info()} is calling {number}...")

    # Method to check battery
    def check_battery(self):
        print(f"Battery level: {self.battery}%")

    # Encapsulation example: private method
    def __update_storage(self, used_space):
        self.storage -= used_space

    # Public method that uses encapsulation
    def install_app(self, app_size):
        if app_size <= self.storage:
            self.__update_storage(app_size)
            print(f"App installed! Remaining storage: {self.storage}GB")
        else:
            print("Not enough storage!")
