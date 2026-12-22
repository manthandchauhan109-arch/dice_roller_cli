import random

DICE_FACES = {
    1: (
        "[------]\n"
        "[      ]\n"
        "[  0   ]\n"
        "[      ]\n"
        "[------]"
    ),
    2: (
        "[------]\n"
        "[0     ]\n"
        "[      ]\n"
        "[     0]\n"
        "[------]"
    ),
    3: (
        "[------]\n"
        "[0     ]\n"
        "[   0  ]\n"
        "[     0]\n"
        "[------]"
    ),
    4: (
        "[------]\n"
        "[0    0]\n"
        "[      ]\n"
        "[0    0]\n"
        "[------]"
    ),
    5: (
        "[------]\n"
        "[0    0]\n"
        "[   0  ]\n"
        "[0    0]\n"
        "[------]"
    ),
    6: (
        "[------]\n"
        "[0    0]\n"
        "[0    0]\n"
        "[0    0]\n"
        "[------]"
    ),
}


def roll_die():
    return random.randint(1, 6)


def main():
    choice = "y"
    while choice == "y":
        no = roll_die()
        print(DICE_FACES[no])
        choice = input("Press y to roll again and n to exit: ").strip().lower()
        print()


if __name__ == "__main__":
    main()
