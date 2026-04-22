class Vehicle:
    def __init__(self, name):
        self.name = name

    def drive(self):
        raise NotImplementedError("Subclass must implement abstract method")


class BMW(Vehicle):
    def drive(self):
        return f"{self.name} drives smoothly with luxury comfort."


class Ferrari(Vehicle):
    def drive(self):
        return f"{self.name} drives with blazing speed and sporty handling."


# Example usage
vehicles = [BMW("BMW X5"), Ferrari("Ferrari F8")]

for v in vehicles:
    print(v.drive())