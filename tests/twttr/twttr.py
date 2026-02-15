def main():
    message = input("Input: ")
    print("Output:",shorten(message))
def shorten(word):
    output = ''
    for i in word:
        if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u' or i == 'A' or i == 'E' or i == 'I' or i == 'O' or i == 'U':
            continue
        output += i
    return output
if __name__ == '__main__':
    main()