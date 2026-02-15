import random


def main():
    score = 0
    level = get_level()
    for i in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        for i in range(3):
            print(f"{x} + {y} = ", end='')
            try:
                z = int(input())
                if x+y == z:
                    score +=1
                    break
                else:
                    raise ValueError
            except ValueError:
                if i == 2:
                    print(f"{x} + {y} = {x+y}")
                else:
                    print("EEE")
    print("Score:",score)


def get_level():
    while True:
        try:
            level = int(input("Level:"))
            if level not in [1,2,3]:
                raise ValueError
        except ValueError:
            continue
        return level


def generate_integer(level):
    upper = 10**level-1
    lower = 10**(level-1)
    if lower==1:
        lower = 0
    return random.randint(lower,upper)


if __name__ == "__main__":
    main()

