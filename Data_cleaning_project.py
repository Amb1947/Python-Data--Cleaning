Challenge3.py 
raw_data = ["  john:19", "ALICE: 17 ", "  mArK:22", "sArAh : 15  "]
clean_list = []

for item in raw_data:
    name_part, age_part = item.split(":")
    
    name = name_part.strip().title()
    age = int(age_part.strip())
    
    if age >= 18:
        clean_list.append(f"{name} ({age})")

print(clean_list)
Challenge4.py
raw_products = [
    "  apple | 1.20 |  10 ",
    "BANANA| 0.50|5",
    "  oraNGe | 0.80 |  3 ",
    "grapes | 2.50 |  0 "
]

cleaned_products = []

for item in raw_products:
    name_part, price_part, qty_part = item.split("|")
    
    name = name_part.strip().title()
    price = float(price_part.strip())
    quantity = int(qty_part.strip())
    
    if quantity > 0:
        cleaned_products.append(f"{name} - ${price:.2f} ({quantity} pcs)")

print(cleaned_products)
