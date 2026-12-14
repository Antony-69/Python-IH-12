# Cтворити базовий клас який описує транспорт (Transport).
# Він повинен містити наступні властивості і методи:
# Властивості:
# а. тип пального
# б. колір
# Методи:
# а. переміщення (їде, котиться, пливе, летить)
# б. аварія (подушка безпеки, None, опустити шлюпки, катапультуватись)
#
# Створити об'єкти цього класу для: автомобіля, візка, корабля, літака
# Вивести властивості та викликати методи цих об'єктів.
# Примітка, якщо об'єкт чогось немає, то можна поставити None.
# Наприклад, пальне у візка буде None.

class Transport:
    def __init__(
        self,
        name: str,
        fuel_type: str | None,
        color: str,
        move_action: str,
        accident_action: str | None,
    ):
        self.name = name
        self.fuel_type = fuel_type
        self.color = color
        self.move_action = move_action
        self.accident_action = accident_action

    def move(self) -> str:
        return f"{self.name}: {self.move_action}"

    def accident(self) -> str:
        if self.accident_action is None:
            return f"{self.name}: emergency action — None"
        return f"{self.name}: {self.accident_action}"

    def show_info(self) -> None:
        print(f"=== {self.name} ===")
        print(f"Fuel Type: {self.fuel_type}")
        print(f"Color:        {self.color}")
        print(f"Movement:  {self.move()}")
        print(f"Accident:       {self.accident()}")
        print()


if __name__ == "__main__":
    car = Transport(
        name="Car",
        fuel_type="Petrol",
        color="Red",
        move_action="drives",
        accident_action="airbag",
    )

    cart = Transport(
        name="Cart",
        fuel_type=None,
        color="Brown",
        move_action="rolls",
        accident_action=None,
    )

    ship = Transport(
        name="Ship",
        fuel_type="Diesel",
        color="White",
        move_action="sails",
        accident_action="lower lifeboats",
    )

    plane = Transport(
        name="Plane",
        fuel_type="Aviation Fuel",
        color="Silver",
        move_action="flies",
        accident_action="eject",
    )

    transports = [car, cart, ship, plane]
    for item in transports:
        item.show_info()