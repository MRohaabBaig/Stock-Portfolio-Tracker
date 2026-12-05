# Stock Portfolio Tracker

prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 330,
}

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", ", ".join(prices))
print("Type 'done' as the stock name when you're finished.\n")

portfolio = []   # each item: (name, quantity, price, value)
total = 0

while True:
    name = input("Stock name: ").strip().upper()

    if name == "DONE":
        break

    if name not in prices:
        print("  That stock isn't in the price list. Try again.")
        continue

    try:
        quantity = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a whole number.")
        continue

    if quantity <= 0:
        print("  Quantity must be more than zero.")
        continue

    value = prices[name] * quantity
    portfolio.append((name, quantity, prices[name], value))
    total += value
    print(f"  Added {quantity} x {name} = ${value}\n")

if not portfolio:
    print("\nNo stocks entered. Nothing to calculate.")
else:
    print("\n--- Portfolio Summary ---")
    print(f"{'Stock':<8}{'Qty':>6}{'Price':>10}{'Value':>12}")
    for name, quantity, price, value in portfolio:
        print(f"{name:<8}{quantity:>6}{price:>10}{value:>12}")
    print("-" * 36)
    print(f"{'Total investment:':<24}${total}")

    save = input("\nSave this to a file? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("-----------------------\n")
            for name, quantity, price, value in portfolio:
                f.write(f"{name}: {quantity} x ${price} = ${value}\n")
            f.write(f"\nTotal investment: ${total}\n")
        print("Saved to portfolio.txt")