def main():
    time = input("What time is it? ")
    c_time = convert(time)
    if c_time>=7 and c_time<=8:
        print('breakfast time')
    elif c_time>=12 and c_time<=13:
        print('lunch time')
    elif c_time>=18 and c_time<=19:
        print('dinner time')

def convert(time):
    t = time.split(':')
    h = float(t[0])
    m = float(t[1])
    return h+m/60

if __name__ == "__main__":
    main()