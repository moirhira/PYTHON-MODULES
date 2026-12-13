#!/usr/bin/env python3

def ft_garden_intro(name: str, height: int, age: int) -> None:
    print("=== Welcome to My Garden ===")
    p_name = name.capitalize()
    print(f"Plant: {p_name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print("=== End of Program ===")


if __name__ == "__main__":
    ft_garden_intro("Rose", 25, 30)
