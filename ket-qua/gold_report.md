# Báo cáo đối chiếu Gold · Nhóm ChillCungAi

> **Quy định (`SUBMISSION.md` & `RUBRIC.md`):** Chỉ ghi số liệu từ bảng Coach chiếu khi mở Gold trên đúng bộ snapshot v1 (`r2_L1..L4_K2.csv`, commit `eb55ccf`, tổng SHA256 gộp `98ca5feb04581990`, tổng `362` cuboid `≤ 50 m`) đã khóa cho QC 5. Không lưu dữ liệu Gold gốc trong fork Public.

---

## 1. Bộ snapshot v1 đã khóa để đối chiếu Gold

| Phần việc | Tệp snapshot v1 | SHA256 (16 ký tự đầu) | Số cuboid (`≤ 50 m`) | Trạng thái cổng QC (`checks.py`) |
| :---: | :--- | :---: | :---: | :--- |
| `L1` | `ket-qua/snapshots/r2_L1_K2.csv` | `a977599c6ad1ec9b` | 91 | 4 cờ nhầm đã xác minh |
| `L2` | `ket-qua/snapshots/r2_L2_K2.csv` | `68080d41a4c86b3a` | 93 | 17 cờ đã xác minh |
| `L3` | `ket-qua/snapshots/r2_L3_K2.csv` | `db65e75eacc3001a` | 75 | 3 cờ nhầm đã xác minh |
| `L4` | `ket-qua/snapshots/r2_L4_K2.csv` | `73157627bd5d604d` | 103 | 218 cờ (92 hộp `l < w` chưa sửa → QC 5: `Rework`) |
| **Tổng** | **4 tệp v1** | **`98ca5feb04581990`** | **362** | **Đã khóa khớp hoàn toàn với QC 5** |

---

## 2. Bảng đối chiếu tổng hợp (23 điểm)

| Hạng mục | Chỉ số đo | Ngưỡng đạt tối đa (Rubric) | Kết quả nhóm | Điểm quy đổi |
| :--- | :--- | :--- | :---: | :---: |
| **F1 theo lớp** (15 điểm) | Trung bình F1 có trọng số theo số hộp Gold (`BEV-IoU ≥ 0,50`) | `≥ 0,85` (15đ); `≤ 0,50` (0đ), tăng tuyến tính | `[CHỜ COACH MỞ GOLD]` | `[CHỜ]` |
| **Hướng đầu** (4 điểm) | Số ca ngược đầu (góc lệch `> 90°`) | `0` ca (4đ), `1` ca (3đ), `2` ca (1đ), `≥ 3` ca (0đ) | `[CHỜ COACH MỞ GOLD]` | `[CHỜ]` |
| **Đáy & Kích thước** (4 điểm) | Sai số đáy trung bình & sai số kích thước tương đối `max(l,w,h)` | Đáy `≤ 0,20 m` và kích thước `≤ 15%` | `[CHỜ COACH MỞ GOLD]` | `[CHỜ]` |
| **Tổng điểm Gold** | | **23 điểm** | | **`[CHỜ]`** |

---

## 3. Chi tiết F1 theo từng lớp (đã điền sẵn số hộp dự đoán v1)

| Lớp | Số hộp Gold | Số hộp dự đoán (v1, `≤ 50 m`) | TP (`BEV-IoU ≥ 0,50`) | FP | FN | F1 | Số ca `E7` (`IoU 0,50–0,70`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Car` | `[CHỜ]` | **250** | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Truck` | `[CHỜ]` | **14** | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Bus` | `[CHỜ]` | **8** | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Pedestrian` | `[CHỜ]` | **24** | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Cyclist` | `[CHỜ]` | **66** | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| **Tổng / TB trọng số** | `[CHỜ]` | **362** | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | **`[CHỜ]`** | `[CHỜ]` |

---

## 4. Nhận xét & Đối chiếu giả thuyết trước/sau khi Coach mở Gold (có số liệu)

- **Giả thuyết rủi ro đã nhận diện trước khi mở Gold (từ QC 5 & audit vòng 2):**
  1. **Tác động dự kiến của `L4` (103/362 = 28,5% lô):** Do `94` hộp ở `r2_L4_K2.csv` vẫn giữ `l < w` (`yaw` lệch 90° so với đầu xe), khi đối chiếu Gold mục **Đáy & Kích thước** (sai số tương đối `max(l,w,h)`) và một số ca `yaw` vượt nhẹ `90°` sẽ là nguồn mất điểm lớn nhất dù nhóm đã phát hiện sớm bằng `checks.py` (`R_LW_SWAP` 92 cờ) và ra quyết định **Rework** ở QC 5.
  2. **Ca đồng thuận cần đối chiếu Gold (`đồng thuận ≠ đúng`):** Trên `L1 + L2 + L3` (`259` hộp), các lượt kiểm giữ nguyên `100%` các hộp không có cờ và 4 ca cờ nhầm ở `L1` (`#3622, #3625, #3628, #3714`), 3 ca ở `L3` (`#5032, #5038, #5041`), cùng ca phân xử `L2 s01f34 #5563` — nhóm sẽ đối chiếu bảng `chuyen_tiep_theo_gold` ngay khi Coach mở Gold để xác nhận có ca nào cả 3 lượt cùng giữ nguyên nhưng vẫn sai so với Gold hay không.
  3. **Điền 3 nhận xét chốt sau khi Coach chiếu bảng Gold:** `[CHỜ COACH MỞ GOLD — điền đúng 3 câu có số: (1) lỗi còn sót sau v1, (2) 1 thao tác kiểm gây thêm lỗi & cách phòng tránh, (3) nơi pre-label sai mà cả nhóm chưa sửa.]`
