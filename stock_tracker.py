# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:

    stock_name = input("\nEnter stock name (or DONE to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        portfolio[stock_name] = quantity

    else:
        print("Invalid stock name!")

# Portfolio Summary
print("\n===== PORTFOLIO SUMMARY =====")

for stock, quantity in portfolio.items():

    investment = stock_prices[stock] * quantity

    total_investment += investment

    print(f"{stock} : {quantity} shares × ${stock_prices[stock]} = ${investment}")

print(f"\nTotal Investment Value = ${total_investment}")

# Save to file
with open("portfolio.txt", "w") as file:

    file.write("===== STOCK PORTFOLIO SUMMARY =====\n")

    for stock, quantity in portfolio.items():

        investment = stock_prices[stock] * quantity

        file.write(f"{stock} : {quantity} shares = ${investment}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio saved successfully!")