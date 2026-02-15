def main():
    while True:
        fraction = input("Fraction: ")
        try:
            percentage = convert(fraction)
        except ValueError:
            continue
        except ZeroDivisionError:
            continue
        break
    print(gauge(percentage))

def convert(fraction):
    fraction = fraction.strip().split('/')
    x = int(fraction[0])
    y = int(fraction[1])
    if y == 0:
        raise ZeroDivisionError
    percentage = round(x/y*100)
    if x>y:
        raise ValueError
    if percentage<0:
        raise ValueError
    return percentage

def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

if __name__ == '__main__':
    main()