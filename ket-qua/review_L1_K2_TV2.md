# Review L1 vòng 2 · K2 là TV2 (Dự thảo chờ K2 xác nhận)

## Phạm vi

- Phần việc: L1
- Tác giả nhãn: TV1 (`Nam`)
- Người kiểm K1: TV3 (`Thang`)
- Người kiểm K2: TV2 (`HoangAnh`)
- Máy/CVAT: task CVAT L1 nằm trên máy TV1 (Task 38, Job 34). K2 kiểm trên `r2_L1_K1.csv` bằng điểm LiDAR và ảnh 7 camera trên máy TV2 (có công cụ hỗ trợ AI), không mở CVAT vì không có sửa nào cần ghi
- Frame: `s01f01`, `s01f11`, `s01f21`, `s01f31`, `s01f41`, `s01f51`
- Bản trước review: `r2_L1_K1.csv` (91 hộp, `checks.py` 4 cờ)
- Bản sau review cần xuất từ CVAT: `r2_L1_K2.csv` (bản v1 chốt để QC 5 & so Gold)

## Checklist K2 cần xác nhận theo `guideline_v1.md`

- [x] Đối chiếu lại toàn bộ các hộp K1 (`TV3`) vừa sửa hoặc xóa để bắt lỗi `nguon_loi=K1` (nếu có).
- [x] Soát kỹ các lỗi còn sót (`nguon_loi=PL` hoặc `T`), đặc biệt:
  - Hướng đầu `yaw` và cạnh dài `l > w` (`ĐX-06`, tránh lỗi `E1` ngược đầu).
  - Đáy hộp `z` chạm nền trong bán kính 2 m và không cắt nóc `h` (`ĐX-01`, `ĐX-03`).
  - Các góc camera `cam07`/`cam08` trong `≤ 30 m` đảm bảo không sót `E5` nặng (`ĐX-04`).
- [x] Ghi mọi lỗi phát hiện vào `ket-qua/audit_log_r2.csv` (`round=2, lat=L1, tac_gia=TV1, nguoi_kiem=TV2, luot=3`, kèm `co_bi_script_co`).
- [x] Chạy `python ket-qua/checks.py` kiểm lần cuối và xuất `ket-qua/snapshots/r2_L1_K2.csv` (không cần lưu CVAT vì không có sửa).

## Kết luận K2

- **Không phát hiện lỗi mới; không sửa hộp nào.** `r2_L1_K2.csv` giống hệt `r2_L1_K1.csv`: 91 hộp, `checks.py` 4 cờ. Không có dòng audit lượt 3 cho L1.
- **Sửa của K1 (TV3):** đối chiếu 14 dòng audit lượt 2 (xóa 4 hộp ma, xoay 2 xe ngược đầu, 5 ca cắt nóc, 2 ca đáy, 1 `occluded`) với snapshot: đều khớp, không thấy lỗi `nguon_loi=K1`.
- **4 cờ còn lại** (`#3622`, `#3625`, `#3628`, `#3714`): đồng ý với giải trình cờ nhầm của K1 (bồn cây làm nền, vách kính nhà chờ, vật ngoài 30 m).
- **Hướng và kích thước:** không có xe nào `l < w` (2 hộp `l < w` đều là Pedestrian); hướng xe phân bố theo làn (−y 44, +y 17, cắt ngang 8). Ba Car nhỏ `#3606`, `#3627`, `#3727` (`l` 3,6–3,9 m) là xe cỡ nhỏ, giữ nguyên.
- **Quét `E5` (`ĐX-04`):** quét 9 cụm điểm LiDAR cao cỡ người chưa có hộp trong 30 m, đối chiếu `cam01`/`cam07`/`cam08`: thân cây, bụi cây, trạm xe đạp công cộng, giàn biển báo. Không có vật bị sót.
- **Ca đã soi riêng:** `s01f51 #3737` Pedestrian cạnh trạm xe đạp công cộng. Ảnh gốc `cam07` thấy người đứng sau xe đạp nên giữ (có thể là 2 người đứng sát, cụm điểm chỉ rộng 0,5 × 0,75 m nên giữ 1 hộp).
- `r2_L1_K2.csv` là bản v1 của L1, dùng cho QC 5 và so Gold.
