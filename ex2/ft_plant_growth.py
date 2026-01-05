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
        return (
            f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"
        )


if __name__ == "__main__":
    rose = Plant("rose", 25, 30)

    print("=== Day 1 ===")
    print(rose.get_info())

    rose.new_age(36)
    growth = rose.grow(31)

    print("=== Day 7 ===")
    print(rose.get_info())
    print(f"Growth this week: +{growth}cm")
