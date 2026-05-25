# ==========================================
#       STOCK PORTFOLIO TRACKER
# ==========================================

# Import stock data from another file
from stock_data import stock_prices

# Store total investment
total_investment = 0

# Store portfolio details
portfolio = []

print("=" * 45)
print("      STOCK PORTFOLIO TRACKER SYSTEM")
print("=" * 45)

# Number of stocks
num_stocks = int(input("\nHow many stocks do you want to add? : "))

# Loop for user input
for i in range(num_stocks):

    print(f"\nEnter Details for Stock {i + 1}")

    stock_name = input("Enter Stock Name: ").upper()
    quantity = int(input("Enter Quantity: "))

    # Check stock availability
    if stock_name in stock_prices:

        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        # Save stock details
        portfolio.append({
            "Stock": stock_name,
            "Price": price,
            "Quantity": quantity,
            "Investment": investment
        })

        print("Stock Added Successfully!")

    else:
        print("Stock Not Found!")

# ==========================================
#             PORTFOLIO SUMMARY
# ==========================================

print("\n" + "=" * 45)
print("           PORTFOLIO SUMMARY")
print("=" * 45)

for item in portfolio:

    print(f"""
Stock Name   : {item['Stock']}
Stock Price  : ${item['Price']}
Quantity     : {item['Quantity']}
Investment   : ${item['Investment']}
---------------------------------------------
""")

print(f"TOTAL INVESTMENT VALUE : ${total_investment}")

# ==========================================
#             SAVE TO FILE
# ==========================================

save = input("\nDo you want to save portfolio details? (yes/no): ").lower()

if save == "yes":

    file = open("portfolio_summary.txt", "w")

    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("=" * 40 + "\n\n")

    for item in portfolio:

        file.write(f"""
Stock Name   : {item['Stock']}
Stock Price  : ${item['Price']}
Quantity     : {item['Quantity']}
Investment   : ${item['Investment']}
----------------------------------------
""")

    file.write(f"\nTOTAL INVESTMENT VALUE : ${total_investment}")

    file.close()

    print("\nPortfolio saved successfully in 'portfolio_summary.txt'")

else:
    print("\nPortfolio not saved.")

print("\nThank You For Using Stock Portfolio Tracker!")