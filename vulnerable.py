
from flask import Flask, request, render_template_string
from database import get_connection

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>DT066 - Vulnerable Lab</title>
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
        h1 { color: #ba2929; }
        input {
            padding: 12px;
            width: 65%;
        }
        button {
            padding: 12px 20px;
            background: #ba2929;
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
            background: #ba2929;
            color: white;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>DT066 - VULNERABLE VERSION</h1>
    <p>Phong thi nghiem SQL Injection</p>

    <form method="GET" action="/search">
        <input type="text" name="q"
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

    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Truy van co tinh khong an toan
        query = (
            "SELECT id, name, price, quantity "
            "FROM products WHERE name LIKE '%"
            + keyword + "%'"
        )

        cursor.execute(query)
        products = cursor.fetchall()

    except Exception:
        products = []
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
