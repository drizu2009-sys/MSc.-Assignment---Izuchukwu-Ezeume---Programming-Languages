## EZEUME, IZUCHUKWU CHINWUBA.
## MATRIC NUMBER: 129C01A002
##
## MSc. Computer Science. 2024/2025.
##
## Program featuring the 4 features of OOP 
## Geared towards solving a problem.
##
##
## Computer program to represent different types of computers in a unified, reusable, and scalable way, while still allowing each to behave differently when needed.
## Program commences below
##
##
#  Base Class (Abstraction + Encapsulation)
class Computer:
    def __init__(self, brand, cpu, ram):
        self.brand = brand
        self.__ram = ram        # Encapsulation (private attribute)
        self.cpu = cpu

    def get_ram(self):          # Controlled access to RAM
        return self.__ram

    def system_type(self):      # Abstract method (to be overridden)
        pass


# Child Classes (Inheritance + Polymorphism)
class Laptop(Computer):
    def __init__(self, brand, cpu, ram, battery_life):
        super().__init__(brand, cpu, ram)
        self.battery_life = battery_life

    def system_type(self):      # Polymorphism
        return "Portable Computer (Laptop)"


class Desktop(Computer):
    def __init__(self, brand, cpu, ram, form_factor):
        super().__init__(brand, cpu, ram)
        self.form_factor = form_factor

    def system_type(self):
        return "Stationary Computer (Desktop)"


class Server(Computer):
    def __init__(self, brand, cpu, ram, rack_units):
        super().__init__(brand, cpu, ram)
        self.rack_units = rack_units

    def system_type(self):
        return "High-performance Server"


# Another Class Using the Computers (Abstraction)
class Network:
    def __init__(self):
        self.devices = []

    def connect_device(self, device):
        self.devices.append(device)

    def show_network_info(self):
        print("🌐 Network Devices:")
        for d in self.devices:
            print(f"- {d.brand} | CPU: {d.cpu} | RAM: {d.get_ram()}GB → {d.system_type()}")


#  Testing the System
laptop = Laptop("Dell", "Intel i7", 16, "8 hours")
desktop = Desktop("HP", "AMD Ryzen 5", 32, "Tower")
server = Server("IBM", "Xeon E5", 128, "4U")

network = Network()
network.connect_device(laptop)
network.connect_device(desktop)
network.connect_device(server)

network.show_network_info()