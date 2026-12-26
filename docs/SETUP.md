# DT066 - Huong dan cai dat va tai lap

## 1. Moi truong
- Python 3.12.7
- MySQL 8.0.46
- Windows 11
- Chi tiet: reports/environment.txt
- Phien ban thu vien: requirements-lock.txt

## 2. Cai thu vien
Chay PowerShell tai thu muc goc du an:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
```

## 3. Tao database va nap du lieu
Mo MySQL bang tai khoan quan tri, tu thu muc goc du an.
Dung ten database moi chua ton tai:

```sql
CREATE DATABASE dt066_lab CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE dt066_lab;
source sql/schema.sql
source sql/seed.sql
SELECT COUNT(*) FROM products;
```

Ket qua mong doi: 5 san pham.
Chi chay seed.sql mot lan tren bang rong.

Tao tai khoan ung dung. Thay CHANGE_ME bang mat khau rieng truoc khi chay:

```sql
CREATE USER 'dt066_reader'@'localhost' IDENTIFIED BY 'CHANGE_ME';
GRANT SELECT ON dt066_lab.products TO 'dt066_reader'@'localhost';
```

## 4. Cau hinh ket noi
Tren may moi, tao file .env tai thu muc goc:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=dt066_reader
DB_PASSWORD=CHANGE_ME
DB_NAME=dt066_lab
```

Dien mat khau da tao o buoc 3.
May dang chay du an giu cau hinh .env hien co.
Khong dua .env chua mat khau vao bo nop bai.

## 5. Kiem tra du lieu
```powershell
.\.venv\Scripts\python.exe scripts/init_db.py
```

Mong doi: CHECK PASSED: database matches seed CSV.
Tai khoan ung dung chi can SELECT khi bang va du lieu da duoc quan tri vien tao.

## 6. Chay hai phien ban
Terminal 1:
```powershell
.\.venv\Scripts\python.exe vulnerable.py
```
Truy cap: http://127.0.0.1:5000/search

Terminal 2:
```powershell
.\.venv\Scripts\python.exe secure.py
```
Truy cap: http://127.0.0.1:5001/search

## 7. Chay kiem thu CSV
```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_csv.py -v
```

## 8. Bang chung tai lap da co
- Da tao bang va nap 5 san pham tren database moi dt066_rebuild.
- Log: reports/rebuild_database.txt.
- Chua xac nhan cai moi toan bo ung dung tren may khac.
