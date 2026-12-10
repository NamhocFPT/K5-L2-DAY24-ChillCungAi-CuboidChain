# Báo cáo điểm yếu v0 · Nhóm ChillCungAi

Nguồn: `audit_log_r1.csv` (150 dòng, 112 lỗi tìm thấy sau lượt 3), lịch `schedule.csv`. Người soạn: TV2 (Audit lead).

Phạm vi: L1, L2, L3, L4. Ghi chú L4 vòng 1:

- Bản đầu của `r1_L4_T` lệch 1 frame (hộp gán trên file idx 8, 18, …, 58 nhưng đặt tên s01f09…s01f59). TV4 đã tạo lại task; bản hiện tại đúng frame (số điểm LiDAR trong hộp đạt đỉnh ở đúng idx cả 6 frame).
- `r1_L4_T` có 94/98 hộp bị đổi chỗ l/w và yaw đặt cứng 0 hoặc π, nên trục đầu xe chỉ ngang thân xe (E1 lệch 90°). `checks.py` báo 126 cờ trên 98 hộp (R_SIZE 93, R_HEADING_PCA 14), so với 6 cờ ở `r1_L3_T`.
- `r1_L4_K1` giống hệt `r1_L4_T` (0 thay đổi); `review_L4_K1_TV1.md` kết luận "không phát hiện lỗi". Hai snapshot K1 và bản K2 đầu đều do TV4 xuất từ CVAT trên máy mình (Job 13).
- K2 (TV2) sửa hướng 94 hộp trực tiếp trên CSV (đổi l/w, xoay yaw −90°, giữ nguyên footprint; #1197 đặt +y theo làn ngược chiều) vì CVAT L4 nằm trên máy TV4; giữ 2 Pedestrian TV4 đã thêm. Sau K2: `checks.py` còn 21 cờ, số điểm trong hộp không đổi.

## Bảng 1 · Mã lỗi × tác giả

Đếm mọi lỗi tìm thấy trong phần việc của tác giả (cả lỗi do pre-label để lại mà T chưa sửa).

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng | Trong đó nguồn T / PL / K1 |
|---|---|---|---|---|---|---|---|---|---|---|
| TV1 (L1) | 2 | 12 | 1 | 0 | 1 | 15 | 0 | 1 | 32 | 10 / 21 / 1 |
| TV2 (L2) | 0 | 0 | 0 | 0 | 7 | 1 | 0 | 0 | 8 | 0 / 6 / 2 |
| TV3 (L3) | 0 | 6 | 6 | 0 | 0 | 0 | 0 | 2 | 14 | 7 / 7 / 0 |
| TV4 (L4) | 94 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 96 | 96 / 0 / 0 |
| **Tổng** | 96 | 18 | 7 | 0 | 10 | 16 | 0 | 3 | 150 | 113 / 34 / 3 |

Mức lỗi: nặng 103 (E1 ×94 ở L4 và ×2 ở L1; E5 ≤ 30 m ×5 ở L2 và ×2 ở L4), chính 44, nhẹ 3. Bỏ L4 ra thì L1–L3 có 54 lỗi, nặng 7.

Quy mô phần việc (số hộp r0 → T → K2): L1 151 → 101 → 87; L2 109 → 90 → 95; L3 90 → 75 → 75; L4 82 → 98 → 100.

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

"Gây thêm" là lỗi K2 ghi `nguon_loi = K1` (K1 sửa sai hoặc xóa nhầm).

| Người kiểm (K1) | Phần việc | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TV2 | L1 | 2 | 0 | 1 | 0 | 0 | 3 | 0 | 1 | 7 | 1 |
| TV3 | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| TV4 | L3 | 0 | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 6 | 0 |
| TV1 | L4 | 94 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 96 | 0 |

## Mỗi người một điểm yếu, một hành động

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số kiểm tra |
|---|---|---|---|
| TV1 | E2 chiếm 12/32 lỗi của L1; 9/12 hộp đáy lơ lửng do lấy ngọn bồn cây hoặc mặt làn ngược chiều làm nền | Kiểm đáy hộp ở view Side với điểm mặt đường ngay dưới vật trước khi lưu mọi hộp (ĐX-01) | E2 của L1 ở vòng 2 giảm ≥ 50% (≤ 6) |
| TV2 | E5 chiếm 7/8 lỗi của L2; 5 Cyclist 9–20 m ở s01f44 bị sót (mức nặng) vì pre-label đã lọc Cyclist và T không quét lại camera bên phải/sau | Quét cam07, cam08 tìm Cyclist/Pedestrian ≤ 30 m ở cả 6 frame trước khi xuất snapshot (ĐX-04) | E5 nặng của L2 ở vòng 2 = 0 |
| TV3 | E3 chiếm 6/14 lỗi của L3; khi hạ z để chạm nền thì giữ nguyên h nên cắt mất điểm nóc (40–243 điểm/hộp) | Sau mỗi lần chỉnh z, kiểm không còn điểm của vật nằm trên nắp hộp (ĐX-03) | E3 của L3 ở vòng 2 ≤ 2 |
| TV4 | Khi làm K1 L3 bỏ lọt 6 lỗi, trong đó 5 là E2 (đáy lơ lửng 0,22–0,27 m) mà K2 bắt được; là tác giả L4: task lệch 1 frame ở bản đầu, bản sửa có 94/98 hộp đổi chỗ l/w (trục đầu xe chỉ ngang) | Làm K1 vòng 2 kiểm view Side cho mọi hộp; khi tạo task đối chiếu tên file .bin với mã frame (ĐX-05); trước khi export chạy `checks.py` và xem vạch đỏ chỉ đúng đầu xe | Lỗi E2 bỏ lọt ở lượt K1 vòng 2 ≤ 1; L4 vòng 2 đúng frame và cờ R_SIZE + R_HEADING_PCA ≤ 5 |
| TV1 (vai K1 L4) | K1 L4 bỏ lọt 96/96 lỗi K2 tìm thấy (E1 ×94, E5 ×2), review kết luận 0 lỗi | Chạy `checks.py` trên snapshot T trước khi review, xử lý từng cờ | Mọi cờ của script có kết luận trong audit vòng 2 |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

Chi tiết từng đề xuất trong `cr_form.csv` (trạng thái `cho_duyet`, chờ nhóm duyệt).

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất đổi quy tắc |
|---|---|---|---|
| E2 | 18 (L1 12, L3 6) | R-ChillCungAi-2 chỉ nói "đáy chạm hàng điểm mặt đường", không nói lấy nền ở đâu khi đường có nhiều mức | ĐX-01 |
| E6 | 16 (15 từ pre-label) | R-ChillCungAi-4 chỉ cấm hộp trên "tường, cây, cột điện" chung chung; pre-label sinh Cyclist/Pedestrian ma trên dải bụi cây | ĐX-02 |
| E3 | 7 (L3 6) | R-ChillCungAi-2 dặn "không kéo riêng cạnh đáy" nhưng không yêu cầu kiểm lại h sau khi hạ z | ĐX-03 |
| E5 | 8 (L2 7) | R-ChillCungAi-4 chỉ nói vật xa 30–50 m, không có bước quét vật gần bị pre-label bỏ sót | ĐX-04 |
| E1 | 96 (L4 94) | R-ChillCungAi-1 nói hướng `-y` nhưng không nói `l` là cạnh dọc trục đầu xe; L4 đặt yaw cứng 0/π và đổi chỗ l/w | ĐX-06 |
| Lệch frame (không có mã E) | 6/6 frame L4 | Chưa có quy tắc cách đổi mã frame sang file .bin | ĐX-05 |

## Lưu ý

- L4 chiếm 96/150 dòng: một lỗi quy trình (đặt yaw cứng) nhân lên toàn phần việc và lọt qua K1; đây là lý do K1 cần chạy script trước khi review.
- Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
- Ở L1–L3, 34/54 lỗi có nguồn từ pre-label: bước lọc pre-label (bụi cây, đáy lơ lửng, Cyclist bị lọc mất) là điểm yếu lớn nhất của cả dây chuyền, lớn hơn lỗi của từng người.
- Ca bất đồng ở L2 s01f34: K1 (TV3) xóa hộp 5509 vì cho là bụi cây (E6), K2 (TV4) thêm lại hộp 5563 cùng vị trí vì thấy xe thật ở cam05. Snapshot giữ kết luận của K2; ca này cần coach phân xử trước QC5.
- Báo cáo v1 (nộp cuối buổi) thêm cột "Kết quả vòng 2" và 3 dòng kết luận có số.
