# Quyết định Nghiệm thu QC 5 · Nhóm ChillCungAi (`K5-L2`)

> Đối chiếu hoàn toàn theo [Phiếu QC 5](../docs/qc5.html) và luật quyết định tại [mục 8.5 hướng dẫn lab](../docs/lab-day24.html#khuon-qc5).

---

## 1. Thông tin Lô đã khóa (bản nhãn v1)

| Trường thông tin | Giá trị đã khóa |
| :--- | :--- |
| **Mã lô và nhóm** | `DAY24-K5-L2-ChillCungAi` (4 phần việc `L1–L4`) |
| **Nguồn manifest & danh sách frame** | `local/frames.txt` (`24` frame `sequence_01`, SHA256: `6e795b944ca2d10f4625a0fc07215af90429e465ffe476e6c02130261f6fd36a`) |
| **Mốc commit & mã băm bộ snapshot v1** | Commit khóa bộ 4 snapshot v1 (`eb55ccf`, tổng SHA256 gộp: `98ca5feb04581990`): `r2_L1_K2.csv` (`a977599c6ad1ec9b`, 91 hộp), `r2_L2_K2.csv` (`68080d41a4c86b3a`, 93 hộp), `r2_L3_K2.csv` (`db65e75eacc3001a`, 75 hộp), `r2_L4_K2.csv` (`73157627bd5d604d`, 103 hộp) — **Tổng lô v1 = `362` cuboid (`≤ 50 m`)** |
| **Phiên bản guideline** | `ket-qua/guideline_v1.md` (áp dụng `ĐX-01` → `ĐX-06` đã được Coach duyệt trong `ket-qua/cr_form.csv`) |
| **Người ký & thời điểm** | `TV4` (Nguyễn Quang Thức · QA lead, cùng rà soát của `TV3` Script lead & cả nhóm) · `2026-12-10 22:40 UTC+7` |
| **Tổng số frame trong lô** | `24` frame (`6` frame/phần việc) |
| **Đối chiếu phiên bản & phạm vi** | **Đã đối chiếu (`yes`)** — toàn bộ 64 cuboid mẫu và 8 frame quét đều khớp đúng 4 tệp `r2_L1..L4_K2.csv` |

---

## 2. Kết quả Mẫu cuboid ([qc5.csv](qc5.csv)) & Quét frame ([qc5-frames.csv](qc5-frames.csv))

### 2.1. Tổng hợp Mẫu cuboid (`seed = 20261210`, bốc ngẫu nhiên phân tầng)

| Chỉ số nhập vào Phiếu QC 5 | Giá trị | Ngưỡng yêu cầu | Trạng thái |
| :--- | :---: | :---: | :---: |
| Số cuboid duy nhất đã kiểm (`boxes`) | **64** | `≥ 60` | Đạt |
| Số cuboid ở phần việc ít mẫu nhất (`minPart`) | **16** (`L1`: 16, `L2`: 16, `L3`: 16, `L4`: 16) | `≥ 10` | Đạt |
| Cuboid trong frame bẫy (`traps`: 8 frame giao lộ/che khuất) | **41** | `≥ 6` | Đạt |
| Độ phủ `Truck`/`Bus` và dải `30–50 m` (`coverage`) | **Đủ (`yes`)** — `12` `Truck`/`Bus`, `39` hộp ở dải `30–50 m` | Có đủ nếu tồn tại | Đạt |
| Lỗi nặng trong mẫu (`severeBoxes`) | **0** | `0` | Đạt |
| **Lỗi chính trong mẫu (`majorBoxes`)** | **16 / 64 (25,00%)** *(Wilson 95% CI: **16,0–36,8%**)* | `≤ 5%` (`≤ 3/64`) | **KHÔNG ĐẠT (`> 5%`)** |
| Lỗi nhẹ trong mẫu (`minorBoxes`) | **0** | — | Đạt |
| Cuboid chờ phân xử (`pendingBoxes`) | **0** | `0` | Đạt |

### 2.2. Phân rã lỗi trong mẫu 64 cuboid theo từng phần việc

| Phần việc | Số hộp v1 (`≤ 50 m`) | Mẫu bốc | Lỗi nặng | Lỗi chính | Tỷ lệ lỗi chính trong mẫu | Ghi chú kiểm chứng |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`L1`** | 91 | 16 | 0 | **0** | **0,0%** | 16/16 hộp đạt hướng, đáy, kích thước và lớp theo `guideline_v1`. |
| **`L2`** | 93 | 16 | 0 | **0** | **0,0%** | 16/16 hộp đạt (gồm ca `#5563` đã xác minh xe thật ở `cam05`). |
| **`L3`** | 75 | 16 | 0 | **0** | **0,0%** | 16/16 hộp đạt (cờ `#5032/#5038/#5041` là cờ nhầm đã xác minh). |
| **`L4`** | 103 | 16 | 0 | **16** | **100,0%** | **16/16** hộp xe/xe đạp được bốc đều có `l < w` (lệch trục đầu xe 90°, vi phạm `R-ChillCungAi-1 / ĐX-06`, `E1` mức `chinh`). |
| **Toàn lô** | **362** | **64** | **0** | **16** | **25,00%** | Tập trung 100% lỗi (`16/16`) tại `L4`. |

### 2.3. Tổng hợp Quét frame tìm `E5` ([qc5-frames.csv](qc5-frames.csv))

| Chỉ số nhập vào Phiếu QC 5 | Giá trị | Ngưỡng yêu cầu | Trạng thái |
| :--- | :---: | :---: | :---: |
| Số frame trong danh sách quét (`planned`) | **8** (`L1`: `s01f11, s01f31`; `L2`: `s01f14, s01f34`; `L3`: `s01f16, s01f36`; `L4`: `s01f19, s01f49`) | `≥ 1` frame/lát (ưu tiên frame thưa/bẫy) | Đạt |
| Số frame đã quét (`scanned`) | **8 / 8** | Đủ danh sách | Đạt |
| Danh sách quét có `≥ 1` frame mỗi phần việc (`frameCoverage`) | **Có (`yes`)** (`2` frame/lát) | Có | Đạt |
| Số frame có `E5` đã xác minh (`e5Frames`) | **0 / 8** | — | Đạt |
| Phát hiện `E5` nặng (`≤ 30 m`, `severeE5`) | **0** | `0` | Đạt |
| Phát hiện `E5` chính (`> 30–50 m`, `majorE5`) | **0** | — | Đạt |
| Phát hiện chờ phân xử (`pendingE5`) | **0** | `0` | Đạt |
| Hai CSV khớp phạm vi, không trùng, có bằng chứng (`logs`) | **Có (`yes`)** | Có | Đạt |

---

## 3. Quyết định chính thức của Phiếu QC 5

> ### **QUYẾT ĐỊNH: `REWORK`**
> **Kết quả đối chiếu trực tiếp công thức `decide(d)` trong `docs/qc5.html`:**
> `Rework · Tỷ lệ lỗi chính trong mẫu cuboid vượt 5%. Lỗi chính trong mẫu: 16/64 (25%) (khoảng tin cậy 95%: 16,0–36,8%). Frame có E5 xác minh: 0/8 frame đã quét.`

### Căn cứ quyết định
1. **Phạm vi và hạn ngạch đạt đủ:** đã kiểm `64 ≥ 60` cuboid duy nhất (16 hộp/phần việc, 41 hộp trong frame bẫy, 12 `Truck`/`Bus`, 39 hộp ở dải `30–50 m`) và quét đủ `8/8` frame (`2` frame/phần việc) với `0/8` frame có `E5` xác minh.
2. **Kích hoạt điều kiện bước 4 của luật QC 5 (`20 × majorBoxes > boxes`):** phát hiện **`16/64 = 25,00%`** lỗi chính (vượt ngưỡng `5%` tới **5 lần**, ngay cả cận dưới khoảng tin cậy Wilson 95% là `16,0%` cũng vượt xa `5%`).
3. **Nguyên nhân gốc rễ cô lập rõ ràng:** `100%` lỗi trong mẫu (`16/16`) nằm ở phần việc **`L4`** (`r2_L4_K2.csv`), nơi `r2_L4_T` được làm lại từ bản `r1_L4_K1` trước khi sửa thay vì từ `r1_L4_K2`, khiến **94/103 hộp** (`92` hộp `≤ 50 m`) tiếp tục bị đảo chỗ `l < w` (lệch trục đầu xe 90°, vi phạm quy tắc `R-ChillCungAi-1 / ĐX-06` đã duyệt) và bị `ket-qua/checks.py` (`R_LW_SWAP` + `R_SIZE`) gắn cờ nhưng chưa được sửa trong vòng 2 (`audit_log_r2.csv` ghi 94 dòng `da_sua = khong`).
4. **Phần còn lại của lô (`L1 + L2 + L3`, 259/362 hộp = 71,5% lô):** đạt **0/48 (0,0%)** lỗi trong mẫu cuboid và **0/6** frame có `E5` xác minh.

---

## 4. Hành động khắc phục bắt buộc (Rework Plan) trước khi giao lô

1. **Nạp lại bản đã sửa hướng cho `L4`:** đổi chỗ `l ↔ w` và xoay `yaw −90°` (giữ nguyên footprint và đặt `+y` cho xe làn ngược chiều như `#1197`) cho toàn bộ 94 hộp `l < w` trên CVAT `L4` (hoặc đồng bộ từ `r1_L4_K2.csv` + 3 hộp `E5` `#1286, #1287, #1288` và sửa `h` `#1254` của vòng 2).
2. **Qua Cổng QC bắt buộc:** chạy `python ket-qua/checks.py ket-qua/snapshots/r2_L4_K2.csv --data-vf <DATA_VF>` đạt **`0` cờ `R_LW_SWAP`** và **`0` cờ `R_HEADING_PCA`** theo `ĐX-06`.
3. **Nghiệm thu lại QC 5 (vòng kiểm lại):** rút mẫu kiểm lại phần `L4` (`≥ 16` hộp) và xác nhận tổng lỗi chính toàn lô `≤ 5%` trước khi chuyển trạng thái từ `Rework` sang `Release`.

---

*Chữ ký xác nhận:* **TV4 (Nguyễn Quang Thức — QA Lead)** · Đối chiếu kỹ thuật: **TV3 (Nguyễn Quốc Thắng — Script Lead)** · Nhóm **ChillCungAi (`K5-L2`)** · `2026-12-10`.
