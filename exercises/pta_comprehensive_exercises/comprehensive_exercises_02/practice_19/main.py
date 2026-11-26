def main():
    color_plant = {
        "red": "Rose",
        "orange": "Poppies",
        "yellow": "Sunflower",
        "green": "Grass",
        "blue": "Bluebells",
        "violet": "Violets"
    }

    n = int(input())
    for _ in range(n):
        color = input().strip()
        if color in color_plant:
            print(f"{color_plant[color]} are {color}.")
        else:
            print(f"I don't know about the color {color}.")


if __name__ == "__main__":
    main()