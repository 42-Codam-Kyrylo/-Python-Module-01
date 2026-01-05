class SecurePlant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def set_height(self, new_height: int):
        if new_height < 0:
            print(
                f"Invalid operation attempted: height {new_height}cm "
                "[REJECTED]"
            )
            return -1
        growth = new_height - self._height
        self._height = new_height
        return growth

    def get_height(self):
        return self._height

    def set_age(self, new_age: int):
        if new_age < 0:
            print(
                f"Invalid operation attempted: age {new_age}days " "[REJECTED]"
            )
            return -1
        self._age = new_age
        return 0

    def get_age(self):
        return self._age

    def get_info(self):
        return f"{self.name.capitalize()} ({self._height}cm, {self._age} days)"


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant_data = [
        {
            "name": "Rose",
            "height": 20,
            "age": 20,
        },
    ]
    plants = []

    for plant in plant_data:
        plants.append(
            SecurePlant(plant["name"], plant["height"], plant["age"])
        )
        print(f"Plant created: {plant["name"]}")

    if plants[0].set_height(25) == -1:
        print("Security: Negative height rejected")
    else:
        print("Height updated: 25cm [OK]")

    if plants[0].set_age(30) == -1:
        print("Security: Negative age rejected")
    else:
        print("Age updated: 30 [OK]")

    print("")
    if plants[0].set_height(-5) == -1:
        print("Security: Negative height rejected")
    else:
        print("Height updated: 25cm [OK]")

    print("")
    for plant in plants:
        print(f"Current plant: {plant.get_info()}")
