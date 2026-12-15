import os

TEXT = "Doorstep Museum Day: put one ordinary object by your door with a museum label; today's first visitor must guess why it's famous."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
