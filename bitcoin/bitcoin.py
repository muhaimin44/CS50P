import sys
import requests
if len(sys.argv)<2:
    sys.exit("Missing command-line argument")
try:
    coins = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=bc5c1686199cba8c71da90deb56bf0c2c42155aa420352db66760726ec826060")
content = response.json()
price = float(content['data']['priceUsd'])
total = price * coins
print(f"${total:,.4f}")