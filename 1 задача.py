import math

class Cylinder:
    def __init__(self, radius, height):
        self.set_radius(radius)
        self.set_height(height)

    # ГЕТЕР для радіуса
    def get_radius(self):
        return self.__radius

    # СЕТЕР для радіуса з перевіркою
    def set_radius(self, radius):
        if radius <= 0:
            raise ValueError("Радіус повинен бути більше 0!")
        self.__radius = radius

    # ГЕТЕР для висоти
    def get_height(self):
        return self.__height

    # СЕТЕР для висоти з перевіркою
    def set_height(self, height):
        if height <= 0:
            raise ValueError("Висота повинна бути більше 0!")
        self.__height = height

    # Метод обчислення об'єму
    def calculate_volume(self):
        return math.pi * self.__radius ** 2 * self.__height

try:
    r = float(input("Введіть радіус: "))
    h = float(input("Введіть висоту: "))

    cylinder = Cylinder(r, h)
    volume = cylinder.calculate_volume()

    print("Об'єм циліндра:", volume)

except ValueError as e:
    print("Помилка:", e)