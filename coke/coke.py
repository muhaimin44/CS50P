x = 50
while True:
    print("Amount Due:",x)
    coin = int(input("Insert Coin: "))
    if coin not in [25,10,5]:
        continue
    x -= coin
    if x<=0:
        print("Change Owed:",x*-1)
        break