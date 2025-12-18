import random
class RandomNumbers:
    @staticmethod
    def generate_list():
        return [random.randint(0, 100) for _ in range(10)]
numbers = RandomNumbers.generate_list()
print(numbers)
