stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "AMZN": 200,
    "MSFT": 300
}

total_investment = 0

while True:

    stock = input("Enter stock name: ").upper()

    if stock in stocks:

        quantity = int(input("Enter quantity: "))

        price = stocks[stock]
        investment = quantity * price

        print("Stock:", stock)
        print("Quantity:", quantity)
        print("Price:", price)
        print("Investment:", investment)

        total_investment = total_investment + investment

    else:
        print("Stock not found!")

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice == "no":
        break

print("Total Portfolio Investment:", total_investment)
