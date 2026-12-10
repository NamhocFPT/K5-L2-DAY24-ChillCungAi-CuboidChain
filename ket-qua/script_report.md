# Báo cáo Script Kiểm Lỗi · Day 24 (Nhóm ChillCungAi)

- **Phụ trách (Script lead):** `TV3` (Nguyễn Quốc Thắng · bí danh `Thang`)
- **Tệp script:** `ket-qua/checks.py` (9 luật: 3 luật starter + 6 luật mới)
- **Phạm vi đo hiện tại (Vòng 1):** Hai phần việc đã hoàn tất đầy đủ 3 lượt `T/K1/K2` và nhật ký kiểm là **`L1` và `L3`** (`r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L3_T.csv`, `r1_L3_K1.csv`) đối chiếu với `ket-qua/audit_log_r1.csv` (**46 dòng**: `L1` gồm 24 dòng lượt 2 + 8 dòng lượt 3; `L3` gồm 8 dòng lượt 2 + 6 dòng lượt 3).
  - *Ghi chú tiến độ nhóm:* Hiện `L2` đã có snapshot vòng 1 nhưng chưa có dòng trong `audit_log_r1.csv`; `L4` mới có `r1_L4_T.csv`. Khi cả 4 phần việc đủ snapshot & audit vòng 1, chạy lại lệnh chuẩn với `--schedule ket-qua/schedule.csv`.
- **Lệnh đo đã chạy:**
  ```powershell
  python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule local/schedule_L1_L3.csv --data-vf "<DATA_VF>" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
  ```

---

## 1. Danh sách 9 luật trong `ket-qua/checks.py`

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
| `R_OCCLUDED_RAY` | **Mới (TV3)** | `E8` | Khi `occluded = 0`, kiểm tra chiếu góc phương vị từ ego `(0,0)`: nếu có hộp rất gần (`≤ 4,5 m`) che `≥ 90%` góc nhìn của hộp ở dải `6–20 m`, gắn cờ thiếu thuộc tính che khuất. |

---

## 2. So sánh với Starter và Kết quả đo Vòng 1 (`script_eval_r1.json`)

### 2.1. Tổng quan trên `L1 + L3` (Starter vs `ket-qua/checks.py`)

| Phiên bản | Snapshot chạy | Audit so được | Audit ngoài mẫu | Số cờ | Số cờ khớp | Recall | Precision tối thiểu |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `scripts/checks_starter.py` | `r1_L1_T`, `r1_L1_K1`, `r1_L3_T`, `r1_L3_K1` | 45 | `E5`: 1 | 16 | 2 | **2/45 (4,4%)** | **2/16 (12,5%)** |
| **`ket-qua/checks.py` (9 luật)** | `r1_L1_T`, `r1_L1_K1`, `r1_L3_T`, `r1_L3_K1` | 45 | `E5`: 1 | 49 | 27 | **27/45 (60,0%)** | **27/49 (55,1%)** |

- **Giải thích `audit_ngoai_mau = {"E5": 1}`:** Dòng `s01f01 #3751` (`Truck`, `E5` thiếu vật do K1 thêm mới ở lượt 2) không có hộp tương ứng trong `r1_L1_T.csv` nên nằm ngoài phạm vi chấm cờ trên hộp sẵn có (`46 - 1 = 45` dòng audit so được).

### 2.2. Kết quả theo Mã lỗi

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Ghi chú |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `E1` | 2 | 0 | 0 | 0/2 (0,0%) | `null` (0/0) | `null` vì mẫu số = 0 (chưa có cờ `E1` trên `L1+L3`); 2 ca ngược đầu `#3604`, `#3615` ở làn cắt ngang chỉ có 2 xe tách làn, không đủ ≥ 2 xe cùng làn thẳng để nhánh đồng thuận kích hoạt (cần đối chiếu `cam06`). |
| `E2` | 18 | 20 | 8 | 8/18 (44,4%) | 8/20 (40,0%) | `R_DAY_WIDE` bắt 6/8 ca khớp ở xe xa (`> 25 m`); các ca `L3` lượt 3 có độ lệch `0,22–0,27 m` nhỏ hơn ngưỡng `0,30 m` của `R_DAY`. |
| `E3` | 7 | 6 | 5 | **5/7 (71,4%)** | **5/6 (83,3%)** | `R_ROOF_CLIP` bắt 4/4 ca cắt nóc trên `r1_L3_T` (`#5008`, `#5102`, `#5030`, `#5036`) và `#3732` trên `r1_L1_K1`; cờ thứ 6 (`#3732` trên `r1_L1_T`) cũng là lỗi thật K1 bỏ lọt. |
| `E6` | 15 | 21 | 13 | **13/15 (86,7%)** | **13/21 (61,9%)** | `R_CLUTTER` bắt toàn bộ cụm bụi cây `x ≈ 31 m` và xe đạp đỗ không người `#3739`. |
| `E8` | 3 | 2 | 1 | 1/3 (33,3%) | 1/2 (50,0%) | `R_OCCLUDED_RAY` bắt đúng `#3644` (`L1`); 2 ca `#5063`, `#5084` ở `L3` xa `35–39 m` (ngoài ngưỡng an toàn `≤ 20 m` nhằm tránh cờ nhầm). |

### 2.3. Kết quả theo Luật

| Luật | Mã lỗi | Số cờ | Khớp | Precision tối thiểu (tử/mẫu) | Nhận xét |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `R_DAY_WIDE` | `E2` | 7 | 6 | **6/7 (85,7%)** | Chính xác cao nhất; khắc phục điểm mù của starter `R_DAY` trên xe xa. |
| `R_ROOF_CLIP` | `E3` | 6 | 5 | **5/6 (83,3%)** | Hiệu quả rất cao trên cả `L1` và `L3`; thực tế 6/6 cờ đều đúng vật lý (cờ còn lại là `#3732` trên `r1_L1_T`). |
| `R_CLUTTER` | `E6` | 18 | 13 | **13/18 (72,2%)** | Đóng góp lớn nhất cho recall (`13/27` cờ khớp). |
| `R_OCCLUDED_RAY` | `E8` | 2 | 1 | **1/2 (50,0%)** | Thực tế cả 2 cờ đều rơi vào đúng `#3644` (`r1_L1_T` và `r1_L1_K1`). |
| `R_DAY` | `E2` | 13 | 2 | 2/13 (15,4%) | Starter bị nhiễu bởi dải cây phân cách nâng cao (`#3622`, `#3625`, `#5032`) và bắt kèm trên hộp ma bụi cây. |
| `R_PTS` | `E6` | 3 | 0 | 0/3 (0,0%) | Starter gắn cờ trên `#3630` và `#3732` — đều là hộp lỗi thật nhưng audit ghi mã nguyên nhân gốc `E2`/`E3`. |
| `R_SIZE` | `E3` | 0 | 0 | `null` (0/0) | `null` vì mẫu số = 0 (mọi hộp `L1+L3` nằm trong dải Bảng 4.3 ± 15%). |
| `R_OVERLAP` | `E6` | 0 | 0 | `null` (0/0) | `null` vì mẫu số = 0 (không có cặp hộp chồng lấn > 0,30 IoU trong `L1+L3`). |
| `R_HEADING_PCA` | `E1` | 0 | 0 | `null` (0/0) | `null` vì mẫu số = 0 trên `L1+L3` (xem minh họa trên dữ liệu thật `r0_L3` và ca tự tạo ở mục 4). |

---

## 3. Kiểm tra bằng `bev_viz.py`: Cờ đúng, Cờ nhầm và Lỗi thật người bỏ lọt

Đã xuất hình BEV + Side cục bộ (`ket-qua/bev/r1_L1_T`, `r1_L1_K1`, `r1_L3_T`, `r1_L3_K1`; không commit lên fork Public).

### 3.1. Ba ví dụ cờ đúng (`khop_audit = 1`)
1. **`r1_L1_T.csv · s01f41 #3708` (`Cyclist`, `E6 / R_CLUTTER`):** Hộp `54` điểm nằm chìm trong dải bụi cây liên tục dọc `x ≈ 31 m` (`ring_mid = 78`, tỷ lệ `1,44 ≥ 0,80`). Khớp nhật ký K1 xóa hộp ma.
2. **`r1_L1_T.csv · s01f01 #3605` (`Car`, `E2 / R_DAY_WIDE`):** Xe cách `48,5 m`, starter `R_DAY` bỏ sót vì vòng 4 m thiếu 12 điểm nền; `R_DAY_WIDE` ước lượng nền vòng 8 m và bắt đúng đáy hộp lơ lửng `+0,66 m`.
3. **`r1_L3_T.csv · s01f26 #5030` (`Car`, `E3 / R_ROOF_CLIP`) & `r1_L1_K1.csv · s01f51 #3732`:** Trên `#5030` có `210` điểm nóc xe MPV nằm phía trên nắp hộp (`210/740 = 28,4% ≥ 20%`); trên `#3732` có `23/26 = 88,5%` điểm nóc bị cắt. Cả hai đều khớp nhật ký tăng chiều cao `h`.

### 3.2. Hai ví dụ cờ nhầm thật sự (`khop_audit = 0`, xác minh qua BEV + camera)
1. **`r1_L1_T`/`r1_L1_K1 · s01f11 #3622` & `r1_L3_T · s01f26 #5032` (`Car`, `E2 / R_DAY`):** Vòng 4 m của `ground_z` lấy nhầm ngọn bồn cây phân cách đỏ nâng cao (`-0,91 m` / `-1,46 m`) thay vì mặt đường làn ngược chiều (`≈ -1,85 m` / `-2,02 m`).
2. **`r1_L1_T`/`r1_L1_K1 · s01f11 #3628` (`Pedestrian`, `E6 / R_CLUTTER`):** Người đi bộ thật đứng trong nhà chờ xe buýt kính (`cam01`); vách nhà chờ tạo `439` điểm xung quanh (`ratio = 2,48`), gây cờ nhầm với bụi cây. Khi làm cổng QC vòng 2, giữ hộp và ghi rõ lý do.

### 3.3. Bằng chứng `precision_toi_thieu` là cận dưới
Trên `r1_L1_T.csv`, script đã sớm gắn cờ `#3732` (`E3 / R_ROOF_CLIP`), `#3644` (`E8 / R_OCCLUDED_RAY`) và `#3739` (`E6 / R_CLUTTER`) — cả 3 đều là lỗi thật bị K1 bỏ lọt ở lượt 2 và K2 mới xác nhận ở lượt 3. Ngoài ra `R_PTS` gắn cờ `#3630` và `#3732` (đúng hộp lỗi thật nhưng audit ghi mã gốc `E2`/`E3`).

---

## 4. Minh họa các luật có 0 cờ khớp trên `L1+L3` (ghi riêng ngoài số đo)

| Luật | Ca minh họa | Loại dữ liệu | Kết quả chạy `ket-qua/checks.py` |
| :--- | :--- | :--- | :--- |
| `R_HEADING_PCA` (nhánh PCA 90°) | `r0_L3.csv · s01f46 #5075` (xe van China Post sát ego `3,8 m`, PointPillars xoay ngang `355,2°` thay vì `270°`) | Dữ liệu VF thật (trước khi T sửa) | Bắt đúng `s01f46,5075,E1,R_HEADING_PCA` (`8.976` điểm, `λ1/λ2 = 4,34`, `span = 2,65 m`, lệch trục `79,0°`); sau khi sửa ở `r1_L3_T.csv`, cờ tắt và 0 cờ nhầm. |
| `R_HEADING_PCA` (nhánh cùng làn 180°) | 3 xe thẳng hàng (`x = 3 m`, `y = -8, -15, -22 m`), xe giữa đảo đầu `180°` | Ca tự tạo (unit test) | Bắt đúng `E1` trên xe giữa; 0 cờ nhầm trên 2 xe đúng hướng. |
| `R_OVERLAP` | 2 hộp `Car` tại `(10,0; 0,0)` và `(10,8; 0,2)`, `BEV-IoU = 0,571 > 0,30` | Ca tự tạo (unit test) | Bắt đúng `E6` trên cả hai hộp chồng lấn. |
| `R_SIZE` | Hộp `Car` bị co chiều dài còn `2,50 m` (ngoài `3,23–6,10 m`) | Ca tự tạo (unit test) | Bắt đúng `E3`. |

*(9/9 luật đều vượt qua kiểm thử tự động trên cả ca lỗi tổng hợp lẫn hộp sạch 0 cờ.)*

---

## 5. Sẵn sàng Cổng QC Vòng 2 & Chi phí sửa Pre-label

- **Chạy thử cổng QC trên các snapshot hiện có của nhóm:**
  - `ket-qua/snapshots/r1_L3_K2.csv` (75 hộp): còn **3 cờ** (`s01f26 #5032` do dải phân cách của `R_DAY`; `#5038`, `#5041` xe đạp đứng sát bồn cây/lề của `R_CLUTTER`) — đều là cờ nhầm đã xác minh qua camera, sẵn sàng ghi lý do giữ nguyên.
  - `ket-qua/snapshots/r1_L1_K2.csv` (87 hộp): còn **4 cờ** (`#3622`, `#3625` của `R_DAY`; `#3628`, `#3714` của `R_CLUTTER`).
  - `ket-qua/snapshots/r1_L2_K1.csv` (93 hộp): **30 cờ** (`R_DAY`: 14, `R_DAY_WIDE`: 6, `R_CLUTTER`: 7, `R_SIZE`: 2, `R_PTS`: 1).
  - `ket-qua/snapshots/r1_L4_T.csv` (99 hộp): **161 cờ** (chủ yếu `R_SIZE` và 6 cờ `R_HEADING_PCA`) — cảnh báo sớm cho `TV4`/`TV1` rà lại kích thước và hướng của `L4`.
- **Chi phí sửa pre-label (`scripts/prelabel.py cost`):**
  - `L1` (`r0_L1.csv` → `r1_L1_K2.csv`): `151` → `87` hộp, `chi_phi_sua = 41,9` / `87` → tiết kiệm **51,8%**.
  - `L3` (`r0_L3.csv` dùng `best_config.json` → `r1_L3_K2.csv`): `90` → `75` hộp (`kept=45, edited=23, deleted=22, added=7`), `chi_phi_sua = 25,1` / `75` → tiết kiệm **66,5%**.
- **Kế hoạch Vòng 2 (T6):** Sau khi nhận Đơn đổi yêu cầu phút 145 và `guideline_v1.md`, cập nhật ngưỡng trong `ket-qua/checks.py` và chạy lại `script_eval.py --round 2 --schedule ket-qua/schedule_r2.csv`.
