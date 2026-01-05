def display_plant_information(name: str, height: int, age: int) -> None:
    print("=== Welcome to My Garden ===")
    print(f"Plant: {name} \nHeight: {height} \nAge: {age}")


if __name__ == "__main__":
    display_plant_information("beauty", 56, 18)
