class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def display_plant_information(self):
        print(
            f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"
        )


if __name__ == "__main__":
    rose = Plant("rose", 25, 30)
    sunflower = Plant("sunflower", 80, 45)
    cactus = Plant("cactus", 15, 120)

    plants = [rose, sunflower, cactus]

    print("=== Garden Plant Registry ===")
    for plant in plants:
        plant.display_plant_information()
