
print("===== STOCK PORTFOLIO TRACKER =====")

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "AMAZON": 190,
    "MSFT": 400
}

print("\nAvailable Stocks:")

for name in stocks:
    print(name, ":", stocks[name])

n = int(input("\nEnter number of stocks: "))

total = 0
details = []

for i in range(n):
    print("\nEnter Stock Details")
    name = input("Enter stock name: ").upper()

    if name in stocks:
        quantity = int(input("Enter quantity: "))
        price = stocks[name]
        investment = price * quantity

        total = total + investment

        print("Stock Name:", name)
        print("Stock Price:", price)
        print("Quantity:", quantity)
        print("Investment:", investment)

        details.append(
            name + " - Quantity: " + str(quantity)
            + ", Investment: " + str(investment)
        )

    else:
        print("Stock not available!")

print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment:", total)

file = open("portfolio.txt", "w")
file.write("STOCK PORTFOLIO SUMMARY\n")

for item in details:
    file.write(item + "\n")

file.write("\nTotal Investment: " + str(total))
file.close()

print("Portfolio details saved successfully!")
print("Thank you for using Stock Portfolio Tracker!")
