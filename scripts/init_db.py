from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from database import get_connection

with (ROOT / "sql/products_seed.csv").open(encoding="utf-8", newline="") as f:
    rows = [
        (int(r["id"]), r["name"], r["price"], int(r["quantity"]))
        for r in csv.DictReader(f)
    ]

connection = get_connection()
cursor = connection.cursor()
try:
    schema = (ROOT / "sql/schema.sql").read_text(encoding="utf-8")
    schema = schema.replace("CREATE TABLE ", "CREATE TABLE IF NOT EXISTS ", 1)
    cursor.execute("SHOW TABLES LIKE 'products'")
    if cursor.fetchone() is None:
        cursor.execute(schema)
    else:
        print("Products table exists; skipped CREATE.")
    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.executemany(
            "INSERT INTO products (id, name, price, quantity) VALUES (%s,%s,%s,%s)",
            rows
        )
        connection.commit()
        print(f"Inserted {len(rows)} sample products.")
    else:
        print(f"Table already contains {count} products; kept existing data.")

    cursor.execute("SELECT id, name, price, quantity FROM products ORDER BY id")
    actual = [(int(r[0]), r[1], str(r[2]), int(r[3])) for r in cursor.fetchall()]
    if actual != rows:
        raise SystemExit("CHECK FAILED: database differs from seed CSV.")
    print("CHECK PASSED: database matches seed CSV.")
except Exception:
    connection.rollback()
    raise
finally:
    cursor.close()
    connection.close()
