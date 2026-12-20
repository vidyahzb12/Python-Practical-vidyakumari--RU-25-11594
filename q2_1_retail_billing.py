# Name: Your Name | Roll No: Your RollNo | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System
import math
from datetime import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Laptop", "price": 45000.0, "stock": 5, "category": "Electronics"},
    "P102": {"name": "Mouse", "price": 500.0, "stock": 50, "category": "Electronics"},
    "P103": {"name": "Notebook", "price": 60.0, "stock": 200, "category": "Stationery"},
    "P104": {"name": "Pen Pack", "price": 120.0, "stock": 100, "category": "Stationery"},
    "P105": {"name": "Rice 5kg", "price": 350.0, "stock": 40, "category": "Grocery"},
}
promo_categories = {"Stationery", "Grocery"}

print("--- INVENTORY ---")
for code, item in inventory.items():
    print(f"{code}: {item['name']:<10} Rs.{item['price']:>9.2f}  stock={item['stock']}")

cart = []                 # list of dicts
purchased_categories = set()
print("\nEnter product code and quantity (type 'done' to finish)")
while True:
    code = input("Product code: ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("Invalid code."); continue
    qty = int(input("Quantity: "))
    if qty <= 0 or qty > inventory[code]["stock"]:
        print("Invalid quantity / insufficient stock."); continue
    inventory[code]["stock"] -= qty
    item = inventory[code]
    cart.append({"name": item["name"], "qty": qty, "price": item["price"]})
    purchased_categories.add(item["category"])

if not cart:
    print("Cart empty."); raise SystemExit

subtotal = sum(bu.line_total(c["price"], c["qty"]) for c in cart)
rate = bu.tiered_discount(subtotal)
discount = round(subtotal * rate, 2)
taxable = subtotal - discount
gst = bu.add_gst(taxable)
grand = math.ceil(taxable + gst)

print("\n" + "=" * 49)
print(f"INVOICE   {datetime.now():%d-%m-%Y %H:%M:%S}")
print("=" * 49)
print(f"{'Item':<20}{'Qty':>5}{'Price':>10}{'Total':>12}")
for c in cart:
    print(bu.format_line(c["name"], c["qty"], c["price"]))
print("-" * 49)
print(f"{'Subtotal':<35}{subtotal:>12.2f}")
print(f"{'Discount (' + str(int(rate*100)) + '%)':<35}{-discount:>12.2f}")
print(f"{'GST (18%)':<35}{gst:>12.2f}")
print(f"{'GRAND TOTAL (rounded up)':<35}{grand:>12.2f}")
print("=" * 49)
print("Categories purchased    :", purchased_categories)
print("Promo categories bought :", purchased_categories & promo_categories)
print("Promo not yet tried     :", promo_categories - purchased_categories)
