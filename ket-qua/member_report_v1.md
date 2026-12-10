# Báo cáo điểm yếu và cải thiện v1 · Nhóm ChillCungAi

Nguồn: `audit_log_r1.csv` (150 dòng), `audit_log_r2.csv` (122 dòng), `schedule.csv`, `schedule_r2.csv`, `script_eval_r1.json`, `script_eval_r2.json`, `member_report_v0.md`.

---

## 1. Bảng so sánh lỗi Vòng 1 → Vòng 2 theo phần việc

Đếm mọi lỗi ghi nhận qua lượt K1 và K2 trên từng phần việc (`audit_log_r1.csv` và `audit_log_r2.csv`):

| Phần việc (Tác giả) | Tổng lỗi V1 (`T / PL / K1`) | Tổng lỗi V2 (`T / PL / K1`) | Biến động lỗi | Số hộp V1 (`r1_K2`) | Số hộp V2 (`r2_K2`, v1) | Cờ `checks.py` (`r1_K2 → r2_K2`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`L1`** (TV1 · Nam) | 32 (`10 / 21 / 1`) | **14** (`14 / 0 / 0`) | **−56,3%** | 87 | **91** | `4 → 4` *(cờ nhầm)* |
| **`L2`** (TV2 · Hoàng Anh) | 8 (`0 / 6 / 2`) | **5** (`5 / 0 / 0`) | **−37,5%** | 95 | **93** | `32 → 17` *(−46,9%)* |
| **`L3`** (TV3 · Thắng) | 14 (`7 / 7 / 0`) | **5** (`5 / 0 / 0`) | **−64,3%** | 75 | **75** | `3 → 3` *(cờ nhầm)* |
| **`L4`** (TV4 · Thức) | 96 (`96 / 0 / 0`) | **98** (`98 / 0 / 0`)* | +2,1% | 100 | **103** | `21 → 218`* |
| **Tổng (cả 4 lát)** | **150** (`113 / 34 / 3`) | **122** (`122 / 0 / 0`) | **−18,7%** | **357** | **362** | `60 → 242` |
| **Tổng `L1 + L2 + L3`** *(không tính lỗi quy trình lặp lại ở L4)* | **54** (`17 / 34 / 3`) | **24** (`24 / 0 / 0`) | **−55,6%** | **257** | **259** | `39 → 24` *(−38,5%)* |

*\*Ghi chú L4 vòng 2:* `r2_L4_T` được làm từ bản `r1_L4_K1` trước khi sửa thay vì `r1_L4_K2`, nên **94 hộp `l < w`** (`E1` lệch 90°) lặp lại và K1 (`TV2`) ghi 94 dòng `da_sua = khong` chờ phân xử (cùng 4 dòng lượt K2 của `TV1`: 3 `E5`, 1 `E3`). Lỗi này dẫn tới quyết định **Rework** ở Phiếu QC 5 (`decision.md`).

---

## 2. So sánh lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt) · Vòng 1 → Vòng 2

| Người kiểm K1 | Vòng 1 (Phần việc · Tổng bỏ lọt / Gây thêm) | Vòng 2 (Phần việc · Tổng bỏ lọt / Gây thêm) | Nhận xét biến động (có số) |
| :--- | :---: | :---: | :--- |
| **TV1 (`Nam`)** | `L4`: **96** bỏ lọt / 0 gây thêm | `L3`: **2** bỏ lọt (`E2` ×2) / 0 gây thêm | Giảm **97,9%** số lỗi bỏ lọt; chủ động bắt 3 lỗi (`E3` ×2, `E8` ×1) ở `L3`. |
| **TV2 (`HoangAnh`)** | `L1`: **7** bỏ lọt / 1 gây thêm | `L4`: **4** bỏ lọt (`E5` ×3, `E3` ×1) / 0 gây thêm | Giảm **42,9%** lỗi bỏ lọt và giảm lỗi gây thêm từ `1 → 0`; bắt 94 lỗi `E1` `l < w` ở `L4`. |
| **TV3 (`Thang`)** | `L2`: **0** bỏ lọt / 2 gây thêm | `L1`: **0** bỏ lọt / 0 gây thêm | Duy trì **0** lỗi bỏ lọt (K2 `TV2` xác nhận `r2_L1_K2 = r2_L1_K1`), giảm lỗi gây thêm `2 → 0`, bắt 14 lỗi trên `L1`. |
| **TV4 (`Thuc`)** | `L3`: **6** bỏ lọt (`E2` ×5) / 0 gây thêm | `L2`: **2** bỏ lọt (`E2` ×1, `E5` ×1) / 0 gây thêm | Giảm **66,7%** lỗi bỏ lọt (riêng `E2` bỏ lọt giảm từ `5 → 1`, giảm **80%**); bắt 3 lỗi (`E4, E6, E3`) ở `L2`. |

---

## 3. Đánh giá mục tiêu cải thiện từng thành viên (7 điểm Rubric)

Công thức chuẩn theo `RUBRIC.md`:
`Tỷ lệ đạt = clamp((Số vòng 2 − Số vòng 1) / (Mục tiêu − Số vòng 1), 0, 1)`. Điểm nhóm = `7 × trung bình tỷ lệ đạt của 4 thành viên`.

| Thành viên | Chỉ số đã chốt trước Vòng 2 (cùng định nghĩa & đơn vị) | Vòng 1 | Mục tiêu Vòng 2 | Kết quả Vòng 2 | Tỷ lệ đạt (0–1) | Hành động đã thực hiện & bằng chứng |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **TV1 (`Nam`)** | Số lỗi `E2` ở phần `L1` (trên cùng 6 frame `L1`) | **12** | **≤ 6** | **2** (`#3630, #3689`) | **1,00** *(100%)* | Kiểm đáy view `Side` trong bán kính 2 m (`ĐX-01`), thêm 4 vật thật `≤ 30 m` (`ĐX-04`); ở vai K1 `L3` giải trình 100% (3/3) cờ và bắt 3 lỗi thật (`#5104, #5029, #5105`). |
| **TV2 (`HoangAnh`)** | Số lỗi `E5` mức nặng (`≤ 30 m`) ở phần `L2` | **5** | **0** | **1** (`s01f24 #5565`, 7,6 m) | **0,80** *(80%)* | Quét `cam07`/`cam08` (`ĐX-04`) và sửa 12 hộp qua cổng QC (`32 → 20 → 17` cờ); giảm 80% `E5` nặng (`5 → 1`), còn sót 1 người đi xe máy đứng sát `#5493`. |
| **TV3 (`Thang`)** | Số lỗi `E3` ở phần `L3` (trên cùng 6 frame `L3`) | **6** | **≤ 2** | **2** (`#5104, #5029`) | **1,00** *(100%)* | Kiểm lại nóc hộp `≤ 0,10 m` (`ĐX-03`) và chỉnh 6 hộp trước khi xuất `r2_L3_T`; tổng lỗi `L3` giảm `14 → 5` (`−64,3%`), `E3` giảm `6 → 2` (đạt 100% mục tiêu). |
| **TV4 (`Thuc`)** | (a) Lỗi `E2` bỏ lọt khi làm K1 (`L3→L2`); (b) Cờ `R_SIZE + R_HEADING_PCA` ở `L4` | **(a) 5**; **(b) 107** | **(a) ≤ 1**; **(b) ≤ 5** | **(a) 1** (`#5545`); **(b) 107** (`93+14`) | **0,50** *(TB của 1,00 & 0,00)* | Vai K1 `L2` kiểm view `Side`, giảm `E2` bỏ lọt từ `5 → 1` (`1,00`); tuy nhiên `r2_L4_T` xuất phát từ bản cũ chưa sửa `l < w` nên cờ `L4` giữ nguyên `107` (`0,00`). |
| **Trung bình nhóm** | **4 thành viên** | | | | **0,825** | **Điểm cải thiện quy đổi: `7 × 0,825 = 5,78 / 7,00` điểm** |

*(Lưu ý minh bạch theo quy tắc đo lại: vòng 2 đổi chỗ `K1 ↔ K2` cho cả 4 phần việc; các số đo cá nhân giữ nguyên định nghĩa và đơn vị trên cùng quy mô 6 frame/phần việc, chênh lệch tổng số hộp nhỏ: `L1` `87→91`, `L2` `95→93`, `L3` `75→75`, `L4` `100→103`.)*

---

## 4. Ba kết luận có số sau Vòng 2

1. **Chất lượng nhóm phần việc tuân thủ `guideline_v1` cải thiện rõ rệt (`−55,6%` lỗi):** Trên ba phần việc `L1 + L2 + L3` (`259` hộp v1), tổng lỗi giảm từ **54 lỗi** (Vòng 1) xuống còn **24 lỗi** (Vòng 2), lỗi do `K1` gây thêm giảm từ **3 → 0**, số cờ `checks.py` trên bản cuối giảm **38,5%** (`39 → 24`), và **0/48 (0,0%)** lỗi trong mẫu QC 5.
2. **Cổng QC `checks.py` (10 luật) chứng minh hiệu quả phát hiện tự động cao và ổn định qua cả hai vòng:** So với starter (`Recall = 2/140 = 1,4%`, `Precision = 2/265 = 0,8%`), bản 10 luật (bổ sung `R_LW_SWAP` theo `ĐX-06`) đạt **`Recall = 119/140 (85,0%)`** ở Vòng 1 và **`Recall = 98/118 (83,1%)`** ở Vòng 2 (`R_OCCLUDED_RAY` `100%`, `R_ROOF_CLIP` `50–71,4%`, `R_LW_SWAP` bắt 100% hộp `l < w` trong `≤ 50 m`).
3. **Điểm cải thiện trung bình đạt `82,5%` (`5,78/7` điểm), nhưng một lỗi quy trình không đồng bộ bản đầu vào đủ kéo cả lô về `Rework`:** Ba thành viên `TV1` (`1,00`), `TV3` (`1,00`), `TV2` (`0,80`) đều giảm mạnh lỗi theo mục tiêu, và `TV4` đạt `1,00` ở mục tiêu kiểm `E2` trên `L2`; tuy nhiên việc `L4` không nạp lại từ `r1_L4_K2.csv` khiến `94` hộp `l < w` tái xuất, gây `16/64 (25,0%)` lỗi chính trong mẫu QC 5 và buộc nhóm ra quyết định **Rework** trước khi giao lô.
