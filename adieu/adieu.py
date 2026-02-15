import inflect
p = inflect.engine()
i = 0
li = []
while True:
    try:
        li.append(input("Name:"))
    except EOFError:
        break
print("\nAdieu, adieu, to", p.join(li))