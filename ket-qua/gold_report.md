# Báo cáo Đối chiếu Gold · Day 24 · Nhóm ChillCungAi (`K5-L2`)

> **Tuân thủ quy định (`SUBMISSION.md`, `RULES.md`, `RUBRIC.md`):**
> - Bộ dữ liệu Gold ẩn của Coach **không nằm trong máy học viên và không bao giờ lưu trong fork Public**.
> - Các cột số liệu thuộc bảng đối chiếu Gold (`Số hộp Gold`, `TP/FP/FN`, `F1`, `Ngược đầu`, `Đáy & Kích thước`, `chuyen_tiep_theo_gold`) chỉ được điền nguyên văn từ bảng Coach chiếu tại mục **T8 · Mở gold ẩn** trên đúng 4 snapshot v1 (`r2_L1..L4_K2.csv`) đã khóa cho Phiếu QC 5.
> - Mọi phân tích định lượng ở mục 1, mục 4 và mục 5 dưới đây đều được trích xuất thực tế từ chính 4 snapshot v1 đã khóa, `audit_log_r1.csv`, `audit_log_r2.csv`, `script_eval_r2.json` và `qc5.csv` (không bịa số Gold).

---

## 1. Bộ snapshot v1 đã khóa để đối chiếu Gold (khớp 100% với QC 5)

| Phần việc | Tệp snapshot v1 | SHA256 (16 ký tự đầu) | Tổng hộp (`≤ 50 m`) | Dải `≤ 30 m` | Dải `> 30–50 m` | Cờ `checks.py` |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`L1`** | `ket-qua/snapshots/r2_L1_K2.csv` | `a977599c6ad1ec9b` | 91 | 60 (65,9%) | 31 (34,1%) | 4 cờ nhầm đã xác minh |
| **`L2`** | `ket-qua/snapshots/r2_L2_K2.csv` | `68080d41a4c86b3a` | 93 | 64 (68,8%) | 29 (31,2%) | 17 cờ đã xác minh |
| **`L3`** | `ket-qua/snapshots/r2_L3_K2.csv` | `db65e75eacc3001a` | 75 | 54 (72,0%) | 21 (28,0%) | 3 cờ nhầm đã xác minh |
| **`L4`** | `ket-qua/snapshots/r2_L4_K2.csv` | `73157627bd5d604d` | 103 | 66 (64,1%) | 37 (35,9%) | 218 cờ (`92` hộp `l < w` → QC 5: `Rework`) |
| **Tổng lô v1** | **4 tệp v1 (`commit eb55ccf`)** | **`98ca5feb04581990`** | **362** | **244 (67,4%)** | **118 (32,6%)** | **242 cờ (`L1–L3`: 24; `L4`: 218)** |

---

## 2. Bảng đối chiếu tổng hợp với Gold ẩn (23 điểm Rubric)

| Hạng mục | Chỉ số đo theo Rubric | Ngưỡng đạt điểm tối đa | Kết quả bảng chiếu Coach | Điểm quy đổi |
| :--- | :--- | :--- | :---: | :---: |
| **F1 theo lớp** (`15` điểm) | Trung bình F1 có trọng số theo số hộp Gold (`BEV-IoU ≥ 0,50`) | `≥ 0,85` (15đ); `≤ 0,50` (0đ), tăng tuyến tính | `[Chờ Coach chiếu bảng Gold]` | `[Chờ]` |
| **Hướng đầu** (`4` điểm) | Số ca ngược đầu (góc lệch `> 90°`) | `0` ca (4đ), `1` ca (3đ), `2` ca (1đ), `≥ 3` ca (0đ) | `[Chờ Coach chiếu bảng Gold]` | `[Chờ]` |
| **Đáy & Kích thước** (`4` điểm) | Sai số đáy trung bình & sai số kích thước tương đối `max(l,w,h)` | Đáy `≤ 0,20 m` và kích thước `≤ 15%` | `[Chờ Coach chiếu bảng Gold]` | `[Chờ]` |
| **Tổng điểm đối chiếu Gold** | | **23 điểm** | | **`[Chờ]`** |

---

## 3. Chi tiết phân bố 5 lớp bản v1 (`362` hộp) & Khung điền F1 từ bảng Coach

| Lớp | Dự đoán v1 (`L1 / L2 / L3 / L4`) | Tổng dự đoán v1 (`≤ 50 m`) | Số hộp Gold | TP (`IoU ≥ 0,50`) | FP | FN | F1 | Số ca `E7` (`IoU 0,50–0,70`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Car`** | `63 / 67 / 60 / 60` | **250** *(69,1%)* | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` |
| **`Truck`** | `3 / 1 / 4 / 6` | **14** *(3,9%)* | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` |
| **`Bus`** | `3 / 3 / 1 / 1` | **8** *(2,2%)* | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` |
| **`Pedestrian`** | `6 / 8 / 2 / 8` | **24** *(6,6%)* | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` |
| **`Cyclist`** | `16 / 14 / 8 / 28` | **66** *(18,2%)* | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` |
| **Tổng / TB trọng số** | **`91 / 93 / 75 / 103`** | **362** *(100%)* | `[Chờ]` | `[Chờ]` | `[Chờ]` | `[Chờ]` | **`[Chờ]`** | `[Chờ]` |

---

## 4. Phân tích chuyển tiếp kiểm chéo (`T → K1 → K2`) chuẩn bị đối chiếu `chuyen_tiep_theo_gold`

Bảng dưới tổng hợp các chuyển tiếp thực tế đã đo từ `audit_log_r1.csv` (150 dòng) và `audit_log_r2.csv` (122 dòng) để đối chiếu trực tiếp với bảng `chuyen_tiep_theo_gold` (bắt thật `sai → đúng`, gây thêm `đúng → sai`, bỏ lọt `sai → sai`) khi Coach mở Gold:

| Vòng | Tổng dòng audit | K1 bắt & sửa (`luot=2, co`) | K1 phát hiện nhưng chưa sửa (`khong`) | K2 bắt lỗi K1 bỏ lọt (`luot=3, T/PL`) | Lỗi do K1 gây thêm (`nguon_loi = K1`) | Đối chiếu Gold (`chuyen_tiep_theo_gold`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Vòng 1** | 150 | 38 | 0 | 109 *(L4: 96, L1: 7, L3: 6)* | **3** *(L1 `#3630`, L2 ×2)* | `[Ghi số từ Coach nếu chiếu V1]` |
| **Vòng 2** | 122 | 20 | 94 *(L4 `E1` `l < w`)* | **8** *(−92,7%: L4 4, L2 2, L3 2, L1 0)* | **0** *(−100%)* | `[Điền bắt thật / gây thêm / bỏ lọt từ Coach]` |

- **Điểm cần soi riêng trên bảng Gold của Coach:** có **`161 / 362` (44,5%)** cuboid bản v1 (`L1`: 54, `L2`: 63, `L3`: 44, `L4`: 0) được **giữ nguyên từ pre-label `r0`** suốt cả hai vòng — đây là vùng trọng tâm để kiểm chứng bài học **"đồng thuận giữa 3 người không đồng nghĩa với đúng"** khi đối chiếu Gold.

---

## 5. Ba nhận xét trọng tâm có số liệu theo yêu cầu T8 (`docs/lab-day24.html`)

*(Đã hoàn thiện bằng số liệu thực tế từ bản v1, audit và QC 5; khi Coach chiếu bảng Gold chỉ cần bổ sung thêm số `F1 / TP / FP / FN` tương ứng vào ngay đầu mỗi mục.)*

### Nhận xét 1 · Lỗi còn sót chắc chắn sau bản v1 và tác động dự kiến lên điểm Gold
- Trên toàn bộ `362` cuboid bản v1, phần việc **`L1 + L2 + L3` (`259` hộp = 71,5% lô)** đạt **`0/48` (0,0%)** lỗi trong mẫu kiểm định QC 5 (`qc5.csv`), **`0/6`** frame có `E5` xác minh (`qc5-frames.csv`) và giảm **55,6%** tổng lỗi audit (`54 → 24`).
- Ngược lại, **`L4` (`103` hộp = 28,5% lô)** còn sót **`94` hộp bị đảo chỗ `l < w`** (`92` hộp trong phạm vi `≤ 50 m`, chiếm `25,4%` toàn lô và `16/16 = 100%` mẫu bốc của `L4` trong QC 5) do `r2_L4_T` được làm từ bản CVAT cũ trước khi sửa thay vì `r1_L4_K2.csv`. Dù cổng QC `checks.py` (`R_LW_SWAP` + `R_SIZE`) đã cảnh báo đủ `92/92` hộp `≤ 50 m` và `K1 (TV2)` đã ghi `94` dòng `E1` trong `audit_log_r2.csv`, bản snapshot `r2_L4_K2.csv` chưa sửa nên nhóm đã trung thực ký quyết định **`REWORK`** ở QC 5 (`16/64 = 25,0% > 5%`). Khi đối chiếu Gold, `92` hộp này là nguồn rủi ro số 1 gây sai lệch kích thước tương đối `max(l,w,h) > 15%` và có thể kích hoạt ca ngược đầu (`> 90°`) nếu góc thực tế vượt quá `90°` dù chỉ `1–2°`.

### Nhận xét 2 · Một thao tác kiểm gây thêm lỗi (`đúng → sai`) và biện pháp phòng tránh đã kiểm chứng
- Trong Vòng 1, nhóm ghi nhận **`3` ca lỗi do chính người kiểm K1 gây thêm (`nguon_loi = K1`)**:
  1. **`L1 · s01f11 #3630` (`Car`, K1 = `TV2`):** khi sửa lỗi đáy lơ lửng (`E2`), K1 hạ `z` quá sâu xuống `-1,39 m` nhưng giữ nguyên `h = 1,52 m`, làm nắp hộp tụt dưới cụm điểm nóc `-0,62 m`, mất **`9/13` điểm LiDAR** (chỉ còn `4` điểm trong hộp); K2 (`TV3`) phải nâng lại `z = -1,15 m, h = 1,60 m` để khôi phục đủ `13/13` điểm.
  2. **`L2 · s01f34 #5509` (K1 = `TV3`):** xóa nhầm hộp xe thật vì nghi bụi cây (`E6`), buộc K2 (`TV4`) phải khôi phục lại thành `#5563` sau khi đối chiếu `cam05`.
- **Cách phòng tránh đã áp dụng ở Vòng 2:** chuẩn hóa **`ĐX-03`** (bắt buộc kiểm lại nắp hộp view Side không cắt quá `0,10 m` sau mỗi lần hạ `z`), **`ĐX-02`** (phải đối chiếu ảnh camera và độ đứng yên giữa 2 frame trước khi xóa `E6`) và bắt buộc chạy cổng QC `checks.py` trước khi chuyền → kết quả lỗi do K1 gây thêm giảm từ **`3` (Vòng 1) xuống `0` (Vòng 2, giảm 100%)**.

### Nhận xét 3 · Nơi Pre-label sai dễ bị cả nhóm giữ nguyên (`đồng thuận ≠ đúng`)
- Ở Vòng 1 (`L1–L3`), **`34/54` (63,0%)** lỗi phát hiện được có nguồn gốc trực tiếp từ pre-label PointPillars (`nguon_loi = PL`), tập trung ở 3 nhóm dễ lọt qua nhiều lượt:
  1. **Hộp ma trên cấu trúc tĩnh & bụi cây (`E6`, `15/16` ca từ `PL`):** ví dụ `L1 s01f01 #3614` (đảo giao thông bê tông) và `s01f41 #3707` / `s01f51 #3739` (gốc cây & bãi xe đạp công cộng) đều lọt qua cả T và K1 vòng 1, rồi tiếp tục tái xuất trong `r2_L1_T` trước khi K1 (`TV3`) xóa sạch.
  2. **Ngược đầu 180° trên làn cắt ngang (`E1`):** quy ước chuẩn hóa `-y` làm ngược đầu `s01f01 #3604` và `#3615` mà cả T và K1 vòng 1 đều giữ nguyên do không soi kỹ đèn pha/hướng di chuyển trên `cam06`.
  3. **Sót vật nhỏ `Cyclist`/`Pedestrian` ở góc phải/sau (`E5`, `10` ca R1 + `4` ca R2):** PointPillars lọc mất vật gần bên `cam07`/`cam08`, khiến `L2 s01f24 #5565` (`Cyclist` cách `7,6 m`, `541` điểm LiDAR) lọt qua cả T và K1 vòng 2 và chỉ bị phát hiện khi K2 (`TV3`) quét thêm các cụm điểm LiDAR `≤ 30 m` chưa có hộp.
- **Ca đồng thuận cần đối chiếu ngay khi Coach mở Gold:** các hộp giữ nguyên từ `r0` ở dải xa `30–50 m` (`118` hộp toàn lô), `4` ca cờ nhầm ở `L1` (`#3622, #3625, #3628, #3714`), `3` ca ở `L3` (`#5032, #5038, #5041`) và ca `#5563` ở `L2` (`s01f34`).
