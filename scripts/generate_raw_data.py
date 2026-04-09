import random
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy import create_engine

engine = create_engine("mysql+mysqlconnector://root:@127.0.0.1/etl_sales_db")


products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Webcam", "Heaset"]
data = []

print("Generating 1000 diry records...")

for i in range(1000):
	p_name = random.choice(products)
	if random.random() < 0.1:
		p_name = None

	price = random.randint(100000, 2000000)
	rand_val = random.random()
	if rand_val < 0.05:
		price = price * 20
	elif rand_val < 0.10:
		price = -50000
	elif rand_val < 0.15:
		price = 0

	qty = random.randint(1, 5)
	if random.random() < 0.05:
		qty = 0

	dt = datetime.now() - timedelta(days=random.randint(0, 60))

	user_id = random.randint(1, 100)

	data.append({
		"user_id": user_id,
		"product": p_name,
		"price": price,
		"quantity": qty,
		"transaction_date": dt.date()
	})

df = pd.DataFrame(data)

df_duplicates = df.sample(50)
df = pd.concat([df, df_duplicates], ignore_index=True)


try:
	df.to_sql('raw_transactions', con=engine, if_exists='append', index=False)
	print(f"Sukses! {len(df)} baris data kotor berhasil masuk ke table 'raw_transactions'.")
except Exception as e:
	print(f"Gagal:{e}")
