# Báo cáo cá nhân · Day 24 · TV2 (Đỗ Hoàng Anh)

- **Mã vai:** `TV2` (Đỗ Hoàng Anh · MSSV `2A202603187` · bí danh `HoangAnh`)
- **Nhóm / Lớp:** `ChillCungAi` · `K5-L2`
- **Vai phụ trách cố định:** **Audit lead (gom audit và snapshot)**: gom `audit_log_r1.csv` / `audit_log_r2.csv`, chạy `audit_report.py`, soạn `member_report_v0.md` và các đề xuất đổi quy tắc ĐX-01..06.
- **Phân công dây chuyền:**
  - **Vòng 1 (`schedule.csv`):** Tác giả `L2` (`K1=TV3`, `K2=TV4`); K1 phần `L1` (`T=TV1`, `K2=TV3`); K2 phần `L4` (`T=TV4`, `K1=TV1`).
  - **Vòng 2 (`schedule_r2.csv`):** Tác giả `L2` (`K1=TV4`, `K2=TV3`); K1 phần `L4` (`T=TV4`, `K2=TV1`); K2 phần `L1` (`T=TV1`, `K1=TV3`).
- **Minh bạch công cụ:** task CVAT 38 (L2) nằm trên máy TV2. Các lượt T, K1, K2 của L2 vòng 2 đều chạy trên CVAT máy TV2; các sửa được đề xuất bằng công cụ hỗ trợ AI (đối chiếu điểm LiDAR và ảnh camera, script sửa qua `cvat-sdk`), người phụ trách lượt xác nhận rồi ghi vào CVAT (ghi trong `session.md`).

---

## 1. Kết quả phần việc `L2` (Tác giả: TV2)

### 1.1. Số hộp và chi phí sửa pre-label (`scripts/prelabel.py cost`, so với `r0_L2.csv` = 109 hộp)

| Mốc snapshot | Tổng hộp | Giữ | Sửa | Xóa | Thêm | Chi phí sửa | Tiết kiệm so với vẽ từ đầu | Cờ `checks.py` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `r1_L2_T.csv` (Vòng 1 · T) | 90 | 77 | 5 | 27 | 8 | 18,6 | 79,3% | |
| `r1_L2_K2.csv` (Vòng 1 · K2, nhãn v0) | 95 | 76 | 5 | 28 | 14 | 24,9 | 73,8% | 32 |
| `r2_L2_T.csv` (Vòng 2 · T) | 93 | 66 | 13 | 30 | 14 | 29,5 | 68,3% | 20 |
| `r2_L2_K1.csv` (Vòng 2 · K1 TV4) | 92 | 64 | 13 | 32 | 15 | 31,1 | 66,2% | 18 |
| `r2_L2_K2.csv` (Vòng 2 · K2 TV3, nhãn v1) | 93 | 63 | 14 | 32 | 16 | 32,6 | 64,9% | 17 |

### 1.2. Sửa ở lượt T vòng 2 (`r1_L2_K2` → `r2_L2_T`, chi phí 5,1)
- Cổng QC trước khi chuyền: `checks.py` **32 → 20 cờ**.
- `E2` đáy lơ lửng / lún: chỉnh `z` 8 hộp (`#5442`, `#5450`, `#5497`, `#5454`, `#5486`, `#5549` hạ đáy; `#5451`, `#5484` nâng đáy).
- `E3` kích thước Pedestrian: `#5458`, `#5530` (`l → 0,60 m`).
- `E6` hộp ma: xóa `#5510` (hàng rào cây, `cam07`/`cam01` không có xe) và `#5507` (bồn cây).

### 1.3. Lỗi K1/K2 tìm thấy trong `L2` vòng 2 (`audit_log_r2.csv`, đều `nguon_loi = T`)

| Lượt | Hộp | Mã | Mức | Nội dung |
| :--- | :--- | :---: | :---: | :--- |
| K1 (TV4) | `s01f34 #5506` | E4 | chính | Car → Pedestrian (người ở cổng tòa nhà, `cam07`/`cam08`) |
| K1 (TV4) | `s01f34 #5513` | E6 | chính | Hộp ma trên hàng rào cây |
| K1 (TV4) | `s01f14 #5562` | E3 | chính | Cắt nóc, `h 1,55 → 1,85` |
| K2 (TV3) | `s01f24 #5565` | E5 | **nặng** | Người đi xe máy chờ ở vạch qua đường cách 7,6 m bị sót (`cam07`/`cam08`) |
| K2 (TV3) | `s01f54 #5545` | E2 | chính | Nắp hộp cao hơn nóc xe 0,6 m, hạ `z` |

### 1.4. Thực hiện mục tiêu vòng 2 (từ `member_report_v0.md`)

| Chỉ mục | Vòng 1 | Vòng 2 | Đánh giá |
| :--- | :---: | :---: | :--- |
| **E5 nặng của `L2`** (mục tiêu = 0) | 5 (5 Cyclist 9–20 m ở `s01f44`) | **1** (`#5565`, 7,6 m ở `s01f24`) | **Chưa đạt** mục tiêu 0, giảm 80% |
| Tổng lỗi K1+K2 tìm thấy trong `L2` | 8 | 5 | Giảm 3 |
| Cờ `checks.py` trên bản nhãn cuối | 32 (`r1_L2_K2`) | 17 (`r2_L2_K2`) | Giảm 47% |

**Vì sao chưa đạt:** lượt T có quét `cam07`/`cam08` (ĐX-04) nhưng bỏ sót người thứ hai đứng sát người đội mũ xanh (`#5493`) vì hai người gần nhau trông như một cụm trên camera. K1 cũng bỏ sót, và cổng QC không bắt được vì script chỉ kiểm hộp đã có. K2 tìm ra khi quét các cụm điểm LiDAR cao 1,1–2,1 m chưa có hộp trong 30 m.

---

## 2. Kết quả kiểm chéo do TV2 thực hiện

### 2.1. Vòng 1 · K1 phần `L1` (`r1_L1_T` → `r1_L1_K1`)
- Ghi **24 dòng** `luot = 2`: `E6` ×12 (11 do pre-label), `E2` ×11 (7 do T), `E5` ×1.
- Bỏ lọt **7 lỗi** mà K2 (TV3) bắt được (`E1` ×2, `E3` ×1, `E6` ×3, `E8` ×1) và gây thêm 1 lỗi (`#3630`: hạ `z` quá tay cắt mất điểm nóc).

### 2.2. Vòng 1 · K2 phần `L4` (`r1_L4_K1` → `r1_L4_K2`)
- Ghi **96 dòng** `luot = 3`: `E1` ×94 (l/w đổi chỗ, yaw đặt cứng 0/π) và `E5` ×2 (`#1284`, `#1285`, xác nhận trên camera).
- Sửa trực tiếp trên CSV: đổi l/w, xoay yaw −90°, giữ nguyên footprint; `checks.py` **126 → 21 cờ**.

### 2.3. Vòng 2 · K1 phần `L4` (`r2_L4_T`)
- `r2_L4_T` được làm từ bản vòng 1 **trước khi sửa** (`r1_L4_K1` + 2 Pedestrian), không từ `r1_L4_K2`, nên 94 hộp lại đổi chỗ l/w (`checks.py` 126 cờ).
- `r2_L4_K1.csv` do TV4 tự xuất, giống hệt `r2_L4_T` (lượt K1 không có người kiểm thực hiện trên CVAT).
- TV2 ghi **94 dòng** `E1` `luot = 2`, `da_sua = khong`: TV4 giữ nguyên cách đặt hướng, K2 (TV1) không đổi. Theo `guideline_v1.md` R-ChillCungAi-1 (ĐX-06 đã duyệt) thì đây là lỗi; nhóm cần Guideline owner/coach chốt.
- Mức ghi `chinh` vì trục lệch đúng 90° (bảng mã lỗi: 30–90° là chính). Vòng 1 cùng loại lỗi được ghi `nang`; cần thống nhất khi tổng hợp.

### 2.4. Vòng 2 · K2 phần `L1`
- Kiểm 91 hộp của `r2_L1_K1.csv` (4 cờ `checks.py` còn lại đã có giải trình của K1) và quét 9 cụm điểm LiDAR cỡ người chưa có hộp trong 30 m, đối chiếu camera: không có vật bị sót.
- Soi riêng `s01f51 #3737` (Pedestrian cạnh trạm xe đạp công cộng): ảnh gốc `cam07` thấy người đứng sau xe đạp nên giữ.
- Không có sửa nào: `r2_L1_K2.csv` giống hệt `r2_L1_K1.csv`, 0 dòng audit lượt 3. Bản v1 của L1: 91 hộp, 4 cờ.

---

## 3. Sản phẩm vai Audit lead

- `ket-qua/audit_log_r1.csv`: 150 dòng, không trùng, không ô trống; `audit_report.py` đọc được.
- `ket-qua/member_report_v0.md`: bảng mã lỗi × tác giả, lỗi bị bỏ lọt × người kiểm, một điểm yếu và một hành động có số cho từng người.
- Đề xuất đổi quy tắc ĐX-01..ĐX-06 trong `ket-qua/cr_form.csv` (TV1 duyệt, đưa vào `guideline_v1.md`).
- `ket-qua/audit_log_r2.csv`: gom các lượt vòng 2 có cột `co_bi_script_co`; ghi chú tiến trình và các bất thường (lệch frame L4, l/w L4, công cụ hỗ trợ L2) trong `session.md`.

---

## 4. Điểm yếu cá nhân và bài học

| Chỉ mục | Nội dung |
| :--- | :--- |
| **Điểm yếu** | Sót vật nhỏ (Cyclist/Pedestrian) ở camera sau-phải: vòng 1 sót 5, vòng 2 vẫn sót 1 ở 7,6 m. |
| **Nguyên nhân** | Chỉ quét camera bằng mắt; hai người đứng sát nhau dễ bị xem là một. Cổng QC chỉ kiểm hộp đã có nên không giúp được lỗi E5. |
| **Hành động tiếp theo** | Ngoài quét camera, quét cụm điểm LiDAR chưa có hộp trong 30 m (cao 1,1–2,1 m, rộng ≤ 2,6 m) rồi xác nhận từng cụm trên camera. |
| **Đề xuất cho script** | Thêm luật kiểu `R_UNLABELED_CLUSTER` vào `checks.py` để báo cụm điểm cỡ người chưa có hộp. |
