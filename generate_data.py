
from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

products = {
    "Electronics": ["Laptop", "Mobile", "Headphones"],
    "Fashion": ["Shirt", "Shoes", "Jeans"],
    "Furniture": ["Chair", "Table", "Sofa"],
    "Groceries": ["Rice", "Oil", "Snacks"],
    "Accessories": ["Watch", "Bag", "Wallet"]
}

price_ranges = {
    "Electronics": (1000, 60000),
    "Fashion": (500, 5000),
    "Furniture": (2000, 25000),
    "Groceries": (100, 1500),
    "Accessories": (300, 6000)
}

cities = [
    "Hyderabad", "Bangalore", "Chennai",
    "Mumbai", "Delhi", "Pune"
]

payment_methods = [
    "UPI", "Credit Card", "Debit Card", "Cash"
]

records = []

for i in range(1500):

    category = rng.choice(list(products.keys()))
    product = rng.choice(products[category])

    low, high = price_ranges[category]

    quantity = int(rng.integers(1, 6))
    unit_price = int(rng.integers(low, high))
    discount = int(rng.choice([0, 5, 10, 15, 20]))

    revenue = quantity * unit_price * (1 - discount / 100)
    cost = quantity * unit_price * rng.uniform(0.50, 0.75)
    profit = revenue - cost

    date = pd.Timestamp("2026-01-01") + pd.Timedelta(
        days=int(rng.integers(0, 365))
    )

    records.append({
        "Order_ID": f"ORD{i + 1:05d}",
        "Date": date.strftime("%Y-%m-%d"),
        "Category": category,
        "Product": product,
        "City": rng.choice(cities),
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Discount": discount,
        "Revenue": round(revenue, 2),
        "Profit": round(profit, 2),
        "Payment_Method": rng.choice(payment_methods),
        "Customer_Rating": round(rng.uniform(2, 5), 1)
    })

df = pd.DataFrame(records)

df.to_csv(DATA_DIR / "sales_data.csv", index=False)

print("Dataset generated successfully!")
print(f"Total records: {len(df)}")
print(f"Saved to: {DATA_DIR / 'sales_data.csv'}")
