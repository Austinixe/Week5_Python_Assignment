# Activity 1: Superhero Classes
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        return f"I am {self.name}, protector of {self.city}!"

    def use_power(self):
        return f"{self.name} uses {self.power}!"

class FlyingHero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)
        self.flight_speed = flight_speed

    def use_power(self):
        return f"{self.name} soars through the skies at {self.flight_speed} km/h using {self.power}!"

class StrongHero(Superhero):
    def __init__(self, name, power, city, strength_level):
        super().__init__(name, power, city)
        self.strength_level = strength_level

    def use_power(self):
        return f"{self.name} lifts buildings with strength level {self.strength_level}!"

# Activity 2: Polymorphism Challenge
hero1 = FlyingHero("SkyGuardian", "Wind Control", "Lagos", 750)
hero2 = StrongHero("IronFist", "Super Strength", "Abuja", 100)

print(hero1.introduce())
print(hero1.use_power())

print(hero2.introduce())
print(hero2.use_power())
