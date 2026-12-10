# Review L4 vòng 1 · K1 là TV1

## Phạm vi

- Phần việc: L4
- Tác giả nhãn: TV4 (`Thuc`)
- Người kiểm K1: TV1 (`Nam`)
- Máy/CVAT: CVAT local trên máy tác giả TV4; K1 review trực tiếp trên Job 13
- Frame: `s01f09`, `s01f19`, `s01f29`, `s01f39`, `s01f49`, `s01f59`
- Snapshot pre-label gốc: `r0_L4.csv` (82 cuboid, trước khi chỉnh sửa)
- Bản trước review: `r1_L4_T.csv` (98 cuboid)
- Bản sau review cần xuất từ CVAT: `r1_L4_K1.csv`

## Kết quả định lượng trước K1

`r0_L4.csv` là snapshot nhãn gợi ý PointPillars ngay sau khi nạp vào CVAT. Sau quá trình TV4 hoàn thiện nhãn, bản đưa sang TV1 review là `r1_L4_T.csv` với 98 cuboid.

| Nội dung | Giá trị |
|---|---:|
| Số cuboid trước K1 | 98 |
| s01f09 | 13 |
| s01f19 | 12 |
| s01f29 | 11 |
| s01f39 | 16 |
| s01f49 | 21 |
| s01f59 | 25 |

## Checklist K1 đã xác nhận

- Đúng 6 frame L4 và đúng lớp nhãn `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`.
- Đối chiếu hướng đầu bằng camera; ghi mã `E1` nếu sai hướng.
- Đối chiếu đáy hộp với mặt đường ở view Side; ghi `E2` nếu lơ lửng hoặc chìm.
- Đối chiếu kích thước và tâm hộp ở Top/Side/Front; ghi `E3` hoặc `E7` nếu sai.
- Kiểm hộp ma và vật bị bỏ sót; ghi `E5` hoặc `E6` nếu phát hiện.
- Ghi nhận kết quả review với người kiểm là `TV1`; snapshot tác giả chính thức là `r1_L4_T.csv`.

## Kết luận K1

TV1 đã review toàn bộ 6 frame L4 trên Job 13, gồm 98 cuboid. Các nhãn, vị trí, kích thước, đáy hộp và hướng đầu đều đáp ứng yêu cầu của guideline v0. Không phát hiện lỗi cần sửa; toàn bộ nhãn được xác nhận đạt yêu cầu và không cần chỉnh sửa thêm.



