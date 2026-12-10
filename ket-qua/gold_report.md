# Báo cáo đối chiếu Gold · Nhóm ChillCungAi

> **Quy định (`SUBMISSION.md` & `RUBRIC.md`):** Chỉ ghi số liệu từ bảng Coach chiếu khi mở Gold trên đúng bộ snapshot v1 (`r2_L<n>_K2.csv`) đã khóa cho QC 5. Không lưu dữ liệu Gold gốc trong fork Public.

## 1. Bảng đối chiếu tổng hợp (23 điểm)

| Hạng mục | Chỉ số đo | Ngưỡng đạt tối đa (Rubric) | Kết quả nhóm | Điểm quy đổi |
| :--- | :--- | :--- | :---: | :---: |
| **F1 theo lớp** (15 điểm) | Trung bình F1 có trọng số theo số hộp Gold (BEV-IoU ≥ 0,50) | `≥ 0,85` (15đ); `≤ 0,50` (0đ), tăng tuyến tính | `[CHỜ COACH MỞ GOLD]` | `[CHỜ]` |
| **Hướng đầu** (4 điểm) | Số ca ngược đầu (góc lệch `> 90°`) | `0` ca (4đ), `1` ca (3đ), `2` ca (1đ), `≥ 3` ca (0đ) | `[CHỜ COACH MỞ GOLD]` | `[CHỜ]` |
| **Đáy & Kích thước** (4 điểm) | Sai số đáy trung bình & sai số kích thước tương đối max(l,w,h) | Đáy `≤ 0,20 m` và kích thước `≤ 15%` | `[CHỜ COACH MỞ GOLD]` | `[CHỜ]` |
| **Tổng điểm Gold** | | **23 điểm** | | **`[CHỜ]`** |

## 2. Chi tiết F1 theo từng lớp
| Lớp | Số hộp Gold | Số hộp dự đoán (v1) | TP (BEV-IoU ≥ 0,50) | FP | FN | F1 | Số ca `E7` (IoU `0,50–0,70`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Car` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Truck` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Bus` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Pedestrian` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| `Cyclist` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` |
| **Tổng / Trung bình trọng số** | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | `[CHỜ]` | **`[CHỜ]`** | `[CHỜ]` |

## 3. Nhận xét nguyên nhân sai lệch chính (có số liệu)
- `[CHỜ COACH MỞ GOLD]`: Ghi 2–3 nhận xét gắn với số hộp `FP` / `FN` / ca ngược đầu / sai đáy-kích thước (nếu có).
