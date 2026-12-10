# Báo cáo cá nhân · Day 24 · TV1 (Nguyễn Hoài Nam)

- **Mã vai:** `TV1` (Nguyễn Hoài Nam · MSSV `2A202603186` · bí danh `Nam`)
- **Nhóm / Lớp:** `ChillCungAi` · `K5-L2`
- **Vai phụ trách cố định:** **Trưởng Guideline và mã lỗi** — thiết lập repo fork Public & phân công `TEAM.md`, soạn `guideline_v0.md`, duyệt đề xuất `cr_form.csv` và ban hành `guideline_v1.md`.
- **Phân công dây chuyền:**
  - **Vòng 1 (`schedule.csv`):** Tác giả `L1` (`K1=TV2`, `K2=TV3`); K1 phần `L4` (`T=TV4`, `K2=TV2`); K2 phần `L3` (`T=TV3`, `K1=TV4`).
  - **Vòng 2 (`schedule_r2.csv`):** Tác giả `L1` (`K1=TV3`, `K2=TV2`); K1 phần `L3` (`T=TV3`, `K2=TV4`); K2 phần `L4` (`T=TV4`, `K1=TV2`).

---

## 1. Kết quả phần việc `L1` (Tác giả: TV1)

### 1.1. Biến động số lượng cuboid và chi phí sửa pre-label (`scripts/prelabel.py cost`)
| Mốc snapshot | Tổng hộp | Giữ | Sửa | Xóa | Thêm | Chi phí sửa | Tiết kiệm so với vẽ từ đầu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `r0_L1.csv` (Pre-label) | 151 | — | — | — | — | — | — |
| `r1_L1_T.csv` (Vòng 1 · T) | 101 | 71 | 22 | 58 | 8 | 36,4 | 64,0% |
| `r1_L1_K2.csv` (Vòng 1 · K2) | 87 | 56 | 22 | 73 | 9 | 41,9 | 51,8% |
| `r2_L1_T.csv` (Vòng 2 · T) | 95 | 59 | 22 | 70 | 14 | 46,0 | 51,6% |
| `r2_L1_K2.csv` (Vòng 2 · K2, nhãn v1) | 91 | 54 | 24 | 73 | 13 | 46,9 | 48,5% |

### 1.2. Thực hiện mục tiêu Vòng 2 của TV1
- **Mục tiêu 1 (giảm lỗi `E2` ở `L1` ≥ 50%, tức `≤ 6`):**
  - Vòng 1: `E2` chiếm 12/32 lỗi của `L1` (9/12 ca do lấy ngọn bồn cây hoặc mặt làn ngược chiều làm nền).
  - Vòng 2 (`r2_L1_T.csv`): `checks.py` chỉ còn **4 cờ `E2`** (`3622`, `3625`, `3707`, `3739`), trong đó 2 ca `3622`, `3625` đã xác nhận là cờ nhầm do script lấy ngọn bồn cây (-0,91 m / -0,95 m) làm nền trong bán kính 4 m, còn đáy hộp (-1,71 m / -1,77 m) khớp mặt đường (đạt `ĐX-01`, `ĐX-03`).
  - Bổ sung theo `ĐX-04`: quét đủ `cam07`/`cam08` và camera cạnh, thêm 5 vật gần `≤ 30 m` (`#3983–#3987`: 3 `Cyclist`, 2 `Pedestrian`) và ghi chú đầy đủ trong `local/ghi_chu_co_r2_L1_T.md` cho K1 (`TV3`).
  - Kết quả cuối sau K1 (`TV3`) & K2 (`TV2`) khóa `r2_L1_K2.csv`: tổng lỗi `E2` của `L1` giảm từ **12 → 2** (`#3630, #3689`), **đạt 100% mục tiêu (`≤ 6`)**; tổng lỗi `L1` giảm `32 → 14` (`−56,3%`).
- **Mục tiêu 2 (chạy `checks.py` trước khi review khi làm K1):**
  - Đã thực hiện cổng QC trước khi xuất `r2_L1_T.csv` (95 cuboid, 11 cờ, giải trình từng cờ).
  - Vai K1 phần `L3` (`r2_L3_T.csv → r2_L3_K1.csv`, 75 hộp): đối chiếu 100% (3/3) cờ nhầm đã xác minh, phát hiện và sửa 3 lỗi thực (`s01f16 #5104` Bus `E3`, `s01f26 #5029` Car `E3`, `s01f26 #5105` Pedestrian `E8`), giảm lỗi bỏ lọt K1 từ `96` (Vòng 1 `L4`) xuống `2` (Vòng 2 `L3`, `−97,9%`).

---

## 2. Công tác Guideline (`v0 → v1`) & Kiểm chéo `L4` Vòng 2
- **Guideline:**
  - Ban hành [ket-qua/guideline_v0.md](guideline_v0.md) (≤ 1 trang, 5 lớp, 5 Rule ID `[R-ChillCungAi-1..5]`, bảng mã lỗi `E1–E8`).
  - Duyệt 6 đề xuất (`ĐX-01` đến `ĐX-06`) trong [ket-qua/cr_form.csv](cr_form.csv) và ban hành [ket-qua/guideline_v1.md](guideline_v1.md) (bổ sung `[R-ChillCungAi-6]` và Changelog đầy đủ).
- **Kiểm chéo K2 phần `L4` Vòng 2 (`r2_L4_K2.csv`):**
  - Đối chiếu `r2_L4_K1.csv` (100 hộp) → `r2_L4_K2.csv` (103 hộp): bổ sung 3 vật bị `T` và `K1` bỏ sót (`s01f09 #1286 Car`, `s01f39 #1287 Cyclist`, `s01f49 #1288 Car` — trong đó `#1288` ở 11,3 m là lỗi `E5` mức nặng) và chỉnh chiều cao hộp `s01f49 #1254` (`h: 2,03 → 1,84 m`, lỗi `E3` có cờ `R_SIZE` từ `checks.py`).
  - Đã ghi đủ 4 dòng tương ứng vào [ket-qua/audit_log_r2.csv](audit_log_r2.csv).
