# Review L1 vòng 2 · K1 là TV3 (Đã hoàn tất)

## Phạm vi

- Phần việc: L1
- Tác giả nhãn: TV1 (`Nam`)
- Người kiểm K1: TV3 (`Thang`)
- Frame: `s01f01`, `s01f11`, `s01f21`, `s01f31`, `s01f41`, `s01f51`
- Bản trước review: `ket-qua/snapshots/r2_L1_T.csv` (95 cuboid, 11 cờ cổng QC)
- Bản sau review đã xuất: `ket-qua/snapshots/r2_L1_K1.csv` (91 cuboid, 4 cờ nhầm đã xác minh)

## Kết quả định lượng (`r2_L1_T.csv` → `r2_L1_K1.csv`)

| Nội dung | Trước K1 (`r2_L1_T`) | Sau K1 (`r2_L1_K1`) | Thay đổi |
| --- | ---: | ---: | :--- |
| Tổng số cuboid | 95 | 91 | Xóa 4 hộp ma (`#3614, #3707, #3986, #3739`), sửa 9 hộp |
| `s01f01` | 28 | 27 | Xóa `#3614`; xoay `#3604, #3615`; tăng `h` `#3607, #3608` |
| `s01f11` | 12 | 12 | Nâng `z/h` `#3630` (`4→13` điểm) |
| `s01f21` | 13 | 13 | Bật `occluded=1` & tăng `h` `#3644` |
| `s01f31` | 6 | 6 | Tăng `h` `#3674` |
| `s01f41` | 18 | 16 | Xóa `#3707, #3986`; hạ đáy `#3689` |
| `s01f51` | 18 | 17 | Xóa `#3739`; tăng `h` `#3732` (`3→26` điểm) |
| Cổng QC `checks.py` | 11 cờ | 4 cờ | Xử lý sạch 5/5 hộp lỗi bị cờ; giữ 4 cờ nhầm đã xác minh |

## Checklist K1 đã xác nhận theo `guideline_v1.md`

- Cổng QC `checks.py` trên `r2_L1_T.csv` báo **11 cờ** (4 cờ `#3622`, `#3625`, `#3628`, `#3714` xác minh đúng là cờ nhầm và giữ nguyên).
- **5 hộp còn cờ đã xác minh trực tiếp trên camera & LiDAR:**
  - [x] `s01f11 #3630` (`Car`, `E6 R_PTS` → ghi mã gốc `E2`, `co_bi_script_co=co`): hộp chìm sâu mất 9/13 điểm → nâng `z -1,39→-1,15`, `h 1,52→1,60`, khôi phục đủ 13/13 điểm và tắt cờ `R_PTS`.
  - [x] `s01f21 #3644` (`Car`, `E8 R_OCCLUDED_RAY`, `co_bi_script_co=co`): bị xe `#3648` che >80% trên `cam05` → bật `occluded 0→1`; đồng thời phát hiện thêm cắt nóc (`E3`, 71 điểm trên nắp hộp) → tăng `h 1,45→1,66`, `z -1,13→-1,025`.
  - [x] `s01f41 #3707` (`Pedestrian`, `E2 R_DAY` → ghi mã gốc `E6`, `co_bi_script_co=co`): đối chiếu `cam07` là gốc cây/biển báo ven đường, không có người → **đã xóa**.
  - [x] `s01f51 #3732` (`Car`, `E6 R_PTS` & `E3 R_ROOF_CLIP`, `co_bi_script_co=co`): cắt nóc nặng (`3/26` điểm trong hộp) → tăng `h 1,49→1,85`, `z -1,13→-0,95`, khôi phục đủ 26/26 điểm và tắt cả 2 cờ.
  - [x] `s01f51 #3739` (`Cyclist`, `E2 R_DAY` & `E6 R_CLUTTER`, `co_bi_script_co=co`): đối chiếu `cam07` là bãi xe đạp công cộng màu vàng đỗ không người + thùng rác → **đã xóa**.
- **5 hộp TV1 mới thêm theo `ĐX-04` (`≤ 30 m`) đã kiểm hướng `yaw`, đáy `z` và đối chiếu camera:**
  - [x] `s01f01 #3983` (`Cyclist`), `s01f01 #3984` (`Cyclist`): người đi xe đạp/xe điện thật qua giao lộ (`cam05`/`cam06`), hướng & đáy chuẩn → **giữ**.
  - [x] `s01f21 #3985` (`Pedestrian`): người đi bộ thật sau hàng cây (`cam07`), đáy chuẩn → **giữ**.
  - [x] `s01f41 #3986` (`Pedestrian`): đối chiếu `cam07` đặt nhầm vào **thân cây sơn trắng** cạnh bãi xe đạp (cụm điểm trụ dọc), không có người → **đã xóa (`E6`)**.
  - [x] `s01f41 #3987` (`Cyclist`, `occluded=1`): người đạp xe thật trên làn xe đạp (`cam01`) → **giữ**.
- **Các lỗi bổ sung phát hiện ngoài cờ script (đều đã sửa và ghi `audit_log_r2.csv`):** `s01f01 #3604, #3615` (`E1` nặng, ngược đầu 180° trên `cam06`), `s01f01 #3614` (`E6`, đảo giao thông bê tông trên `cam01`, đã xóa), `s01f01 #3607, #3608` & `s01f31 #3674` (`E3`, cắt nóc >0,10 m theo `ĐX-03`), `s01f41 #3689` (`E2`, đáy Mercedes lơ lửng `+0,24 m` trên nền `-1,81 m`).

## Kết luận K1

- **Đã hoàn tất kiểm K1 (`TV3`)**, ghi đủ **14 dòng `luot=2`** vào `ket-qua/audit_log_r2.csv` và xuất `ket-qua/snapshots/r2_L1_K1.csv` (**91 cuboid**, **4 cờ nhầm đã xác minh**).
- Đã bàn giao cho K2 (`TV2`), K2 xác nhận 0 lỗi sót và khóa `ket-qua/snapshots/r2_L1_K2.csv` làm bản nhãn v1 của L1.
