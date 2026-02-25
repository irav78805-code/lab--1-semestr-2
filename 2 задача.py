class WaterIntake:
    def __init__(self, daily_norm, drank_amount):
        self.set_daily_norm(daily_norm)
        self.set_drank_amount(drank_amount)

    # СЕТЕР для денної норми
    def set_daily_norm(self, daily_norm):
        if daily_norm <= 0:
            raise ValueError("Денна норма повинна бути більше 0 мл!")
        self.__daily_norm = daily_norm

    # СЕТЕР для випитої кількості
    def set_drank_amount(self, drank_amount):
        if drank_amount < 0:
            raise ValueError("Випита кількість не може бути від’ємною!")
        self.__drank_amount = drank_amount

    # Метод для обчислення залишку
    def calculate_remaining(self):
        remaining = self.__daily_norm - self.__drank_amount
        return max(0, remaining)

try:
    daily = float(input("Введіть денну норму води (мл): "))
    drank = float(input("Введіть вже випиту кількість води (мл): "))

    water = WaterIntake(daily, drank)
    remaining = water.calculate_remaining()

    print(f"Залишилось випити: {remaining} мл")

except ValueError as e:
    print("Помилка:", e)