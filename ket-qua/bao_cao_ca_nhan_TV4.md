# Báo cáo cá nhân · Day 24 · TV4 (Nguyễn Quang Thức)

- **Mã vai:** `TV4` (Nguyễn Quang Thức · MSSV `2A202603116` · bí danh `Thuc`)
- **Nhóm / Lớp:** `ChillCungAi` · `K5-L2`
- **Vai phụ trách cố định:** **QA Lead (Nghiệm thu QC 5)** — khóa bộ snapshot v1 (`r2_L1..L4_K2.csv`), tổ chức rút mẫu phân tầng `qc5.csv`, quét frame tìm `E5` (`qc5-frames.csv`) và ký quyết định nghiệm thu `decision.md`.
- **Phân công dây chuyền:**
  - **Vòng 1 (`schedule.csv`):** Tác giả `L4` (`K1=TV1`, `K2=TV2`); K1 phần `L3` (`T=TV3`, `K2=TV1`); K2 phần `L2` (`T=TV2`, `K1=TV3`).
  - **Vòng 2 (`schedule_r2.csv`):** Tác giả `L4` (`K1=TV2`, `K2=TV1`); **K1 phần `L2`** (`T=TV2`, `K2=TV3`); **K2 phần `L3`** (`T=TV3`, `K1=TV1`).

---

## 1. Kết quả phần việc `L4` (`s01f09, s01f19, s01f29, s01f39, s01f49, s01f59`)

| Mốc snapshot | Tổng hộp (`≤ 50 m`) | Ghi chú thực hiện & cổng QC `checks.py` |
| :--- | :---: | :--- |
| `r0_L4.csv` (Pre-label tái tạo) | 82 | Chạy PointPillars `d14_116/best_config.json` đúng 6 frame `L4`. |
| `r1_L4_T.csv` (Vòng 1 · T) | 98 | Tạo lại Job 13 đúng chỉ số frame theo quy ước `ĐX-05`; bị đổi chỗ `l < w` trên 94 hộp (`checks.py`: 126 cờ). |
| `r1_L4_K2.csv` (Vòng 1 · K2, v0) | 100 | Bổ sung 2 Pedestrian (`#1284, #1285`); K2 (`TV2`) đổi lại `l/w` & `yaw` trên CSV (`126 → 21` cờ). |
| `r2_L4_T.csv` & `r2_L4_K1.csv` | 100 | Làm từ Job 13 trước khi đồng bộ sửa `l/w` của `r1_L4_K2`, nên 94 hộp `l < w` tái xuất (`checks.py`: 218 cờ với luật mới `R_LW_SWAP`). |
| `r2_L4_K2.csv` (Vòng 2 · K2, v1) | 103 | K2 (`TV1`) thêm 3 hộp `E5` (`#1286, #1287, #1288`) và chỉnh `h` `#1254`; chi phí sửa `r0 → r2_K2` = `77,2 / 103` (tiết kiệm **25,0%**). |

---

## 2. Kết quả kiểm chéo do TV4 thực hiện

### 2.1. Vòng 1 · K1 `L3` & K2 `L2`
- **K1 `L3` (`r1_L3_T → r1_L3_K1`):** ghi **8 dòng `luot=2`** (`E3` ×5 cắt nóc `#5008, #5102, #5030, #5036, #5049`, `E2` ×1 `#5031`, `E8` ×2 `#5063, #5084`); bỏ lọt 6 lỗi (`E2` ×5, `E3` ×1) mà K2 (`TV1`) phát hiện ở lượt 3.
- **K2 `L2` (`r1_L2_K1 → r1_L2_K2`):** ghi **2 dòng `luot=3`** (`E5` ×2), trong đó có ca thêm lại `#5563` ở `s01f34` sau khi đối chiếu xe thật trên `cam05`.

### 2.2. Vòng 2 · K1 `L2` & K2 `L3`
- **K1 `L2` (`r2_L2_T → r2_L2_K1`, 93 → 92 hộp):** kiểm view `Side` và 7 camera theo mục tiêu vòng 2, ghi **3 dòng `luot=2`** (`s01f34 #5506` đổi `Car→Pedestrian` `E4`; `s01f34 #5513` xóa hộp ma hàng rào cây `E6`; `s01f14 #5562` tăng `h 1,55→1,85` `E3`). Cổng QC giảm `20 → 18` cờ. Lỗi `E2` bỏ lọt giảm từ **5 (Vòng 1) → 1 (`#5545`)**, **đạt 100% mục tiêu `≤ 1` ở vai K1**.
- **K2 `L3` (`r2_L3_K1 → r2_L3_K2`, khóa v1 = 75 hộp):** kiểm lại toàn bộ 75 hộp, phát hiện và sửa **2 lỗi `E2`** bị K1 bỏ lọt (`s01f46 #5062` và `s01f56 #5081`, đáy lơ lửng `+0,19–0,20 m` trên mặt đường `-1,85 m`), giữ 3 cờ nhầm đã xác minh (`#5032, #5038, #5041`), 0 lỗi nặng.

---

## 3. Sản phẩm vai QA Lead (T7 · Nghiệm thu QC 5)

- Khóa bộ 4 snapshot v1 (`r2_L1..L4_K2.csv`, commit `eb55ccf`, `362` cuboid `≤ 50 m`, SHA256 gộp `98ca5feb04581990`).
- **Mẫu cuboid ([ket-qua/qc5.csv](qc5.csv)):** bốc ngẫu nhiên phân tầng (`seed = 20261210`) **64 cuboid duy nhất** (`16` hộp/phần việc ≥ 10, `41` hộp frame bẫy ≥ 6, `12` `Truck`/`Bus`, `39` hộp dải `30–50 m`). Kết quả: `0` lỗi nặng, **`16/64 (25,00%)` lỗi chính** (Wilson 95% CI: `16,0–36,8%`), toàn bộ `16/16` nằm ở `L4` (`E1` `l < w` vi phạm `ĐX-06`); `L1 + L2 + L3` đạt `0/48 (0,0%)`.
- **Quét frame ([ket-qua/qc5-frames.csv](qc5-frames.csv)):** quét `8/8` frame (`2` frame/phần việc, ưu tiên frame thưa và frame bẫy) → **`0/8` frame có `E5` xác minh** (`0` nặng, `0` chính).
- **Quyết định ([ket-qua/decision.md](decision.md)):** **`REWORK`** (tỷ lệ lỗi chính vượt 5%) kèm kế hoạch khắc phục rõ ràng cho `L4` (`R_LW_SWAP → 0` cờ) trước khi nghiệm thu lại.
