dicto = {}
while True:
    try:
        x = input().upper()
    except EOFError:
        break
    try:
        temp = dicto[x]
    except KeyError:
        dicto[x] = 1
        continue
    dicto[x] += 1
sorted_dict = dict(sorted(dicto.items()))
for i in sorted_dict.keys():
    print(f"{dicto[i]} {i}")