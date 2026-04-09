from sqlalchemy import create_engine, text
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SQL_FILE = BASE_DIR / "sql" / "transform_data.sql"

engine = create_engine("mysql+mysqlconnector://root:@127.0.0.1/etl_sales_db")

def run_transformation():
	print("Start proccess transformation...")

	try:
		with open(SQL_FILE, 'r') as f:
			queries = f.read().split(';')

		with engine.begin() as conn:
			for query in queries:
				clean_query = query.strip()
				if clean_query:
					conn.execute(text(clean_query))

		print("--- SUCCESS ---")
		print("Data berhasil dibersihkan dan dipindah ke tabel")

	except Exception as e:
		print(f"Gagal menjalankan transformari: {e}")

if __name__ == "__main__":
	run_transformation()
