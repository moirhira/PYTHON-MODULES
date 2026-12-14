class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name.capitalize()
        self._height = height
        self._age = age

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, {self._age} days old")

    def grow(self, growth_amount: float) -> None:
        self._height += growth_amount

    def age(self) -> None:
        self._age += 1


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("rose", 25.0, 30)
    i_height = rose._height
    rose.show()
    for i in range(1, 8, 1):
        print(f"=== Day {i} ===")
        rose.grow(0.8)
        rose.age()
        rose.show()
    print(f"Growth this week: {round(rose._height - i_height, 1)}cm")


if __name__ == "__main__":
    ft_plant_growth()
