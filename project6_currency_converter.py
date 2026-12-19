import requests

from_currency = str(
    input("Enter in the currency you'd like to convert from: ")).upper()

to_currency = str(
    input("Enter in the currency you'd like to convert to: ")).upper()

amount = float(input("Enter in the amount of money: "))

response = requests.get(
    f"https://api.exchangerate.fun/latest?base={from_currency}")

print(
    f"{amount} {from_currency} is {amount * response.json()['rates'][to_currency]} {to_currency}")