class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self, new_height: int):
        growth = new_height - self.height
        self.height = new_height
        return growth

    def new_age(self, new_age: int):
        self.age = new_age

    def get_info(self):
        return f"{self.name.capitalize()} ({self.height}cm, {self.age} days)"


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    plant_data = [
        {
            "name": "Rose",
            "height": 25,
            "age": 30,
        },
        {
            "name": "Oak",
            "height": 200,
            "age": 365,
        },
        {
            "name": "Cactus",
            "height": 5,
            "age": 90,
        },
        {
            "name": "Sunflower",
            "height": 80,
            "age": 45,
        },
        {
            "name": "Fern",
            "height": 15,
            "age": 120,
        },
    ]
    plants = []

    for plant in plant_data:
        plants.append(Plant(plant["name"], plant["height"], plant["age"]))

    for plant in plants:
        print(f"Created: {plant.get_info()}")

    print(f"\nTotal plants created: {len(plants)}")
