# Nguồn WebGoat và dữ liệu kiểm thử DT066

## 1. Nguồn công cụ

- Công cụ: OWASP WebGoat.
- Trang dự án: https://owasp.org/www-project-webgoat/
- Kho mã nguồn: https://github.com/WebGoat/WebGoat
- Trang phát hành: https://github.com/WebGoat/WebGoat/releases
- File đang sử dụng: webgoat-2026.4.jar.
- Phiên bản theo tên file: 2026.4; cần đối chiếu bản phát hành.
- Ngày tải: chưa ghi nhận.
- Giấy phép công bố trong COPYRIGHT.txt của nhánh main:
  GPL-2.0-or-later; cần đối chiếu bản phát hành đang sử dụng.
- Nguồn giấy phép:
  https://github.com/WebGoat/WebGoat/blob/main/COPYRIGHT.txt

## 2. Môi trường thực hành

- Chạy file JAR bằng Java trên Windows.
- Địa chỉ truy cập: http://127.0.0.1:8080/WebGoat
- Bài học lựa chọn: SQL Injection (intro).
- Phạm vi thực hành: môi trường cục bộ.

## 3. Kiểm tra file

- Thuật toán checksum: SHA256.
- Kết quả lưu tại: webgoat/checksum-sha256.txt.
- File được kiểm tra: webgoat-2026.4.jar.
- Giá trị SHA256:
  846DD1D60692558FCAB42627E561DB2DD22D49FED1EEAC68B6CBEA088BF13E00
- Checksum được tính từ file đang sử dụng.
-Đã đối chiếu SHA-256 của file đang sử dụng với giá trị công bố tại Assets trên GitHub Releases; kết quả trùng khớp hoàn toàn.

## 4. Bộ dữ liệu kiểm thử Flask

- File: data/test_cases.csv.
- Tổng số ca: 8.
- Ca chức năng thông thường: 5.
- Ca SQL Injection: 1.
- Ca xử lý wildcard: 2.
- Mỗi ca chạy trên Vulnerable và Secure, tạo 16 lượt kiểm thử.

Các cột:
test_id, category, input, expected_vulnerable, expected_secure.

Hai cột expected thể hiện số sản phẩm mong đợi,
không phải số liệu kết quả thực nghiệm.

## 5. Nguồn gốc các ca kiểm thử

Các ca hiện được quản lý trong dự án DT066.
Chưa có bằng chứng xác định từng ca được trích từ WebGoat.

WebGoat được dùng để tham khảo cơ chế và tình huống SQL Injection.
Không coi CSV hiện tại là bộ dữ liệu do OWASP phát hành.
Nguồn cụ thể của từng ca sẽ được bổ sung khi xác nhận.

## 6. Kiểm tra ban đầu

- Lệnh:
  python -m pytest tests/test_csv.py -v --junitxml=reports/csv_baseline.xml
- Kết quả quan sát: 16 passed.
- Tổng thời gian pytest: 3,10 giây.
- Báo cáo: reports/csv_baseline.xml.

Đây là một lần kiểm tra ban đầu, chưa thay thế thí nghiệm ba lần.
Tổng thời gian pytest không phải latency từng yêu cầu.
Hai ca wildcard không được tự động tính là ca SQL Injection.