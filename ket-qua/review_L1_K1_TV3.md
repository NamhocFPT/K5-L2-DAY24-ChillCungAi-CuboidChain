# Review L1 vòng 2 · K1 là TV3 (Dự thảo chờ K1 xác nhận)

## Phạm vi

- Phần việc: L1
- Tác giả nhãn: TV1 (`Nam`)
- Người kiểm K1: TV3 (`Thang`)
- Máy/CVAT: CVAT local trên máy tác giả TV1 (Task 38, Job 34)
- Frame: `s01f01`, `s01f11`, `s01f21`, `s01f31`, `s01f41`, `s01f51`
- Bản trước review: `r2_L1_T.csv` (95 cuboid)
- Bản sau review cần xuất từ CVAT: `r2_L1_K1.csv`

## Kết quả định lượng trước K1 (`r2_L1_T.csv`)

| Nội dung | Giá trị |
| --- | ---: |
| Số cuboid trước K1 | 95 |
| `s01f01` | 28 |
| `s01f11` | 12 |
| `s01f21` | 13 |
| `s01f31` | 6 |
| `s01f41` | 18 |
| `s01f51` | 18 |

Phân bố lớp: `Car` 64, `Cyclist` 17, `Pedestrian` 8, `Bus` 3, `Truck` 3.

## Checklist K1 cần xác nhận theo `guideline_v1.md`

- Cổng QC `checks.py` trên `r2_L1_T.csv` báo **11 cờ** (trong đó 4 cờ `3622`, `3625`, `3628`, `3714` đã được TV1 giải trình là cờ nhầm trong `local/ghi_chu_co_r2_L1_T.md`).
- **5 hộp còn cờ cần K1 xác minh trực tiếp trên camera & LiDAR:**
  - [ ] `s01f11 #3630` (`Car`, `E6 R_PTS` — cách 47 m, ít điểm)
  - [ ] `s01f21 #3644` (`Car`, `E8 R_OCCLUDED_RAY`)
  - [ ] `s01f41 #3707` (`Pedestrian`, `E2 R_DAY` — kiểm tra camera xem chân khớp đáy -1,25 m hay bị lơ lửng)
  - [ ] `s01f51 #3732` (`E6 R_PTS`, `E3 R_ROOF_CLIP`)
  - [ ] `s01f51 #3739` (`Cyclist`, `E2 R_DAY`, `E6 R_CLUTTER` — kiểm tra camera xem có người ngồi trên xe hay xe đỗ)
- **5 hộp TV1 mới thêm theo `ĐX-04` (`≤ 30 m`) cần K1 kiểm hướng `yaw` và kích thước:**
  - [ ] `s01f01 #3983` (`Cyclist`), `s01f01 #3984` (`Cyclist`)
  - [ ] `s01f21 #3985` (`Pedestrian`)
  - [ ] `s01f41 #3986` (`Pedestrian`), `s01f41 #3987` (`Cyclist`, `occluded=1`)
- Mọi lỗi phát hiện/sửa đều ghi vào `ket-qua/audit_log_r2.csv` (`round=2, lat=L1, tac_gia=TV1, nguoi_kiem=TV3, luot=2`, kèm `co_bi_script_co`), sau đó xuất `ket-qua/snapshots/r2_L1_K1.csv`.

## Kết luận K1

- [CHỜ TV3 XÁC NHẬN SAU KHI KIỂM TRÊN CVAT TASK 38]
