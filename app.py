
from flask import Flask, render_template_string
from database import get_connection

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>DT066 - Security Lab</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eef2f7;
            margin: 0;
            padding: 40px;
        }
        .container {
            max-width: 1000px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 14px;
            box-shadow: 0 4px 15px #ccc;
        }
        h1 {
            color: #1769aa;
            text-align: center;
        }
        p {
            text-align: center;
            color: #555;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 25px;
        }
        th, td {
            padding: 14px;
            border: 1px solid #ddd;
            text-align: left;
        }
        th {
            background: #1769aa;
            color: white;
        }
        tr:nth-child(even) {
            background: #f2f6fa;
        }
        .status {
            color: green;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>DO AN AN TOAN BAO MAT DT066</h1>
        <p>He thong quan ly va kiem thu bao mat Web</p>
        <p class="status">Ket noi MySQL thanh cong</p>

        <h2>Danh sach san pham</h2>

        <table>
            <tr>
                <th>ID</th>
                <th>Ten san pham</th>
                <th>Gia (VND)</th>
                <th>So luong</th>
            </tr>
            {% for product in products %}
            <tr>
                <td>{{ product[0] }}</td>
                <td>{{ product[1] }}</td>
                <td>{{ "{:,.0f}".format(product[2]) }}</td>
                <td>{{ product[3] }}</td>
            </tr>
            {% endfor %}
        </table>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT id, name, price, quantity FROM products"
        )
        products = cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

    return render_template_string(
        HTML,
        products=products
    )

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
