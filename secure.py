
from flask import Flask, request, render_template_string
from database import get_connection

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>DT066 - Secure Lab</title>
    <style>
        body {
            font-family: Arial;
            background: #eef2f7;
            padding: 40px;
        }
        .container {
            max-width: 950px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
        }
        h1 { color: #17803d; }
        input {
            padding: 12px;
            width: 65%;
        }
        button {
            padding: 12px 20px;
            background: #17803d;
            color: white;
            border: none;
            cursor: pointer;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 25px;
        }
        th, td {
            padding: 12px;
            border: 1px solid #ddd;
            text-align: left;
        }
        th {
            background: #17803d;
            color: white;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>DT066 - SECURE VERSION</h1>
    <p>Phong thi nghiem bao mat SQL Injection</p>

    <form method="GET" action="/search">
        <input type="text" name="q"
               value="{{ keyword }}"
               placeholder="Nhap ten san pham">
        <button type="submit">Tim kiem</button>
    </form>

    <h2>Ket qua tim kiem</h2>

    <table>
        <tr>
            <th>ID</th>
            <th>Ten san pham</th>
            <th>Gia</th>
            <th>So luong</th>
        </tr>

        {% for p in products %}
        <tr>
            <td>{{ p[0] }}</td>
            <td>{{ p[1] }}</td>
            <td>{{ p[2] }}</td>
            <td>{{ p[3] }}</td>
        </tr>
        {% endfor %}
    </table>
</div>
</body>
</html>
"""

@app.route("/")
@app.route("/search")
def search():
    keyword = request.args.get("q", "")
    if len(keyword) > 100:
        return (
            "Input too long. Maximum 100 characters.",
            400
        )
    # Escape ky tu dac biet cua SQL LIKE
    escaped = (
        keyword.replace("\\", "\\\\")
               .replace("%", "\\%")
               .replace("_", "\\_")
    )

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Truy van an toan bang parameterized query
        query = """
            SELECT id, name, price, quantity
            FROM products
            WHERE name LIKE %s
        """

        cursor.execute(query, (f"%{escaped}%",))
        products = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return render_template_string(
        HTML,
        products=products,
        keyword=keyword
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=False
    )

