# Báo cáo điểm yếu và cải thiện v1 · Nhóm ChillCungAi

Nguồn: `audit_log_r1.csv`, `audit_log_r2.csv`, `schedule.csv`, `schedule_r2.csv`, `member_report_v0.md`.

> **Lưu ý tiến độ:** Bản v1 này đã điền sẵn số liệu Vòng 1 và các phần Vòng 2 đã hoàn tất (`L1-T`, `L2`, `L4`). Các ô `[CHỜ SỐ LIỆU]` sẽ được cập nhật ngay khi `L1 (K1/K2)` và `L3 (T/K1/K2)` hoàn tất và chạy `script_eval.py --round 2`.

---

## 1. Bảng so sánh lỗi Vòng 1 → Vòng 2 theo phần việc

| Phần việc (Tác giả) | Tổng lỗi V1 (`T/PL/K1`) | Tổng lỗi V2 (`T/PL/K1`) | Số hộp V1 (K2) | Số hộp V2 (K2) | Ghi chú thay đổi |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `L1` (TV1 · Nam) | 32 (`10/21/1`) | `[CHỜ L1 K1/K2]` | 87 | `[CHỜ L1 K2]` (sau T: 95) | V2-T còn 4 cờ `E2` (2 ca `3622, 3625` đã xác nhận cờ nhầm); thêm 5 vật `≤ 30 m` (`ĐX-04`). |
| `L2` (TV2 · Hoàng Anh) | 8 (`0/6/2`) | 5 (`5/0/0`) | 95 | 94 | K1 (TV4) bắt 3 lỗi (`E4, E6, E3`), K2 (TV3) bắt 2 lỗi (`E5` nặng `#5565`, `E2` `#5545`); `checks.py` giảm `32 → 17` cờ. |
| `L3` (TV3 · Thắng) | 14 (`7/7/0`) | `[CHỜ L3]` | 75 | `[CHỜ L3 K2]` | Chờ hoàn tất `r2_L3_T`, `K1 (TV1)`, `K2 (TV4)`. |
| `L4` (TV4 · Thức) | 96 (`96/0/0`) | 4 (`4/0/0` ghi nhận K2) | 100 | 103 | K2 (TV1) bổ sung 3 hộp `E5` (`1286, 1287, 1288`) và chỉnh `h` hộp `1254` (`E3`). *(Cần xác nhận lại trạng thái cờ `l < w`.)* |

---

## 2. Đánh giá mục tiêu cải thiện từng thành viên (7 điểm Rubric)

Công thức Rubric: `Tỷ lệ đạt = clamp((Vòng 2 − Vòng 1) / (Mục tiêu − Vòng 1), 0, 1)`. Điểm cải thiện nhóm = `7 × trung bình tỷ lệ đạt`.

| Thành viên | Chỉ số theo dõi (cùng đơn vị) | Vòng 1 | Mục tiêu Vòng 2 | Kết quả Vòng 2 | Tỷ lệ đạt (0–1) | Hành động đã thực hiện ở Vòng 2 |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **TV1 (Nam)** | Số lỗi `E2` ở phần `L1` | 12 | `≤ 6` (giảm ≥ 50%) | `[CHỜ L1 K2]` *(sau T: ≤ 2 lỗi thật)* | `[CHỜ]` | Kiểm đáy view `Side` trong bán kính 2 m (`ĐX-01`), giải trình 2 cờ nhầm `3622, 3625`; chạy `checks.py` trước khi chuyền. |
| **TV1 (vai K1 `L3`)** | Tỷ lệ cờ `checks.py` trên `L3-T` có kết luận trong audit | 0% (bỏ 96/96 ở `L4`) | 100% cờ có kết luận | `[CHỜ K1 L3]` | `[CHỜ]` | Sẽ chạy `checks.py` trên `r2_L3_T.csv` trước khi review CVAT. |
| **TV2 (Hoàng Anh)** | Số lỗi `E5` mức nặng ở phần `L2` | 5 | `0` | `1` (`s01f24 #5565`, 7,6 m) | `0,80` | Đã quét camera và giảm cờ `checks.py` từ 32 xuống 20 (sau K2 còn 17); còn sót 1 Cyclist `7,6 m` được K2 bắt. |
| **TV3 (Thắng)** | Số lỗi `E3` ở phần `L3` | 6 | `≤ 2` | `[CHỜ L3 K2]` | `[CHỜ]` | Kiểm lại nóc hộp `h` sau khi hạ `z` (`ĐX-03`). |
| **TV4 (Thức)** | Lỗi `E2` bỏ lọt khi làm K1 (`L2`); cờ `R_SIZE + R_HEADING_PCA` ở `L4` | 5 (`E2` bỏ lọt); 107 cờ `L4` | `≤ 1` (`E2` bỏ lọt); `≤ 5` cờ `L4` | `L2-K1`: 1 (`#5545` E2 K2 bắt); `L4`: `[CHỜ XÁC NHẬN]` | `[CHỜ]` | Làm K1 `L2` kiểm view `Side` (`r2_L2_K1`: 18 cờ, bắt 3 lỗi `E4, E6, E3`). |

---

## 3. Ba kết luận có số sau Vòng 2
1. `[CHỜ SỐ LIỆU]`: So sánh tổng số lỗi và tỷ lệ lỗi `E1–E8` giữa Vòng 1 (150 lỗi / 357 hộp sau K2) và Vòng 2 sau khi hoàn tất `L1`, `L3`.
2. `[CHỜ SỐ LIỆU]`: Hiệu quả cổng QC `checks.py` và mức cải thiện Precision/Recall giữa `script_eval_r1.json` và `script_eval_r2.json`.
3. `[CHỜ SỐ LIỆU]`: Điểm cải thiện trung bình của 4 thành viên (`7 × trung bình tỷ lệ đạt`) và bài học rút ra cho quy trình gán nhãn.
