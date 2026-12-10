# Session · Day 24

- Mã nhóm: ChillCungAi
- Lớp: K5-L2
- Ngày: 2026-12-10
- Số thành viên: 4 (TV1, TV2, TV3, TV4)

## Danh sách frame

- Nguồn: nhóm tự chọn (được coach cho phép), dữ liệu Data-VF.
- SEED: không dùng ngẫu nhiên. Cách chọn tất định: 24 frame rải đều trong `sequence_01`, chỉ số `round(1 + i·58/23)` với i = 0…23, rồi chia xen kẽ cho 4 phần việc (phần việc m nhận frame thứ m, m+4, m+8…).
- Tệp: `local/frames.txt` (24 dòng, thứ tự như dưới).
- SHA256 danh sách frame: `6e795b944ca2d10f4625a0fc07215af90429e465ffe476e6c02130261f6fd36a`
- CVAT 2.83.0, cvat-sdk 2.83.0.

## Lịch chuyền vòng 1 (`schedule.csv`)

| Phần việc | Frame | T | K1 | K2 |
| --- | --- | --- | --- | --- |
| L1 | s01f01 s01f11 s01f21 s01f31 s01f41 s01f51 | TV1 | TV2 | TV3 |
| L2 | s01f04 s01f14 s01f24 s01f34 s01f44 s01f54 | TV2 | TV3 | TV4 |
| L3 | s01f06 s01f16 s01f26 s01f36 s01f46 s01f56 | TV3 | TV4 | TV1 |
| L4 | s01f09 s01f19 s01f29 s01f39 s01f49 s01f59 | TV4 | TV1 | TV2 |

## Lịch chuyền vòng 2 (`schedule_r2.csv`)

Giữ nguyên tác giả và 6 frame của từng phần việc, đổi chỗ `K1 ↔ K2`, áp dụng `guideline_v1.md` (các đề xuất `ĐX-01` → `ĐX-06` đều đã được Coach duyệt trong `cr_form.csv`) và dùng `ket-qua/checks.py` (10 luật, bổ sung `R_LW_SWAP` theo `ĐX-06`) làm cổng QC trước khi chuyền lượt.

| Phần việc | Frame | T | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- |
| L1 | s01f01 s01f11 s01f21 s01f31 s01f41 s01f51 | TV1 | TV3 | TV2 |
| L2 | s01f04 s01f14 s01f24 s01f34 s01f44 s01f54 | TV2 | TV4 | TV3 |
| L3 | s01f06 s01f16 s01f26 s01f36 s01f46 s01f56 | TV3 | TV1 | TV4 |
| L4 | s01f09 s01f19 s01f29 s01f39 s01f49 s01f59 | TV4 | TV2 | TV1 |

## Ghi chú pre-label và snapshot

- L2 (task CVAT 38): pre-label PointPillars (`best_config.json` Day 14) đã lọc hộp ma (xe ego, Cyclist dọc hàng rào, điểm tin cậy thấp, xe lơ lửng) và chuẩn hóa hướng phương tiện về `-y`: 209 → 109 hộp.
- `r0_L2.csv` lấy từ chính file pre-label đã nạp vào task 38, vì snapshot r0 chưa được xuất từ CVAT trước khi tác giả sửa.
- Chi phí sửa L2 lượt T (r0 → r1_T): 18,6 (xóa 27, thêm 8, sửa 5; giữ 77); vẽ từ đầu 90 → tiết kiệm 79,3%.
- L4: `r0_L4.csv` được tái tạo bằng PointPillars với `d14_116/best_config.json` trên đúng 6 frame L4 sau khi không tìm thấy pre-label gốc trên remote Day 14; cần ghi nhận đây là bản tái tạo nếu coach yêu cầu đối chiếu provenance.
- L4: bản `r1_L4_T` đầu tiên lệch 1 frame (gán trên file idx 8, 18, …, 58); TV4 đã tạo lại task (Job 13) và xuất lại. Quy ước: `s01fXX = sorted(lidar/*.bin)[XX]`, đếm từ 0.
- L4: `r1_L4_K1.csv` và bản `r1_L4_K2.csv` đầu (thêm 2 Pedestrian) do TV4 xuất từ CVAT trên máy mình. K2 (TV2) sửa tiếp trực tiếp trên `r1_L4_K2.csv`, không qua CVAT vì task nằm trên máy TV4: 94 hộp có l < w được đổi chỗ l/w và xoay yaw −90° (giữ nguyên tâm, z, h, footprint; #1197 đặt +y theo làn ngược chiều). `checks.py`: 126 → 21 cờ. Ghi 96 dòng audit lượt 3 (E1 ×94, E5 ×2). CVAT Job 13 chưa có các sửa này; vòng 2 cần nạp lại từ `r1_L4_K2.csv`.
- L2 vòng 2: task CVAT 38 nằm trên máy TV2. Lượt T (TV2) và K1 (TV4) đều chạy trên CVAT máy TV2; các sửa được đề xuất bằng công cụ hỗ trợ (đối chiếu điểm LiDAR và ảnh camera), người phụ trách lượt xác nhận rồi ghi vào CVAT. Cổng QC `checks.py`: r1_L2_K2 32 cờ → r2_L2_T 20 cờ → r2_L2_K1 18 cờ → r2_L2_K2 17 cờ. K2 (TV3) cũng chạy trên CVAT máy TV2, thêm quét cụm điểm LiDAR chưa có hộp trong 30 m để tìm vật bị sót (E5). `r2_L2_K2.csv` là bản v1 của L2.
- L4 vòng 2: `r2_L4_T` được làm từ bản vòng 1 trước khi sửa (`r1_L4_K1` + 2 Pedestrian), không từ `r1_L4_K2`, nên 94 hộp lại đổi chỗ l/w (`checks.py` 126 cờ). `r2_L4_K1.csv` do TV4 tự xuất, giống hệt T. TV4 giữ cách đặt hướng này; K2 (TV1) không đổi. K1 (TV2) ghi 94 dòng E1 `da_sua = khong` theo guideline_v1 R-ChillCungAi-1, không sửa snapshot; chờ Guideline owner/coach chốt.
- L3 vòng 2 (khóa v1): xuất phát từ `r1_L3_K2.csv` (75 hộp), lượt T (`TV3`) chỉnh 6 hộp theo `ĐX-01`/`ĐX-03` (`s01f06 #5002, #5008, #5101, #5103`, `s01f26 #5031`, `s01f36 #5047`) và quét `cam07`/`cam08` (`0` lỗi `E5`). Lượt K1 (`TV1`) và K2 (`TV4`) kiểm trên máy TV3 (đối chiếu LiDAR Side/BEV và 7 camera): K1 chỉnh 3 hộp (`s01f16 #5104`, `s01f26 #5029` cắt nóc nhẹ `E3`; `s01f26 #5105` bật `occluded=1` `E8`) → `r2_L3_K1.csv`; K2 hạ đáy 2 hộp (`s01f46 #5062`, `s01f56 #5081` `E2`) → `r2_L3_K2.csv` (75 hộp, tổng 5 dòng `audit_log_r2.csv`, 0 lỗi nặng). Cổng QC `checks.py`: `r2_L3_T → K1 → K2` giữ nguyên đúng 3 cờ nhầm đã xác minh (`#5032` bồn cây `R_DAY`; `#5038` & `#5041` người đạp xe thật `R_CLUTTER`). `r2_L3_K2.csv` là bản v1 của L3.
- L1 vòng 2 lượt K1 (TV3): `r2_L1_T.csv` (95 hộp, 11 cờ) được TV1 xuất từ CVAT ở trạng thái `r1_L1_K1` cộng thêm 5 hộp mới (`#3983–#3987`), nên 8 sửa của K2 vòng 1 bị quay về bản cũ. K1 (`TV3`) rà toàn bộ 95 hộp + quét `cam07`/`cam08`, xuất `r2_L1_K1.csv` (91 hộp) và ghi 14 dòng lượt 2 vào `audit_log_r2.csv`: xóa 4 hộp ma (`#3614` đảo giao thông, `#3707` gốc cây, `#3986` thân cây sơn trắng mới thêm, `#3739` bãi xe đạp không người), xoay lại 2 xe ngược đầu (`#3604`, `#3615`), sửa 5 ca cắt nóc (`#3607, #3608, #3644, #3674, #3732`), chỉnh 2 ca sai đáy (`#3630`, `#3689`) và bật `occluded=1` (`#3644`); giữ 4 hộp mới đúng (`#3983, #3984, #3985, #3987`). Cổng QC `checks.py`: `11 → 4` cờ (4 cờ còn lại `#3622, #3625, #3628, #3714` đều là cờ nhầm đã xác minh). Bàn giao `r2_L1_K1.csv` cho K2 (`TV2`).
- L1 vòng 2 lượt K2 (TV2): kiểm `r2_L1_K1.csv` (91 hộp, `checks.py` 4 cờ, đã đọc giải trình của K1) và quét 9 cụm điểm LiDAR cao cỡ người chưa có hộp trong 30 m, đối chiếu `cam01`/`cam07`/`cam08`: đều là thân cây, bụi cây, trạm xe đạp công cộng hoặc giàn biển báo, không có vật bị sót. Soi riêng `#3737` (s01f51, trạm xe đạp): ảnh gốc `cam07` có người đứng sau xe đạp nên giữ. Không có sửa nào, nên `r2_L1_K2.csv` giống hệt `r2_L1_K1.csv` (chép trực tiếp vì task CVAT L1 không nằm trên máy TV2); không có dòng audit lượt 3. `r2_L1_K2.csv` là bản v1 của L1.

## Vai phụ trách

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | TV1 |
| Gom audit và snapshot | TV2 |
| Sprint script | TV3 |
| Nghiệm thu QC 5 | TV4 |
