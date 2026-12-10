# Báo cáo Script Kiểm Lỗi · Day 24 (Nhóm ChillCungAi)

- **Phụ trách (Script lead):** `TV3` (Nguyễn Quốc Thắng · bí danh `Thang`)
- **Tệp script:** `ket-qua/checks.py` (**10 luật**: 3 luật starter + 7 luật mới, đã cập nhật luật `R_LW_SWAP` theo đề xuất `ĐX-06` đã duyệt trong `guideline_v1.md`)
- **Phạm vi đo Vòng 1 (đầy đủ 4 phần việc `L1–L4`):** chạy trên đủ 8 snapshot tiền kiểm (`r1_L1..L4_T.csv`, `r1_L1..L4_K1.csv`) đối chiếu với toàn bộ **150 dòng** trong `ket-qua/audit_log_r1.csv` (`140` dòng so được + `10` dòng `E5` ngoài mẫu).
- **Lệnh đo Vòng 1 chuẩn đã chạy:**
  ```powershell
  python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "<DATA_VF>" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
  ```

---

## 1. Danh sách 10 luật trong `ket-qua/checks.py`

| Luật | Nguồn | Mã lỗi | Tiêu chí kỹ thuật |
| :--- | :--- | :---: | :--- |
| `R_DAY` | Starter | `E2` | Đáy hộp lệch `ground_z` (vòng 4 m, ≥ 12 điểm nền) `> 0,30 m`. |
| `R_SIZE` | Starter | `E3` | Kích thước `(l, w, h)` ngoài khoảng Bảng 4.3 VF `± 15%`. |
| `R_PTS` | Starter | `E6` | Số điểm LiDAR trong hộp `< 5`. |
| `R_DAY_WIDE` | **Mới (TV3)** | `E2` | Khi `ground_z` (4 m) trả `None` ở vùng thưa/xa (`> 25 m`), ước lượng nền trên vòng mở rộng 8 m (≥ 8 điểm nền); gắn cờ nếu `|bottom - ground_wide| > 0,35 m`. |
| `R_CLUTTER` | **Mới (TV3)** | `E6` | Phát hiện hộp ma đặt vào dải bụi cây/hàng rào: đếm điểm ở dải độ cao thân `[bottom+0,35, top+0,50]` trong vành ngoài `1,2 m` (đã loại điểm thuộc hộp lân cận); gắn cờ khi `Pedestrian`/`Cyclist` có ≥ 20 điểm vành và tỷ lệ `ring/in ≥ 0,80`, hoặc xe thưa điểm (`≤ 15` điểm) có ≥ 8 điểm vành và `ring/in ≥ 1,0`. |
| `R_OVERLAP` | **Mới (TV3)** | `E6` | Hai cuboid cùng frame chồng lấn `BEV-IoU > 0,30` (hộp trùng). |
| `R_ROOF_CLIP` | **Mới (TV3)** | `E3` | Phát hiện hộp xe cắt nóc (chiều cao `h` quá thấp hoặc bị hạ `z` quá sâu): có điểm nằm ngay trên nắp hộp `(top+0,02, top+0,65]` trong cùng diện tích `(l, w)` đạt `(≥ 8 điểm và ≥ 45% cột điểm)` hoặc `(≥ 35 điểm và ≥ 20% cột điểm)`. |
| `R_HEADING_PCA` | **Mới (TV3)** | `E1` | Hai nhánh: (a) PCA điểm không phải mặt đất trong bán kính `2,5 m` (`≥ 300` điểm, `λ1/λ2 ≥ 4,0`, trải dài `≥ 2,5 m`) lệch trục chính `> 45°` so với `yaw` (bắt xe xoay ngang 90°); (b) ≥ 2 xe cùng làn hẹp (`|lat| ≤ 1,6 m`, khoảng cách `3,5–20 m`) đồng thuận hướng trong `25°` nhưng hộp hiện tại ngược `≥ 150°`. |
| `R_LW_SWAP` | **Mới v1 (TV3 · ĐX-06)** | `E1` | Phát hiện lỗi đổi chỗ cạnh dài/rộng (`l < w`) gây lệch trục đầu xe 90° trên các lớp có hướng (`Car`, `Truck`, `Bus`, `Cyclist`), thực thi trực tiếp quy tắc `R-ChillCungAi-1` (`ĐX-06`) của `guideline_v1.md`. |
| `R_OCCLUDED_RAY` | **Mới (TV3)** | `E8` | Khi `occluded = 0`, kiểm tra chiếu góc phương vị từ ego `(0,0)`: nếu có hộp rất gần (`≤ 4,5 m`) che `≥ 90%` góc nhìn của hộp ở dải `6–20 m`, gắn cờ thiếu thuộc tính che khuất. |

---

## 2. So sánh với Starter và Kết quả đo Vòng 1 (`script_eval_r1.json`)

### 2.1. Tổng quan toàn nhóm `L1–L4` (Starter vs `ket-qua/checks.py`)

| Phiên bản | Phạm vi | Audit so được | Audit ngoài mẫu | Số cờ | Số cờ khớp | Recall | Precision tối thiểu |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `scripts/checks_starter.py` (3 luật) | Toàn bộ `L1–L4` (8 snapshot) | 140 | `E5`: 10 | 265 | 2 | **2/140 (1,4%)** | **2/265 (0,8%)** |
| **`ket-qua/checks.py` (10 luật)** | **Toàn bộ `L1–L4` (8 snapshot)** | **140** | **`E5`: 10** | **519** | **119** | **119/140 (85,0%)** | **119/519 (22,9%)** |
| *(Tham chiếu không có lỗi hàng loạt L4)* | `L1 + L3` (4 snapshot) | 45 | `E5`: 1 | 49 | 27 | **27/45 (60,0%)** | **27/49 (55,1%)** |

- **Giải thích `audit_ngoai_mau = {"E5": 10}`:** 10 dòng `E5` (thiếu vật: `L1` 1, `L2` 7, `L4` 2) là vật chưa tồn tại hộp trong snapshot tiền kiểm nên nằm ngoài phạm vi đối chiếu cờ trên hộp có sẵn (`150 - 10 = 140` dòng so được).
- **Giải thích vì sao `precision_toi_thieu = 22,9%` trên toàn bộ `L1–L4` là cận dưới rất chặt:**
  1. Ở `L4`, `r1_L4_T.csv` có `92` hộp `≤ 50 m` bị đảo `l < w` (`E1`), nhưng `K1 (TV1)` ghi `0` lỗi ở lượt 2 và `K2 (TV2)` mới sửa ở lượt 3 (`r1_L4_K1.csv`). Do đó toàn bộ **92 cờ `R_LW_SWAP`** và **14 cờ `R_HEADING_PCA`** trên `r1_L4_T.csv` đều bị tính `khop_audit = 0` dù 100% là lỗi thật!
  2. Ngoài ra, starter `R_SIZE` gắn **190 cờ `E3`** trên chính các hộp đảo `l/w` của `r1_L4_T` & `r1_L4_K1`, trong khi nhật ký ghi mã nguyên nhân gốc là `E1` (`0/190` khớp mã). Chỉ riêng hai hiệu ứng lệch lượt/lệch mã trên `L4` đã chiếm ~`282/400` cờ không khớp.

### 2.2. Kết quả Vòng 1 toàn nhóm `L1–L4` theo Mã lỗi

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Ghi chú |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `E1` | 96 | 184 | 92 | **92/96 (95,8%)** | **92/184 (50,0%)** | `R_LW_SWAP` bắt **92/92** hộp đảo `l < w` trong `≤ 50 m` ở `r1_L4_K1` (2 hộp còn lại của L4 nằm `> 50 m`, 2 ca `L1` `#3604`/`#3615` là ngược đầu làn cắt ngang); 92 cờ còn lại nằm trên `r1_L4_T` (lỗi thật K1 bỏ lọt). |
| `E2` | 18 | 97 | 8 | 8/18 (44,4%) | 8/97 (8,2%) | `R_DAY_WIDE` bắt 6/8 ca khớp ở xe xa (`> 25 m`); phần lớn cờ chưa khớp đến từ `r1_L2_T/K1` (xe sát bồn cây/lề dốc, chưa có dòng E2 ở L2 vòng 1) và `R_DAY` nhiễu bồn cây. |
| `E3` | 7 | 197 | 5 | **5/7 (71,4%)** | 5/197 (2,5%) | `R_ROOF_CLIP` đạt **5/7 (71,4%)**; 190 cờ `E3` còn lại đến từ starter `R_SIZE` trên hộp đảo `l/w` của `L4` (audit ghi mã `E1`). |
| `E6` | 16 | 39 | 13 | **13/16 (81,2%)** | 13/39 (33,3%) | `R_CLUTTER` bắt toàn bộ cụm bụi cây `x ≈ 31 m` và xe đạp đỗ không người `#3739` ở `L1`. |
| `E8` | 3 | 2 | 1 | 1/3 (33,3%) | **1/2 (50,0%)** | `R_OCCLUDED_RAY` bắt đúng `#3644` (`L1`); cờ thứ 2 nằm trên chính `#3644` ở `r1_L1_T` (lỗi thật K1 bỏ lọt). |

### 2.3. Kết quả Vòng 1 toàn nhóm `L1–L4` theo Luật

| Luật | Mã lỗi | Số cờ | Khớp | Precision tối thiểu (tử/mẫu) | Nhận xét |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `R_ROOF_CLIP` | `E3` | 7 | 5 | **5/7 (71,4%)** | Precision cao nhất toàn bộ tập luật; bắt trúng 4/4 ca cắt nóc `L3` và `#3732` trên `L1`. |
| `R_LW_SWAP` | `E1` | 184 | 92 | **92/184 (50,0%)** | Thực tế **184/184 (100%)** là lỗi thật (`92` trên `r1_L4_K1` khớp audit + `92` trên `r1_L4_T` bị K1 bỏ lọt); `0` cờ nhầm trên `L1, L2, L3` và toàn bộ vòng 2. |
| `R_HEADING_PCA` | `E1` | 28 | 14 | **14/28 (50,0%)** | Thực tế **28/28 (100%)** là lỗi thật (`14` trên `r1_L4_K1` + `14` trên `r1_L4_T`). |
| `R_OCCLUDED_RAY` | `E8` | 2 | 1 | **1/2 (50,0%)** | Thực tế **2/2** cờ đều rơi vào đúng `#3644` (`r1_L1_T` và `r1_L1_K1`). |
| `R_CLUTTER` | `E6` | 34 | 13 | **13/34 (38,2%)** | Đóng góp chính cho `E6` (`13/16` recall toàn nhóm; trên `L1+L3` đạt `13/18 = 72,2%`). |
| `R_DAY_WIDE` | `E2` | 27 | 6 | 6/27 (22,2%) | Khắc phục điểm mù của starter `R_DAY` trên xe xa (`> 25 m`); trên `L1+L3` đạt `6/7 = 85,7%`. |
| `R_DAY` | `E2` | 70 | 2 | 2/70 (2,9%) | Starter bị nhiễu nặng bởi dải cây phân cách nâng cao (`#3622`, `#3625`, `#5032`) và lề đường dốc ở `L2`. |
| `R_PTS` | `E6` | 5 | 0 | 0/5 (0,0%) | Gắn cờ `#3630` và `#3732` — đều là lỗi thật nhưng audit ghi mã gốc `E2`/`E3`. |
| `R_SIZE` | `E3` | 190 | 0 | 0/190 (0,0%) | Cả 190 cờ đều rơi vào các hộp đảo `l/w` của `L4` (audit ghi `E1`). |
| `R_OVERLAP` | `E6` | 0 | 0 | `null` (0/0) | `null` vì mẫu số = 0 (không có cặp hộp chồng lấn `> 0,30` IoU trong vòng 1; xem minh họa ở mục 4). |

---

## 3. Kiểm tra bằng `bev_viz.py` & Camera: Cờ đúng, Cờ nhầm và Lỗi thật người bỏ lọt

Đã xuất hình BEV + Side cục bộ (`ket-qua/bev/r1_L1_T`, `r1_L1_K1`, `r1_L3_T`, `r1_L3_K1`; không commit lên fork Public).

### 3.1. Ba ví dụ cờ đúng (`khop_audit = 1`)
1. **`r1_L1_T.csv · s01f41 #3708` (`Cyclist`, `E6 / R_CLUTTER`):** Hộp `54` điểm nằm chìm trong dải bụi cây liên tục dọc `x ≈ 31 m` (`ring_mid = 78`, tỷ lệ `1,44 ≥ 0,80`). Khớp nhật ký K1 xóa hộp ma.
2. **`r1_L1_T.csv · s01f01 #3605` (`Car`, `E2 / R_DAY_WIDE`):** Xe cách `48,5 m`, starter `R_DAY` bỏ sót vì vòng 4 m thiếu 12 điểm nền; `R_DAY_WIDE` ước lượng nền vòng 8 m và bắt đúng đáy hộp lơ lửng `+0,66 m`.
3. **`r1_L3_T.csv · s01f26 #5030` (`Car`, `E3 / R_ROOF_CLIP`) & `r1_L4_K1.csv · s01f09 #1177` (`Car`, `E1 / R_LW_SWAP` + `R_HEADING_PCA`):** Trên `#5030`, `210/740 (28,4%)` điểm nóc nằm trên nắp hộp; trên `#1177`, `l = 1,78 < w = 4,33` bị bắt tức thì bởi cả `R_LW_SWAP` và `R_HEADING_PCA`.

### 3.2. Hai ví dụ cờ nhầm thật sự (`khop_audit = 0`, xác minh qua BEV + camera)
1. **`r1_L1_T`/`r1_L1_K1 · s01f11 #3622` & `r1_L3_T · s01f26 #5032` (`Car`, `E2 / R_DAY`):** Vòng 4 m của `ground_z` lấy nhầm ngọn bồn cây phân cách đỏ nâng cao (`-0,91 m` / `-1,46 m`) thay vì mặt đường làn ngược chiều (`≈ -1,85 m` / `-2,02 m`).
2. **`r1_L1_T`/`r1_L1_K1 · s01f11 #3628` (`Pedestrian`, `E6 / R_CLUTTER`):** Người đi bộ thật đứng trong nhà chờ xe buýt kính (`cam01`/`cam07`); vách kính tạo `439` điểm xung quanh (`ratio = 2,48`), gây cờ nhầm với bụi cây. Khi qua cổng QC vòng 2, giữ hộp và ghi rõ lý do.

### 3.3. Bằng chứng `precision_toi_thieu` là cận dưới
- Trên `r1_L4_T.csv`, `R_LW_SWAP` và `R_HEADING_PCA` gắn cờ `92` hộp đảo `l/w` (`E1`) bị K1 (`TV1`) bỏ lọt hoàn toàn ở lượt 2 và K2 (`TV2`) phải sửa ở lượt 3.
- Trên `r1_L1_T.csv`, script sớm gắn cờ `#3732` (`E3 / R_ROOF_CLIP`), `#3644` (`E8 / R_OCCLUDED_RAY`) và `#3739` (`E6 / R_CLUTTER`) — cả 3 đều là lỗi thật bị K1 bỏ lọt ở lượt 2 và K2 mới xác nhận ở lượt 3.

---

## 4. Minh họa các luật có 0 cờ khớp hoặc cần test bổ sung (ghi riêng ngoài số đo)

| Luật | Ca minh họa | Loại dữ liệu | Kết quả chạy `ket-qua/checks.py` |
| :--- | :--- | :--- | :--- |
| `R_HEADING_PCA` (nhánh PCA 90°) | `r0_L3.csv · s01f46 #5075` (xe van China Post sát ego `3,8 m`, PointPillars xoay ngang `355,2°` thay vì `270°`) | Dữ liệu VF thật (trước khi T sửa) | Bắt đúng `s01f46,5075,E1,R_HEADING_PCA` (`8.976` điểm, `λ1/λ2 = 4,34`, `span = 2,65 m`, lệch trục `79,0°`); sau khi sửa ở `r1_L3_T.csv`, cờ tắt và `0` cờ nhầm. |
| `R_HEADING_PCA` (nhánh cùng làn 180°) | 3 xe thẳng hàng (`x = 3 m`, `y = -8, -15, -22 m`), xe giữa đảo đầu `180°` | Ca tự tạo (unit test) | Bắt đúng `E1` trên xe giữa; `0` cờ nhầm trên 2 xe đúng hướng. |
| `R_LW_SWAP` (`ĐX-06`) | `r1_L4_K1.csv · s01f09 #1177` (`l = 1,78 < w = 4,33`) | Dữ liệu VF thật | Bắt đúng `92/92` hộp `≤ 50 m` bị đảo `l/w`; sau khi K2 sửa (`r1_L4_K2.csv`), còn `0` cờ `R_LW_SWAP`. |
| `R_OVERLAP` | 2 hộp `Car` tại `(10,0; 0,0)` và `(10,8; 0,2)`, `BEV-IoU = 0,571 > 0,30` | Ca tự tạo (unit test) | Bắt đúng `E6` trên cả hai hộp chồng lấn. |

*(10/10 luật đều vượt qua kiểm thử tự động trên cả ca lỗi tổng hợp lẫn hộp sạch 0 cờ.)*

---

## 5. Vận hành Cổng QC Vòng 2 (T6) & Kết quả đo hiện tại

### 5.1. Tiến độ Cổng QC qua từng lượt Vòng 2

| Phần việc | Xuất phát (`r1_K2`) | Sau lượt `T` (`r2_T`) | Sau lượt `K1` (`r2_K1`) | Sau lượt `K2` (`r2_K2`) | Lý do các cờ còn lại (đã xác minh qua camera/Side) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **`L1`** | 4 cờ (87 hộp) | **11 cờ** (95 hộp) | **4 cờ** (91 hộp) | **4 cờ** (91 hộp, **khóa v1**) | `r2_L1_T` xuất phát từ bản K1 vòng 1 nên tái xuất 5 hộp lỗi bị script bắt (`#3630`, `#3644`, `#3707`, `#3732`, `#3739`); K1 (`TV3`) xử lý sạch cả 5 hộp (cùng 8 lỗi khác không bị cờ); K2 (`TV2`) xác nhận không có lỗi sót và khóa `r2_L1_K2.csv`. 4 cờ giữ lại đều là cờ nhầm: `#3622`, `#3625` (bồn cây phân cách), `#3628` (nhà chờ kính), `#3714` (người đạp xe sát hàng cây). |
| **`L2`** | 32 cờ (95 hộp) | **20 cờ** (93 hộp) | **18 cờ** (92 hộp) | **17 cờ** (93 hộp, **khóa v1**) | K1 (`TV4`) xử lý `#5506` (`E4`), `#5513` (`E6`), `#5562` (`E3`); K2 (`TV3`) xử lý `#5545` (`E2`, bị script cờ) và thêm `#5565` (`E5` nặng). 17 cờ còn lại là xe/người sát bồn cây/lề đường dốc đã xác minh camera. |
| **`L3`** | 3 cờ (75 hộp) | **3 cờ** (75 hộp) | **3 cờ** (75 hộp) | **3 cờ** (75 hộp, **khóa v1**) | T (`TV3`) chỉnh 6 hộp (`ĐX-01`/`ĐX-03`), K1 (`TV1`) chỉnh 3 hộp (`#5104, #5029, #5105`), K2 (`TV4`) chỉnh 2 hộp (`#5062, #5081`); 0 cờ `R_ROOF_CLIP`/`R_LW_SWAP`/`R_HEADING_PCA`/`R_SIZE`/`R_PTS`. 3 cờ giữ lại đều là cờ nhầm đã xác minh: `#5032` (bồn cây phân cách `R_DAY`), `#5038` & `#5041` (người đạp xe thật `R_CLUTTER`). |
| **`L4`** | 21 cờ (100 hộp) | **218 cờ** (100 hộp) | **218 cờ** (100 hộp) | **218 cờ** (103 hộp) | `r2_L4_T` xuất phát từ bản `r1_L4_K1` nên 92 hộp `≤ 50 m` tiếp tục bị `R_LW_SWAP` + `R_SIZE` gắn cờ (`audit_log_r2.csv` ghi 94 dòng `E1` `da_sua=khong` chờ phân xử). |

### 5.2. Kết quả đo `script_eval.py --round 2` toàn nhóm `L1–L4` (`script_eval_r2.json`)
- **Lệnh đo đã chạy:**
  ```powershell
  python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "<DATA_VF>" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
  ```
- **Phạm vi đo:** đủ 8 snapshot tiền kiểm (`r2_L1..L4_T.csv`, `r2_L1..L4_K1.csv`) đối chiếu `122` dòng `ket-qua/audit_log_r2.csv` (`118` dòng so được + `4` dòng `E5` ngoài mẫu).
- **Tổng quan Vòng 2 (`ket-qua/checks.py`, 10 luật):** `co = 467`, `khop = 98`, **Recall = `98/118 (83,1%)`**, **Precision tối thiểu = `98/467 (21,0%)`**.

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `E1` | 96 | 184 | 92 | **92/96 (95,8%)** | **92/184 (50,0%)** |
| `E2` | 5 | 65 | 1 | 1/5 (20,0%) | 1/65 (1,5%) |
| `E3` | 9 | 190 | 3 | 3/9 (33,3%) | 3/190 (1,6%) |
| `E4` | 1 | 0 | 0 | 0/1 (0,0%) | `null` (0/0) |
| `E6` | 5 | 27 | 1 | 1/5 (20,0%) | 1/27 (3,7%) |
| `E8` | 2 | 1 | 1 | **1/2 (50,0%)** | **1/1 (100,0%)** |

- **Luật nổi bật ở Vòng 2:** `R_OCCLUDED_RAY` **1/1 (100%)**, `R_ROOF_CLIP` **2/4 (50,0%)**, `R_LW_SWAP` **92/184 (50,0%)** (thực tế 184/184 = 100% lỗi thật trên `r2_L4_T/K1`), `R_HEADING_PCA` **14/28 (50,0%)**. Toàn bộ 12 snapshot vòng 2 (`r2_L1..L4_{T,K1,K2}.csv`) đã hoàn tất và khóa bản nhãn v1.

### 5.3. Chi phí sửa pre-label (`scripts/prelabel.py cost`)
- `L1` (`r0_L1.csv` → `r1_L1_K2.csv`): `151` → `87` hộp, `chi_phi_sua = 41,9 / 87` → tiết kiệm **51,8%**.
- `L2` (`r0_L2.csv` → `r1_L2_T.csv`): `109` → `90` hộp, `chi_phi_sua = 18,6 / 90` → tiết kiệm **79,3%**.
- `L3` (`r0_L3.csv` → `r1_L3_K2.csv`): `90` → `75` hộp (`kept=45, edited=23, deleted=22, added=7`), `chi_phi_sua = 25,1 / 75` → tiết kiệm **66,5%**; sang `r2_L3_T.csv`: `kept=44, edited=24, deleted=22, added=7`, `chi_phi_sua = 25,6 / 75` → tiết kiệm **65,9%**.
