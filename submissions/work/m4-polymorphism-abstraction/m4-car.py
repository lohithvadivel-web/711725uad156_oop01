class Engine:
    pass


class ElectricMotor:
    pass


class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine
        self.is_running = False

    def start(self):
        self.is_running = True
        if isinstance(self.engine, ElectricMotor):
            return f"{self.brand}: motor humming"
        return f"{self.brand}: engine on"

    def running(self):
        return self.is_running

    def stop(self):
        self.is_running = False
        return f"{self.brand}: engine off"


car = Car("Tata", Engine())
print(car.start())
print(car.running())
print(car.stop())

ev = Car("Nexon EV", ElectricMotor())
print(ev.start())
