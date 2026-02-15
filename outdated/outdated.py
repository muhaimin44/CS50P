months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
flag = False
while True:
    x = input("Date: ").strip().lower().title()
    if '/' in x:
        splitted = x.split('/')
        try:
            year = int(splitted[2])
            month = int(splitted[0])
            day = int(splitted[1])
        except ValueError:
            continue
        if month>12:
            continue
        if day > 31:
            continue
        break
    elif ',' in x:
        x = x.replace(',','')
        splitted = x.split(' ')
        for i in range(12):
            if months[i] == splitted[0]:
                month = i+1
                day = int(splitted[1])
                year = int(splitted[2])
                if day > 31:
                    continue
                flag = True
                break
            if i == 12:
                continue
        if flag:
            break
    else:
        continue
print(f"{year}-{month:02d}-{day:02d}")