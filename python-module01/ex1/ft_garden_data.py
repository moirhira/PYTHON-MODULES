class plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self.age = age

    def describe(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")



def ft_garden_data():
    print("=== Garden Plant Registry ===")
    rose = plant("rose", 25, 30)
    rose.describe();
    sunflower = plant("sunflower", 80, 45)
    sunflower.describe();
    cactus = plant("cactus", 15, 120)
    cactus.describe();

if __name__ == "__main__":
    ft_garden_data();
