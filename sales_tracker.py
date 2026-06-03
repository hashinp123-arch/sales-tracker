sales_data = []

def add_sale(client, amount, month):
    sales_data.append({
        "client": client,
        "amount": amount,
        "month": month
    })
    print(f"Added: {client} — {amount} PLN in {month}")

def show_all_sales():
    print("\n========= ALL SALES =========")
    total = 0
    for sale in sales_data:
        print(f"{sale['month']:12} | {sale['client']:15} | {sale['amount']} PLN")
        total += sale['amount']
    print(f"TOTAL REVENUE: {total} PLN\n")

def best_month():
    months = {}
    for sale in sales_data:
        m = sale['month']
        months[m] = months.get(m, 0) + sale['amount']
    best = max(months, key=months.get)
    print(f"Best Month: {best} — {months[best]} PLN")

add_sale("Client A", 5000, "January")
add_sale("Client B", 8000, "January")
add_sale("Client C", 3000, "February")
add_sale("Client D", 12000, "February")
add_sale("Client E", 6500, "March")

show_all_sales()
best_month()
