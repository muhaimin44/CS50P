while True:
    fuel = input("Fraction: ").strip().split('/')
    try:
        x = int(fuel[0])
        y = int(fuel[1])
        percentage = round(x/y*100)
    except ValueError:
        continue
    except ZeroDivisionError:
        continue
    if x>y:
        continue
    if percentage<0:
        continue
    break

if percentage < 1:
    print("E")
elif percentage > 99:
    print("F")
else:
    print(f"{percentage}%")