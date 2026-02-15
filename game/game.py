from random import randint
while True:
    try:
        n = int(input("Level: "))
    except ValueError:
        continue
    break
number = randint(1,n)

while True:
    try:
        x = int(input("Guess: "))
    except ValueError:
        continue
    if x<1:
        continue
    if x>number:
        print("Too large!")
    elif x < number:
        print("Too small!")
    elif x == number:
        print("Just right!")
        break