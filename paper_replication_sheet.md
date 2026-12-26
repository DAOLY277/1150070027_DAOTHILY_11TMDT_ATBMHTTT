# DT066 – PHIẾU PHÂN TÍCH BÀI BÁO VÀ XÁC ĐỊNH PHẠM VI TÁI LẬP

## 1. Thông tin bài báo

- **Tên bài báo:** Software security in practice: knowledge and motivation.
- **Tác giả:** Hala Assal, Srivathsan G. Morkonda, Muhammad Zaid Arif, Sonia Chiasson.
- **Tạp chí:** Journal of Cybersecurity.
- **Tập và số:** 11(1).
- **Năm xuất bản:** 2025.
- **Mã bài báo:** tyaf005.
- **DOI:** https://doi.org/10.1093/cybsec/tyaf005.

**Căn cứ xếp hạng:** Journal of Cybersecurity được SCImago ghi nhận Q1 năm 2024 trong ngành Computer Science (miscellaneous). Đây là xếp hạng của tạp chí theo năm và ngành, không phải xếp hạng riêng của bài báo. Báo cáo đính kèm ảnh bảng xếp hạng làm minh chứng.

## 2. Bài toán nghiên cứu

Bài báo xem xét cách lập trình viên tiếp thu kiến thức bảo mật phần mềm và những yếu tố thúc đẩy hoặc cản trở họ áp dụng các thực hành bảo mật.

Vấn đề cần phân biệt là việc có kiến thức bảo mật và việc áp dụng kiến thức đó vào công việc. Một lập trình viên có thể hiểu tầm quan trọng của bảo mật nhưng chưa chủ động thực hiện các biện pháp bảo vệ.

Hai câu hỏi nghiên cứu chính được diễn giải như sau:

- **RQ1:** Lập trình viên tiếp thu kiến thức liên quan đến bảo mật phần mềm bằng những cách nào?
- **RQ2:** Những động lực nào khiến lập trình viên áp dụng các thực hành bảo mật phần mềm?

Bài báo nghiên cứu yếu tố con người trong bảo mật phần mềm; không đề xuất mô hình phân loại SQL Injection.

## 3. Phương pháp và quy trình nghiên cứu gốc

### 3.1 Phương pháp

Nghiên cứu sử dụng phương pháp định tính, thu thập dữ liệu bằng phỏng vấn bán cấu trúc với 13 lập trình viên chuyên nghiệp.

Dữ liệu được phân tích theo Grounded Theory, gồm ba giai đoạn:

- **Mã hóa mở:** gán mã cho các ý hoặc chủ đề trong dữ liệu.
- **Mã hóa trục:** nhóm mã và tìm quan hệ giữa các nhóm.
- **Mã hóa chọn lọc:** tích hợp các nhóm thành cách giải thích tổng thể.

### 3.2 Pipeline nghiên cứu

Quy trình có thể tóm tắt:

1. Xác định câu hỏi nghiên cứu và thiết kế nội dung phỏng vấn.
2. Tuyển chọn người tham gia.
3. Thực hiện phỏng vấn bán cấu trúc.
4. Chuẩn bị và đọc dữ liệu phỏng vấn.
5. Mã hóa mở để nhận diện các ý chính.
6. Mã hóa trục để tìm quan hệ giữa các ý.
7. Mã hóa chọn lọc để tích hợp kết quả.
8. Trình bày kết quả về việc học và động lực bảo mật.

Đây là pipeline nghiên cứu con người. Pipeline chạy pytest của đồ án là quy trình thực nghiệm khác.

## 4. Dữ liệu và cách đánh giá của bài báo

### 4.1 Dữ liệu

Dữ liệu nghiên cứu là nội dung phỏng vấn 13 lập trình viên, phản ánh trải nghiệm và quan điểm của người tham gia.

Dữ liệu này khác với:

- Bảng sản phẩm trong MySQL.
- Danh sách đầu vào SQL Injection.
- Tệp CSV ca kiểm thử.
- Log chạy pytest.

Các thành phần trên thuộc thực nghiệm của đồ án DT066.

### 4.2 Cách đánh giá

Bài báo phân tích dữ liệu định tính để xây dựng chủ đề và giải thích mối liên hệ giữa các chủ đề.

Do không xây dựng mô hình phân loại SQL Injection, bài báo không sử dụng Accuracy, Precision, Recall hoặc F1-score để đánh giá một mô hình như vậy.

Khi đối chiếu với đồ án, phải so sánh đúng loại kết quả: kết luận định tính về con người và kết quả kỹ thuật của ứng dụng không phải cùng một thước đo.

## 5. Kết quả nghiên cứu chính

Các kết quả được khái quát thành những nội dung:

1. **Học bảo mật trong ngữ cảnh công việc:** hoạt động thực tế tạo cơ hội tiếp thu kiến thức.
2. **Chia sẻ và hợp tác:** trao đổi kiến thức hỗ trợ quá trình học.
3. **Kiến thức và động lực:** hai yếu tố có mối liên hệ trong việc thực hành bảo mật.
4. **Điều kiện thực hiện:** nguồn lực, sự hỗ trợ và nhận thức trách nhiệm có thể ảnh hưởng đến việc áp dụng bảo mật.

Đồ án lựa chọn nội dung thứ nhất làm cơ sở thiết kế lab thực hành. Việc lựa chọn này không đồng nghĩa với việc đã kiểm chứng lại toàn bộ kết quả của bài báo.

## 6. Giả định và phạm vi vận dụng

Các giả định dưới đây thuộc thiết kế đồ án:

- Lab có thể minh họa sự khác nhau giữa truy vấn có lỗi và truy vấn được bảo vệ.
- Bộ ca kiểm thử được xây dựng phù hợp với chức năng tìm kiếm sản phẩm.
- Các phiên bản được so sánh trên cùng dữ liệu và điều kiện.
- Kết quả mong đợi được xác định trước khi chạy.
- Người thực hiện có quyền kiểm thử trên môi trường cục bộ.

Đồ án không mặc định rằng hoàn thành lab sẽ làm tăng kiến thức hoặc động lực của người học. Muốn kết luận điều đó cần một thiết kế đánh giá người học riêng.

## 7. Hạn chế và những điểm cần xem xét khi tái lập

### 7.1 Các giới hạn và hướng nghiên cứu tiếp theo từ bài báo

1. **Dữ liệu tự thuật:** lời kể có thể khác thực tế.
2. **Phạm vi nghề nghiệp:** kết quả không mặc nhiên áp dụng cho mọi nhóm lập trình viên.
3. **Phạm vi địa lý:** tổ chức được nghiên cứu đều ở Bắc Mỹ.
4. **Mức độ phổ biến:** cần nghiên cứu định lượng bổ sung.
5. **Hiệu quả hoạt động học:** cần thực nghiệm so sánh thêm.

Tác giả dừng tuyển người sau khi đạt bão hòa dữ liệu; không nên mặc định mẫu 13 người là sai phương pháp.

### 7.2 Ý nghĩa đối với đồ án DT066

| Điểm cần xem xét | Cách xử lý trong đồ án |
|---|---|
| Khác biệt giữa lời kể và hành vi | Phân biệt nhận xét người học với kết quả chương trình |
| Khác biệt về đối tượng | Không suy rộng từ lập trình viên chuyên nghiệp sang sinh viên |
| Khác biệt về bối cảnh | Nêu rõ giới hạn của lab trong môn học |
| Chưa đo mức độ phổ biến | Không dùng kết quả một lab để kết luận cho cộng đồng |
| Chưa đánh giá hiệu quả đào tạo | Không dùng tỷ lệ test PASS để khẳng định người học tiến bộ |

### 7.3 Giới hạn tái lập của đồ án

Đồ án chưa thu thập lại dữ liệu phỏng vấn, chưa thực hiện lại quy trình mã hóa và chưa đo thay đổi động lực của người học.

Phần kỹ thuật hiện tại là vận dụng cơ sở nghiên cứu để thiết kế thực nghiệm. Nó chưa đủ để tự khẳng định đã tái lập trực tiếp nghiên cứu gốc.

## 8. Ánh xạ bài báo với đồ án DT066

| Thành phần | Bài báo gốc | Đồ án DT066 |
|---|---|---|
| Trọng tâm | Kiến thức và động lực bảo mật | Hành vi bảo mật của ứng dụng |
| Đối tượng | Lập trình viên | Lab Flask/MySQL |
| Dữ liệu | Phỏng vấn | Sản phẩm giả lập, ca kiểm thử, log |
| Phương pháp | Phân tích định tính | Thực nghiệm phần mềm |
| Nội dung vận dụng | Học trong ngữ cảnh thực tế | Quan sát lỗi, sửa lỗi, kiểm thử |
| Cách đánh giá | Phân tích chủ đề | Attack test pass rate, coverage, latency |
| Kết quả | Nhận định về con người | Kết quả kỹ thuật trong phạm vi bộ test |

**Phần được vận dụng:** ý tưởng gắn việc học bảo mật với tình huống thực hành.

**Phần chưa tái lập:** dữ liệu phỏng vấn, quy trình mã hóa và kết luận về động lực.

Việc đáp ứng yêu cầu “tái lập có chọn lọc” cần được xác định theo phạm vi giảng viên chấp thuận.

## 9. Câu hỏi và giả thuyết của đồ án

### 9.1 Câu hỏi nghiên cứu

- **RQ-DT1:** Phiên bản Vulnerable có biểu hiện SQL Injection với các ca đã chọn không?
- **RQ-DT2:** Phiên bản Secure có đáp ứng tiêu chí bảo vệ và duy trì chức năng hợp lệ không?
- **RQ-DT3:** Kết quả và thời gian phản hồi có ổn định qua ít nhất ba lần chạy không?

### 9.2 Giả thuyết cần kiểm chứng

- **H1:** Ít nhất một ca tấn công làm thay đổi kết quả của baseline ngoài dự kiến chức năng.
- **H2:** Phiên bản Secure đáp ứng tiêu chí bảo vệ với các ca tấn công được kiểm thử.
- **H3:** Phiên bản Secure trả đúng kết quả cho các ca chức năng và ca biên theo đặc tả.

Đây là giả thuyết, chưa phải kết quả đã đạt.

## 10. Thiết kế thực nghiệm dự kiến

### 10.1 Các phiên bản

- **Baseline Vulnerable:** ghép trực tiếp đầu vào vào câu SQL.
- **Secure:** sử dụng truy vấn tham số, giới hạn độ dài và xử lý ký tự đặc biệt của LIKE.

Để phân tích đóng góp từng biện pháp, bổ sung cấu hình chỉ dùng truy vấn tham số và so sánh với cấu hình bảo vệ đầy đủ. Đây là phân tích loại bỏ thành phần, không bắt buộc phải xây dựng một giao diện ứng dụng mới.

### 10.2 Dữ liệu

Bộ kiểm thử gồm đầu vào hợp lệ, đầu vào tấn công và ca biên. Mỗi ca ghi mã, nhóm, đầu vào, hành vi mong đợi và nguồn.

Các tình huống tham khảo WebGoat được đánh dấu riêng với ca tự thiết kế. Nếu sử dụng một nhóm ca để điều chỉnh chương trình, cần giữ nhóm đánh giá riêng để hạn chế thiên lệch.

### 10.3 Quy trình

1. Chuẩn bị database và dữ liệu cố định.
2. Kiểm tra cấu hình môi trường.
3. Chạy cùng bộ ca trên các phiên bản.
4. Lưu kết quả từng ca và thời gian.
5. Lặp lại ít nhất ba lần.
6. Tổng hợp, phân tích lỗi và mức biến động.

## 11. Chỉ số và kết quả mục tiêu

| Chỉ số | Cách hiểu |
|---|---|
| Attack test pass rate | Tỷ lệ ca tấn công đáp ứng tiêu chí bảo vệ |
| Functional test pass rate | Tỷ lệ ca chức năng đạt kết quả mong đợi |
| Code coverage | Mức bao phủ mã khi thực thi test |
| Latency | Thời gian phản hồi theo phương pháp đo được mô tả |
| Độ ổn định | Mức nhất quán qua các lần chạy |

Không dùng tổng số pytest PASS thay cho tỷ lệ bảo vệ. Một test xác nhận lỗ hổng có thể PASS khi baseline bị khai thác đúng dự kiến.

Kết quả mục tiêu gồm:

- Tái hiện được lỗ hổng của baseline.
- Kiểm chứng hành vi của phiên bản Secure.
- Xác nhận chức năng tìm kiếm hợp lệ.
- Có log, CSV và số liệu qua ba lần chạy.
- Cho phép người khác chạy lại theo README.

Số liệu sẽ được cập nhật sau thực nghiệm, không điền trước.

## 12. Đóng góp riêng và giới hạn

Đóng góp dự kiến của DT066 là một lab có hai phiên bản, bộ ca kiểm thử có nguồn, kiểm thử tự động và quy trình so sánh có thể chạy lại.

Phạm vi đánh giá giới hạn ở ứng dụng và bộ ca đã lựa chọn. Kết quả tốt không chứng minh ứng dụng an toàn trước mọi lỗ hổng.

Đồ án cũng chưa chứng minh hiệu quả đào tạo. Nếu bổ sung đánh giá người học, phải xác định phương pháp, dữ liệu và tiêu chí riêng.

## 13. Kết luận

Bài báo được sử dụng làm cơ sở nghiên cứu về việc học và thực hành bảo mật phần mềm. Đồ án DT066 vận dụng ý tưởng học trong ngữ cảnh để xây dựng lab SQL Injection trên Flask/MySQL.

Phần phân tích bài báo được hoàn thiện trước thực nghiệm. Các kết luận về hiệu quả bảo vệ, chức năng và chi phí thực thi chỉ được đưa ra sau khi có dữ liệu kiểm chứng.

## Tài liệu tham khảo

[1] Assal, H., Morkonda, S. G., Arif, M. Z., & Chiasson, S. (2025). Software security in practice: knowledge and motivation. Journal of Cybersecurity, 11(1), tyaf005. https://doi.org/10.1093/cybsec/tyaf005.

[2] SCImago Journal & Country Rank. Journal of Cybersecurity. Xếp hạng năm 2024, ngành Computer Science (miscellaneous). https://www.scimagojr.com/journalsearch.php?q=21100855505&tip=sid.