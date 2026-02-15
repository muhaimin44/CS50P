def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    letters = 0
    n_list = ['0','1','2','3','4','5','6','7','8','9']
    if len(s) > 6 or len(s)<2:
        return False
    if s[0] in n_list or s[1] in n_list:
        return False

    trigger = 0
    for i in s:
        if i in n_list:
            if trigger == 0:
                if i == '0':
                    return False
            trigger = 1
            continue
        if trigger == 1:
            return False
        letters+=1
        if not i.isupper() and not i.islower():
            return False
    if letters <2:
        return False
    else:
        return True

main()