# Báo cáo cá nhân · Day 24 · TV3 (Nguyễn Quốc Thắng)

- **Mã vai:** `TV3` (Nguyễn Quốc Thắng · MSSV `2A202603158` · bí danh `Thang`)
- **Nhóm / Lớp:** `ChillCungAi` · `K5-L2`
- **Vai phụ trách cố định:** **Sprint script (Script lead)** — giữ `ket-qua/checks.py`, chạy đánh giá `script_eval.py`, kiểm định cờ bằng `bev_viz.py` và lập `ket-qua/script_report.md` (kiêm điều phối lịch chuyền & kiểm mốc `labkit`).
- **Phân công dây chuyền Vòng 1** (`ket-qua/schedule.csv`):
  - **Tác giả (T) phần `L3`:** `s01f06`, `s01f16`, `s01f26`, `s01f36`, `s01f46`, `s01f56` (`K1 = TV4`, `K2 = TV1`).
  - **Người kiểm 1 (K1) phần `L2`:** `s01f04`, `s01f14`, `s01f24`, `s01f34`, `s01f44`, `s01f54` (`T = TV2`, `K2 = TV4`).
  - **Người kiểm 2 (K2) phần `L1`:** `s01f01`, `s01f11`, `s01f21`, `s01f31`, `s01f41`, `s01f51` (`T = TV1`, `K1 = TV2`).

---

## 1. Kết quả gán nhãn phần `L3` (T2 & T3)

### 1.1. Biến động số lượng cuboid theo từng frame

| Frame | `r0_L3.csv` (Pre-label) | `r1_L3_T.csv` (T · TV3) | `r1_L3_K1.csv` (K1 · TV4) | `r1_L3_K2.csv` (K2 · TV1) |
| :--- | :---: | :---: | :---: | :---: |
| `s01f06` | 13 | 14 | 14 | 14 |
| `s01f16` | 9 | 7 | 7 | 7 |
| `s01f26` | 21 | 19 | 19 | 19 |
| `s01f36` | 14 | 8 | 8 | 8 |
| `s01f46` | 19 | 15 | 15 | 15 |
| `s01f56` | 14 | 12 | 12 | 12 |
| **Tổng** | **90** | **75** | **75** | **75** |

### 1.2. Phân bố 5 lớp sau kiểm chéo Vòng 1 (`r1_L3_K2.csv`)

| Lớp | `r0_L3.csv` | `r1_L3_K2.csv` | Ghi chú thay đổi chính |
| :--- | :---: | :---: | :--- |
| `Car` | 68 | 60 | Xóa hộp ma bụi cây/đảo giao thông/nhà chờ; thêm 1 xe làn ngược chiều (`s01f06 #5102`); nâng `#5071` thành `Truck`. |
| `Truck` | 0 | 4 | Thêm 2 xe tải làn ngược chiều (`s01f06 #5101, #5103`), 1 xe tải dừng đèn đỏ (`s01f56 #5106`) và chuyển lớp `#5071`. |
| `Bus` | 0 | 1 | Bổ sung xe buýt thành phố ≤ 30 m bị PointPillars bỏ sót (`s01f16 #5104`, tránh lỗi `E5` nặng). |
| `Cyclist` | 20 | 8 | Xóa 12 hộp ma dải bụi cây `x ≈ 31 m`, bờ rào và bãi xe đạp công cộng không người (`#5009, #5022, #5040, #5053, #5055, #5069, #5072, #5073, #5074, #5088, #5089, #5090`). |
| `Pedestrian` | 2 | 2 | Xóa 1 hộp ma gốc cây (`s01f36 #5054`), thêm 1 người đi bộ qua vạch sang đường ≤ 30 m (`s01f26 #5105`). |

### 1.3. Chi phí sửa pre-label (`scripts/prelabel.py cost`)
- **Pre-label đầu vào (`r0_L3.csv`):** chạy PointPillars Day 14 với `best_config.json` → `90` hộp.
- **So `r0_L3.csv` → `r1_L3_T.csv`:** giữ `50`, sửa `18`, xóa `22`, thêm `7` → `chi_phi_sua = 22,6` / `75` → **tiết kiệm 69,9%**.
- **So `r0_L3.csv` → `r1_L3_K2.csv`:** giữ `45`, sửa `23`, xóa `22`, thêm `7` → `chi_phi_sua = 25,1` / `75` → **tiết kiệm 66,5%**.

### 1.4. Kết quả kiểm chéo trên phần `L3` (`audit_log_r1.csv`)
- **Lượt 2 (`K1 = TV4`, sửa 8 hộp):**
  - `E3` (5 ca): `#5008`, `#5102`, `#5030`, `#5036` (nắp hộp cắt `40–243` điểm nóc MPV/SUV sau khi hạ đáy `z`) và `#5049` (hộp sedan cao thừa `0,68 m`).
  - `E2` (1 ca): `#5031` (đáy còn cao `+0,55 m` so với nền).
  - `E8` (2 ca): `#5063`, `#5084` (bị che khuất `> 50%` trên `cam09` nhưng `occluded = 0`).
- **Lượt 3 (`K2 = TV1`, sửa 6 hộp):**
  - `E2` (5 ca): `#5038`, `#5041`, `#5076`, `#5078`, `#5082` (đáy còn lơ lửng `0,22–0,27 m` ở view Side).
  - `E3` (1 ca): `#5045` (`53` điểm nóc Mercedes nằm phía trên nắp hộp `-0,39 m`).

---

## 2. Kết quả kiểm chéo Vòng 1 do TV3 thực hiện

### 2.1. Vai K2 cho phần `L1` (`r1_L1_K1.csv` → `r1_L1_K2.csv`)
- Kiểm tra toàn bộ `90` cuboid sau lượt K1 (`TV2`) trên LiDAR + 7 camera và đối chiếu liên frame; cập nhật `ket-qua/snapshots/r1_L1_K2.csv` (`87` cuboid) và ghi **8 dòng `luot=3`** vào `ket-qua/audit_log_r1.csv`:
  - **2 lỗi `E1` nặng (`PL`):** `s01f01 #3604` (`358,9° → 178,9°`) và `#3615` (`6,5° → 186,5°`) ngược đầu 180° trên làn giao cắt (xác minh đèn pha trên `cam06`).
  - **3 lỗi `E6` (`PL`):** xóa `s01f01 #3614` (dải phân cách bê tông), `s01f41 #3707` (gốc cây/biển báo), `s01f51 #3739` (xe đạp công cộng đỗ không người + thùng rác).
  - **1 lỗi `E2` do K1 gây thêm (`nguon_loi = K1`):** `s01f11 #3630` — K1 hạ `z` xuống `-1,39` khiến đỉnh hộp thấp hơn cụm điểm nóc `-0,62`, mất `9/13` điểm; K2 chỉnh `z = -1,15, h = 1,60` giữ đủ `13/13` điểm.
  - **1 lỗi `E3` (`T`):** `s01f51 #3732` — `h = 1,49` cắt mất `23/26` điểm nóc; K2 nâng `h = 1,85, z = -0,95`.
  - **1 lỗi `E8` (`T`):** `s01f21 #3644` — bị `#3648` che `> 80%` trên `cam05`, bật `occluded = 1`.

### 2.2. Vai K1 cho phần `L2` (`r1_L2_T.csv` → `r1_L2_K1.csv`)
- Kiểm tra chéo trên bộ snapshot `L2` (`90 → 93` hộp: xóa `2` hộp `#5465`, `#5509` và bổ sung `5` hộp ở `s01f44`: `#5557–#5561`).
- Chạy thử cổng QC `ket-qua/checks.py` trên `r1_L2_K1.csv` ghi nhận `30` cờ (`R_DAY`: 14, `R_DAY_WIDE`: 6, `R_CLUTTER`: 7, `R_SIZE`: 2, `R_PTS`: 1) để ưu tiên rà soát trong vòng 2.

---

## 3. Sản phẩm vai phụ trách Sprint Script (T4)

- **Tệp đã hoàn thiện:** `ket-qua/checks.py`, `ket-qua/script_eval_r1.json`, `ket-qua/flags_eval_r1.csv`, `ket-qua/script_report.md`.
- **Thiết kế 9 luật:** giữ 3 luật starter (`R_DAY`, `R_SIZE`, `R_PTS`) và xây dựng thêm 6 luật hình học/point-cloud mới (`R_DAY_WIDE`, `R_CLUTTER`, `R_OVERLAP`, `R_ROOF_CLIP`, `R_HEADING_PCA`, `R_OCCLUDED_RAY`); `9/9` luật vượt qua bài kiểm thử tự động trên cả ca lỗi tổng hợp lẫn hộp sạch `0` cờ.
- **Kết quả đo định lượng trên `L1 + L3`** (`45` dòng audit so được + `1` `E5` ngoài mẫu):
  - **Recall:** tăng từ **`2/45` (4,4%)** (starter) lên **`27/45` (60,0%)** (gấp 13,6 lần).
  - **Precision tối thiểu:** tăng từ **`2/16` (12,5%)** (starter) lên **`27/49` (55,1%)** (gấp 4,4 lần).
  - Các luật mới đạt precision tối thiểu cao nhất: `R_DAY_WIDE` (**6/7 = 85,7%**), `R_ROOF_CLIP` (**5/6 = 83,3%**), `R_CLUTTER` (**13/18 = 72,2%**), `R_OCCLUDED_RAY` (**1/2 = 50,0%**).
- **Xác minh bằng `bev_viz.py`:** đã xuất hình BEV + Side cục bộ trong `ket-qua/bev/` (không commit lên fork Public) để phân biệt cờ đúng, cờ nhầm (bồn cây phân cách `#3622`/`#5032`, vách kính nhà chờ `#3628`) và `3` lỗi thật script bắt sớm trên `r1_L1_T` trước khi K2 tìm ra.

---

## 4. Điểm yếu cá nhân, hành động đo được & mục tiêu Vòng 2

| Chỉ mục | Nội dung có số liệu của TV3 |
| :--- | :--- |
| **Số liệu Vòng 1 (Tác giả `L3`)** | Tổng `7` lỗi có `nguon_loi = T` trên `75` hộp (**`0,93` lỗi / 10 hộp**): `E3 = 4`, `E8 = 2`, `E2 = 1`. |
| **Điểm yếu chính** | Lỗi **`E3` (cắt nóc khi hạ đáy `z`)** chiếm **`4/7` (57,1%)** lỗi tác giả (`0,53` lỗi `E3` / 10 hộp) — xảy ra trên các xe MPV/SUV (`#5008`, `#5102`, `#5030`, `#5036`) khi hạ `z` nhưng quên nới `h`. |
| **Hành động đo được ở Vòng 2** | (1) Sau mọi thao tác hạ đáy `z` ở view Side, kiểm tra ngay cạnh trên hộp với toàn bộ cụm điểm nóc; (2) Bắt buộc chạy cổng QC `ket-qua/checks.py` (`R_ROOF_CLIP`) trên `r2_L3_T.csv` trước khi bàn giao. |
| **Chỉ số & Mục tiêu Vòng 2** | Cùng định nghĩa & đơn vị (**số lỗi `E3` của tác giả `TV3` trên 10 hộp**): giảm từ **`0,53` lỗi/10 hộp (`4/75`)** xuống **`0,00` lỗi/10 hộp (`0/75`)** (đạt 100% mục tiêu giảm lỗi `E3`). |

---

## 5. Kế hoạch tiếp theo ở Vòng 2 (`schedule_r2.csv`)

- **Vai trò vòng 2 (đổi chỗ K1/K2):** Tác giả `L3` (`K1 = TV1`, `K2 = TV4`), **K1 của `L1`**, **K2 của `L2`**.
- **Cập nhật script & đo lại:** Sau khi nhóm chốt `guideline_v1.md` và nhận Đơn đổi yêu cầu phút 145 từ Coach, cập nhật ngưỡng trong `ket-qua/checks.py`, chạy cổng QC trước từng lượt chuyền vòng 2, và chạy lại `scripts/script_eval.py --round 2 --schedule ket-qua/schedule_r2.csv` để hoàn tất bảng so sánh Vòng 1 → Vòng 2.
