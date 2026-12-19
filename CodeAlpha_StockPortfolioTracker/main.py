import csv

# Sample prices are hardcoded for this internship project.
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOGL": 150,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock_name = input("\nEnter stock symbol (or type DONE to finish): ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found. Choose one from the available list.")
        continue

    try:
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue
    except ValueError:
        print("Please enter a whole number for quantity.")
        continue

    price = stock_prices[stock_name]
    investment_value = price * quantity

    portfolio.append({
        "Stock": stock_name,
        "Price": price,
        "Quantity": quantity,
        "Total": investment_value
    })
    total_investment += investment_value

print("\n===== YOUR PORTFOLIO =====")
if not portfolio:
    print("No stocks were added.")
else:
    for item in portfolio:
        print(
            f"{item['Stock']} | Price: ${item['Price']} | "
            f"Quantity: {item['Quantity']} | Value: ${item['Total']}"
        )

print(f"\nTotal investment value: ${total_investment}")

save_choice = input("\nSave this report to portfolio.csv? (yes/no): ").lower().strip()

if save_choice == "yes":
    with open("portfolio.csv", "w", newline="") as file:
        fieldnames = ["Stock", "Price", "Quantity", "Total"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(portfolio)
    print("Portfolio saved successfully as portfolio.csv.")
