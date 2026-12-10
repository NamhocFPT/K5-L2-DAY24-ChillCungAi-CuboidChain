# Review L4 vòng 1 · K1 là TV1

## Phạm vi

- Phần việc: L4
- Tác giả nhãn: TV4 (`Thuc`)
- Người kiểm K1: TV1 (`Nam`)
- Máy/CVAT: CVAT local trên máy tác giả TV4; K1 review trực tiếp trên Job 12
- Frame: `s01f09`, `s01f19`, `s01f29`, `s01f39`, `s01f49`, `s01f59`
- Bản trước review: `r1_L4_T.csv`
- Bản sau review cần xuất từ CVAT: `r1_L4_K1.csv`

## Kết quả định lượng trước K1

| Nội dung | Giá trị |
|---|---:|
| Số cuboid trước K1 | 99 |
| s01f09 | 11 |
| s01f19 | 11 |
| s01f29 | 13 |
| s01f39 | 19 |
| s01f49 | 24 |
| s01f59 | 21 |

## Checklist K1 cần xác nhận

- Đúng 6 frame L4 và đúng lớp nhãn `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`.
- Đối chiếu hướng đầu bằng camera; ghi mã `E1` nếu sai hướng.
- Đối chiếu đáy hộp với mặt đường ở view Side; ghi `E2` nếu lơ lửng hoặc chìm.
- Đối chiếu kích thước và tâm hộp ở Top/Side/Front; ghi `E3` hoặc `E7` nếu sai.
- Kiểm hộp ma và vật bị bỏ sót; ghi `E5` hoặc `E6` nếu phát hiện.
- Ghi từng ca vào `audit_log_r1.csv` với người kiểm là `TV1`, rồi xuất snapshot sau K1 thành `r1_L4_K1.csv`.

## Ghi chú chuyển giao

Báo cáo này thay cho báo cáo “tự review TV4”. TV4 là tác giả L4, không phải người review K1. TV1 là người review chính thức; TV2 là K2 theo lịch vòng 1.
