TRUNCATE TABLE stg_transactions;
TRUNCATE TABLE dim_users;
TRUNCATE TABLE dim_products;
TRUNCATE TABLE fact_transactions;

INSERT INTO stg_transactions (user_id, product, price, quantity, transaction_date)
WITH cleaned_data AS (
	SELECT
		user_id,
		product,
		price,
		quantity,
		transaction_date,
		ROW_NUMBER() OVER (PARTITION BY user_id, product, price, quantity, transaction_date ORDER BY created_at) AS rn
	FROM raw_transactions
	WHERE product IS NOT NULL
		AND price > 0
		AND quantity > 0
)
SELECT user_id, product, price, quantity, transaction_date
FROM cleaned_data
WHERE rn = 1;

INSERT INTO dim_users(user_id)
SELECT DISTINCT user_id FROM stg_transactions;

INSERT INTO dim_products (product_name)
SELECT DISTINCT product FROM stg_transactions;

INSERT INTO fact_transactions (user_id, product_id, price, quantity, total_amount, transaction_date)
SELECT
	s.user_id,
	s.price,
	s.quantity,
	p.product_id,
	(s.price * s.quantity) AS total_amount,
	s.transaction_date
FROM stg_transactions s
JOIN dim_products p ON s.product = p.product_name;

SELECT 'Poses Berhasil!' AS status, COUNT(*) AS jumlah_baris FROM fact_transactions;
