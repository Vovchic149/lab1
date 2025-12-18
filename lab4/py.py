class MyAnimals:
    pass


a = MyAnimals()
print(type(a))

class MyAnimals:
    def __init__(self, animals, name, age, mass=None):
        print(f"В мене є тваринка {animals}, яку звати {name}, якій {age} років")
        self.animals = animals
        self.name = name
        self.age = age
        self.mass = 0 if mass is None else mass


pet1 = MyAnimals("Рибки", "Неони", 1)
pet2 = MyAnimals("Кіт", "Мурка", 5, 10)
pet3 = MyAnimals(animals="Собака", name="Рекс", age=2)

print(f"pet1: {pet1.animals}, {pet1.name}, {pet1.age} років, маса {pet1.mass} кг")
print(f"pet2: {pet2.animals}, {pet2.name}, {pet2.age} років, маса {pet2.mass} кг")
print(f"pet3: {pet3.animals}, {pet3.name}, {pet3.age} років, маса {pet3.mass} кг")

pet2.name = "Машка"
print(f"Я переіменував тваринку на {pet2.name}, вона важить {pet2.mass} кг")


class MyAnimals:
    def __init__(self, animals, name, age, mass=None):
        self.animals = animals
        self.name = name
        self.age = age
        self.mass = 0 if mass is None else mass

    def speak(self):
        if self.animals == "корова":
            return "Мууу"
        elif self.animals == "качка":
            return "кря-кря"
        return "Не розмовляє"

    def add_one_year(self):
        self.age += 1
        return f"{self.name} прожила ще один рік"


pet = MyAnimals("Кіт", "Мурка", 5)
print(pet.speak())
print(pet.add_one_year())
print(pet.age)


class MyAnimals:
    total_animals = 0
    total_animal_types = set()

    def __init__(self, animals, name, age):
        self.animals = animals
        self.name = name
        self.age = age
        MyAnimals.total_animals += 1
        MyAnimals.total_animal_types.add(animals)


pets = [
    MyAnimals("Кіт", "Мурка", 5),
    MyAnimals("Собака", "Рекс", 2),
    MyAnimals("Рибки", "Гупії", 1),
]

print("Кількість тварин:", MyAnimals.total_animals)
print("Типи тварин:", MyAnimals.total_animal_types)


class MyAnimals:
    def __init__(self, animals, name, age):
        self.animals = animals
        self.name = name
        self.age = age

    @staticmethod
    def call_pet():
        return "Тваринка біжить до нас"


pet = MyAnimals("Кіт", "Мурка", 5)
print(pet.call_pet())
print(MyAnimals.call_pet())


from datetime import datetime

class MyAnimals:
    max_age = 20

    def __init__(self, animals, name, age):
        self.animals = animals
        self.name = name
        self.age = age

    @property
    def years_left(self):
        return self.max_age - self.age

    @property
    def live_until(self):
        return datetime.today().year + self.years_left


pet = MyAnimals("Кіт", "Мурка", 5)
print("Залишилось років:", pet.years_left)
print("Проживе до:", pet.live_until)


class MyAnimals:
    total_objects = 0
    total_from_csv = 0

    def __init__(self, animals, name, age):
        self.animals = animals
        self.name = name
        self.age = int(age)
        MyAnimals.total_objects += 1

    @classmethod
    def from_csv(cls, data):
        cls.total_from_csv += 1
        animals, name, age = data.split(",")
        return cls(animals, name, age)


a1 = MyAnimals.from_csv("Кіт,Мурка,5")
a2 = MyAnimals("Собака", "Рекс", 2)

print(MyAnimals.total_objects)
print(MyAnimals.total_from_csv)


class MyAnimals:
    def __init__(self, animals, name):
        self.animals = animals
        self.name = name
        self._secret = "Це приватний атрибут"
        self.__very_secret = "Супер секрет"

    @property
    def secret(self):
        return self._secret

    @property
    def very_secret(self):
        return self.__very_secret


pet = MyAnimals("Собака", "Рекс")
print(pet.secret)
print(pet.very_secret)


class MyAnimals:
    def __init__(self, animals, name, age):
        self.animals = animals
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.animals} {self.name}, {self.age} років"

    def __repr__(self):
        return f"MyAnimals('{self.animals}', '{self.name}', {self.age})"


pet = MyAnimals("Кіт", "Мурка", 5)
print(pet)
print(repr(pet))


class MyAnimals:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __sub__(self, value):
        if isinstance(value, int):
            self.age += value
            return self.age
        return NotImplemented

    def __gt__(self, other):
        return self.age > other.age

    def __len__(self):
        return len(self.name)


a = MyAnimals("Рекс", 2)
b = MyAnimals("Мурка", 5)

print(a - 1)
print(b > a)
print(len(a))
