def main():
    x = input('Greeting: ').lower()
    if x == 'hello':
        print('$0')
        return
    elif x[0] == 'h':
        print('$20')
    else:
        print('$100')

main()