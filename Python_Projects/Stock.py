import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 150,
    "AMZN": 185
}

portfolio = {}

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable stocks:")
for stock, price in stock_prices.items():
    print(stock, "- $", price)

print("\nEnter the stock name and quantity.")
print("Type DONE when you finish adding stocks.")

while True:

    stock_name = input("\nEnter stock name: ").strip().upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid whole number.")

if portfolio:

    total_investment = 0

    print("\n====================================")
    print("          PORTFOLIO SUMMARY")
    print("====================================")

    print(f"{'STOCK':<10}{'QUANTITY':<12}{'PRICE':<12}{'VALUE':<12}")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        total_investment += investment

        print(
            f"{stock:<10}{quantity:<12}"
            f"${price:<11.2f}${investment:<11.2f}"
        )

    print("------------------------------------")
    print(f"TOTAL INVESTMENT: ${total_investment:.2f}")

    save_file = input("\nDo you want to save the result? (yes/no): ").lower().strip()

    if save_file == "yes":

        try:
            with open("portfolio_summary.csv", "w", newline="") as file:

                writer = csv.writer(file)

                writer.writerow([
                    "Stock Name",
                    "Quantity",
                    "Price Per Share",
                    "Investment Value"
                ])

                for stock, quantity in portfolio.items():

                    price = stock_prices[stock]
                    investment = price * quantity

                    writer.writerow([
                        stock,
                        quantity,
                        price,
                        investment
                    ])

                writer.writerow([])
                writer.writerow(["TOTAL INVESTMENT", "", "", total_investment])

            print("\nPortfolio saved successfully!")
            print("File name: portfolio_summary.csv")

        except OSError as error:
            print("Unable to save file:", error)

    else:
        print("Portfolio was not saved.")

else:
    print("\nNo stocks were added to your portfolio.")

print("\nThank you for using Stock Portfolio Tracker!")
