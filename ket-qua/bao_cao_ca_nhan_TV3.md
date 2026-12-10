# Báo cáo cá nhân · Day 24 · TV3 (Nguyễn Quốc Thắng)

- **Mã vai:** `TV3` (Nguyễn Quốc Thắng · MSSV `2A202603158` · bí danh `Thang`)
- **Nhóm / Lớp:** `ChillCungAi` · `K5-L2`
- **Vai phụ trách cố định:** **Sprint script (Script lead)** — giữ `ket-qua/checks.py`, chạy đánh giá `script_eval.py`, kiểm định cờ bằng `bev_viz.py` và lập `ket-qua/script_report.md` (kiêm điều phối lịch chuyền & kiểm mốc `labkit`).
- **Phân công dây chuyền:**
  - **Vòng 1 (`schedule.csv`):** Tác giả `L3` (`K1 = TV4`, `K2 = TV1`), K1 của `L2`, K2 của `L1`.
  - **Vòng 2 (`schedule_r2.csv`):** Tác giả `L3` (`K1 = TV1`, `K2 = TV4`), **K1 của `L1`** (`T = TV1`, `K2 = TV2`), **K2 của `L2`** (`T = TV2`, `K1 = TV4`).

---

## 1. Kết quả gán nhãn & kiểm chéo Vòng 1

### 1.1. Tác giả phần `L3` (`s01f06, s01f16, s01f26, s01f36, s01f46, s01f56`)

| Frame | `r0_L3.csv` | `r1_L3_T.csv` (T · TV3) | `r1_L3_K1.csv` (K1 · TV4) | `r1_L3_K2.csv` (K2 · TV1) | `r2_L3_T.csv` (T vòng 2 · TV3) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `s01f06` | 13 | 14 | 14 | 14 | 14 *(chỉnh 4 hộp nóc)* |
| `s01f16` | 9 | 7 | 7 | 7 | 7 |
| `s01f26` | 21 | 19 | 19 | 19 | 19 *(chỉnh 1 hộp đáy)* |
| `s01f36` | 14 | 8 | 8 | 8 | 8 *(chỉnh 1 hộp đáy)* |
| `s01f46` | 19 | 15 | 15 | 15 | 15 |
| `s01f56` | 14 | 12 | 12 | 12 | 12 |
| **Tổng** | **90** | **75** | **75** | **75** | **75** |

- **Phân bố 5 lớp (`r1_L3_K2.csv` & `r2_L3_T.csv`):** `Car` 60, `Truck` 4, `Bus` 1, `Cyclist` 8, `Pedestrian` 2 (tổng 75 hộp).
- **Chi phí sửa pre-label (`scripts/prelabel.py cost`):**
  - `r0_L3.csv → r1_L3_K2.csv`: `kept=45, edited=23, deleted=22, added=7`, `chi_phi_sua = 25,1 / 75` → tiết kiệm **66,5%**.
  - `r0_L3.csv → r2_L3_T.csv`: `kept=44, edited=24, deleted=22, added=7`, `chi_phi_sua = 25,6 / 75` → tiết kiệm **65,9%**.
- **Nhật ký kiểm chéo Vòng 1 trên `L3` (`audit_log_r1.csv`, 14 dòng):**
  - Lượt 2 (`K1 = TV4`, 8 dòng): `E3` ×5 (`#5008, #5102, #5030, #5036, #5049`), `E2` ×1 (`#5031`), `E8` ×2 (`#5063, #5084`).
  - Lượt 3 (`K2 = TV1`, 6 dòng): `E2` ×5 (`#5038, #5041, #5076, #5078, #5082`), `E3` ×1 (`#5045`).

### 1.2. Kiểm chéo Vòng 1 do TV3 thực hiện (`L1` K2 và `L2` K1)
- **K2 phần `L1` (`r1_L1_K1.csv` → `r1_L1_K2.csv`, 90 → 87 hộp):** ghi **8 dòng `luot=3`** vào `audit_log_r1.csv`: 2 `E1` nặng (`#3604, #3615`), 3 `E6` (`#3614, #3707, #3739`), 1 `E2` do K1 gây thêm (`#3630`, `nguon_loi=K1`), 1 `E3` (`#3732`), 1 `E8` (`#3644`).
- **K1 phần `L2` (`r1_L2_T.csv` → `r1_L2_K1.csv`, 90 → 93 hộp):** ghi **6 dòng `luot=2`** (`E5` nặng ×5 ở `s01f44 #5557–#5561`, `E6` ×1 `#5465`) cùng 1 ca xóa `#5509` (sau K2 khôi phục lại `#5563` ở lượt 3).

---

## 2. Kết quả hoàn thành toàn bộ Vòng 2 của TV3 (`T6`)

### 2.1. Vai Tác giả (T) phần `L3` (`r1_L3_K2.csv` → `r2_L3_T.csv`)
- Áp dụng đầy đủ `guideline_v1.md` (`ĐX-01` → `ĐX-06`) và hành động khắc phục điểm yếu `E3` cá nhân trên toàn bộ **75 hộp / 6 frame**:
  - **Sửa 4 hộp còn điểm nóc `> 0,10 m` (`ĐX-03`):** `s01f06 #5002` (`h 1,38→1,56, z -1,16→-1,07`, ôm trọn 19 điểm nóc), `#5008` (`h 1,78→1,92, z -0,70→-0,63`, ôm trọn 13 điểm nóc), `#5101` (`h 2,37→2,53, z -1,08→-1,00`, ôm trọn 5 điểm nóc), `#5103` (`h 3,05→3,17, z -0,28→-0,22`, ôm trọn 6 điểm nóc). Đạt **0 hộp có điểm cắt nóc `> 0,10 m`** trên toàn bộ `L3`.
  - **Sửa 2 hộp sai đáy cục bộ (`ĐX-01`):** `s01f26 #5031` (`z -1,35→-1,48, h 1,70→1,94`, đưa đáy `-2,20→-2,45 m` khớp nền `-2,50 m` và không cắt nóc `-0,48 m`), `s01f36 #5047` (`z -0,93→-1,13`, đưa đáy `-1,67→-1,87 m` khớp nền `-1,87 m`).
  - **Quét `cam07`/`cam08` & cụm LiDAR chưa có hộp `≤ 30 m` (`ĐX-04`):** xác minh đủ 6/6 frame, **0 vật bị sót (`E5`)** và **0 hộp đảo `l < w` (`ĐX-06`)**.
- **Cổng QC `ket-qua/checks.py` trên `r2_L3_T → r2_L3_K1 → r2_L3_K2` (đã khóa v1):**
  - Lượt `K1 (TV1)` kiểm trên `r2_L3_T.csv` → xuất `r2_L3_K1.csv` (75 hộp, 3 dòng `audit_log_r2.csv`): chỉnh 2 hộp cắt nóc nhẹ `E3` (`s01f16 #5104` Bus `h 3,15→3,30`, `s01f26 #5029` Car `h 1,54→1,70`) và bật `occluded=1` cho `s01f26 #5105` Pedestrian (`E8`, bị đầu xe `#5028` che >30% trên `cam08`).
  - Lượt `K2 (TV4)` kiểm trên `r2_L3_K1.csv` → xuất **`r2_L3_K2.csv` (75 hộp, khóa v1 của `L3`)**, ghi 2 dòng `audit_log_r2.csv`: hạ đáy 2 xe xanh (`s01f46 #5062` và `s01f56 #5081`, `E2`, đáy lơ lửng `+0,19–0,20 m` trên nền `-1,85 m`).
  - Cả 3 snapshot vòng 2 giữ nguyên **3 cờ nhầm** đã xác minh qua camera/Side (`#5032`, `#5038`, `#5041`); **0 lỗi nặng**, **0 cờ** `R_ROOF_CLIP`, `R_LW_SWAP`, `R_HEADING_PCA`, `R_SIZE`, `R_PTS`, `R_DAY_WIDE`.

### 2.2. Vai K1 phần `L1` (`r2_L1_T.csv` → `r2_L1_K1.csv` + `audit_log_r2.csv`)
- Kiểm tra toàn bộ **95 cuboid** trong `r2_L1_T.csv` (11 cờ cổng QC) bằng đối chiếu LiDAR Side/BEV và 7 camera; phát hiện bản `r2_L1_T` xuất phát từ bản K1 vòng 1 (cộng thêm 5 hộp mới `#3983–#3987`, trong đó 4 hộp đúng và `#3986` là thân cây sơn trắng) nên 8 lỗi từng sửa ở K2 vòng 1 bị quay về bản cũ.
- Xuất **`ket-qua/snapshots/r2_L1_K1.csv` (91 cuboid)** và ghi **14 dòng `luot=2`** vào `ket-qua/audit_log_r2.csv`:
  - **`E1` nặng (2 ca):** xoay lại 180° cho `s01f01 #3604` (`358,9°→178,9°`) và `#3615` (`6,5°→186,5°`) theo hướng di chuyển `-x` trên `cam06` (`co_bi_script_co = khong`).
  - **`E6` hộp ma (4 ca, đã xóa):** `s01f01 #3614` (đảo giao thông bê tông), `s01f41 #3707` (gốc cây/biển báo, `co_bi_script_co = co`), `s01f41 #3986` (thân cây sơn trắng mới thêm ở vòng 2, `co_bi_script_co = khong`), `s01f51 #3739` (bãi xe đạp công cộng không người, `co_bi_script_co = co`).
  - **`E3` cắt nóc (5 ca, `ĐX-03`):** `s01f01 #3607` (`h 1,62→1,80`), `#3608` (`h 1,49→1,92`), `s01f21 #3644` (`h 1,45→1,66`), `s01f31 #3674` (`h 1,52→1,92`), `s01f51 #3732` (`h 1,49→1,85`, khôi phục `3→26` điểm, `co_bi_script_co = co`).
  - **`E2` sai đáy (2 ca, `ĐX-01`):** `s01f11 #3630` (`z -1,39→-1,15, h 1,52→1,60`, khôi phục `4→13` điểm, `co_bi_script_co = co`), `s01f41 #3689` (`z -0,85→-1,04, h 1,45→1,50`, đưa đáy từ `-1,57` xuống `-1,79 m` khớp nền `-1,81 m`).
  - **`E8` che khuất (1 ca):** `s01f21 #3644` (`occluded 0→1`, `co_bi_script_co = co`).
- **Cổng QC `ket-qua/checks.py`:** giảm từ **11 cờ → 4 cờ** (`#3622, #3625` bồn cây phân cách; `#3628` người trong nhà chờ kính; `#3714` người đạp xe sát hàng cây — cả 4 đều là cờ nhầm đã xác minh). Quét `cam07`/`cam08` không còn `E5`. Bàn giao cho K2 (`TV2`).

### 2.3. Vai K2 phần `L2` (`r2_L2_K1.csv` → `r2_L2_K2.csv`, đã khóa v1)
- Kiểm tra lượt cuối trên `r2_L2_K1.csv` (92 hộp, 18 cờ) cùng quét cụm LiDAR `≤ 30 m`; xuất **`ket-qua/snapshots/r2_L2_K2.csv` (93 hộp, khóa v1 của `L2`)** và ghi **2 dòng `luot=3`** vào `audit_log_r2.csv`:
  - **`s01f24 #5565` (`Cyclist`, `E5` nặng, `co_bi_script_co = khong`):** bổ sung người đi xe máy chờ vạch qua đường cách `7,6 m` (`cam07/cam08`, 541 điểm LiDAR) bị T và K1 bỏ sót.
  - **`s01f54 #5545` (`Car`, `E2` chính, `co_bi_script_co = co`):** hạ `z -0,49 → -1,08` vì hộp cao hơn nóc xe `0,60 m` và đáy lơ lửng.
- **Cổng QC `ket-qua/checks.py`:** giảm **18 → 17 cờ** (toàn bộ 17 cờ còn lại đã xác minh).

---

## 3. Sản phẩm vai phụ trách Sprint Script (Vòng 1 đầy đủ & Vòng 2)

- **Nâng cấp `ket-qua/checks.py` lên 10 luật:** bổ sung `R_LW_SWAP` (`E1`) thực thi trực tiếp đề xuất `ĐX-06` đã duyệt trong `guideline_v1.md` (bắt 100% hộp `Car`/`Truck`/`Bus`/`Cyclist` có `l < w`, 0 cờ nhầm).
- **Đo lại Vòng 1 trên đủ cả 4 phần việc `L1–L4` (`ket-qua/script_eval_r1.json`, `ket-qua/flags_eval_r1.csv`):**
  - **Recall:** tăng từ **`2/140` (1,4%)** (starter) lên **`119/140` (85,0%)** (gấp 60×).
  - **Precision tối thiểu:** tăng từ **`2/265` (0,8%)** (starter) lên **`119/519` (22,9%)** (gấp 29×; trên `L1+L3` sạch đạt `27/49 = 55,1%`).
  - Luật mạnh nhất: `R_ROOF_CLIP` (**5/7 = 71,4%**), `R_LW_SWAP` (**92/184 = 50,0%** theo audit, thực tế **184/184 = 100%** lỗi thật), `R_HEADING_PCA` (**14/28 = 50,0%**, thực tế **28/28 = 100%**), `R_OCCLUDED_RAY` (**1/2 = 50,0%**, thực tế **2/2 = 100%**).
- **Đo Vòng 2 đầy đủ 4 phần việc `L1–L4` (`ket-qua/script_eval_r2.json`, `ket-qua/flags_eval_r2.csv`):** `118` dòng so được + `4` `E5` ngoài mẫu → **Recall = `98/118 (83,1%)`**, **Precision tối thiểu = `98/467 (21,0%)`** (`R_OCCLUDED_RAY` **100%**, `R_ROOF_CLIP` **50,0%**, `R_LW_SWAP` **50,0%**). Đã cập nhật đầy đủ trong `ket-qua/script_report.md`.

---

## 4. Theo dõi điểm yếu cá nhân & mục tiêu Vòng 2 (7 điểm Rubric)

| Chỉ mục | Số liệu của TV3 |
| :--- | :--- |
| **Điểm yếu Vòng 1 (Tác giả `L3`)** | Lỗi `E3` (cắt nóc khi hạ đáy `z`) chiếm `6/14` tổng lỗi của `L3` (trong đó `4/7 = 57,1%` lỗi `nguon_loi = T`, tương đương **`0,53` lỗi `E3` / 10 hộp**). |
| **Hành động đo được ở Vòng 2** | Kiểm lại nắp hộp ở view Side (`≤ 0,10 m`, `ĐX-03`) sau mọi chỉnh `z` và bắt buộc chạy `ket-qua/checks.py` (`R_ROOF_CLIP`) trước khi xuất `r2_L3_T.csv`. |
| **Mục tiêu đã chốt trước Vòng 2** | Giảm số lỗi `E3` trên `L3` từ `6` xuống `≤ 2` (`member_report_v0.md`) / tỷ lệ lỗi `E3` tác giả giảm từ `0,53` xuống `0,00` lỗi / 10 hộp. |
| **Kết quả Vòng 2 (đã khóa `r2_L3_K2.csv`)** | Tổng lỗi `L3` giảm từ **`14` → `5` (`-64,3%`)** (`0` lỗi nặng); lỗi **`E3` của `L3` giảm từ `6` → `2`** (tỷ lệ lỗi `E3` trên 10 hộp giảm từ `0,80` → `0,27`; riêng `E3` nguồn `T` giảm từ `4/75 = 0,53` → `2/75 = 0,27` lỗi/10 hộp) → **đạt 100% mục tiêu `E3 ≤ 2` trong `member_report_v0.md`** (`(2 − 6)/(2 − 6) = 1,00`). |
