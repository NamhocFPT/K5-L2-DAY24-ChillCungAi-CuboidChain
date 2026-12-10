# Tự review L4 · TV4

## Phạm vi

- Phần việc: L4
- Người review: TV4 (`Thuc`)
- Frame: `s01f09`, `s01f19`, `s01f29`, `s01f39`, `s01f49`, `s01f59`
- Bản so sánh: `r0_L4.csv` → `r1_L4_T.csv`

## Kết quả định lượng

| Nội dung | r0 pre-label | r1 sau tự review |
|---|---:|---:|
| Tổng số cuboid | 82 | 99 |
| s01f09 | 16 | 11 |
| s01f19 | 11 | 11 |
| s01f29 | 9 | 13 |
| s01f39 | 13 | 19 |
| s01f49 | 14 | 24 |
| s01f59 | 19 | 21 |

## Phân bố lớp sau tự review

| Lớp | Số hộp |
|---|---:|
| Car | 56 |
| Truck | 7 |
| Bus | 1 |
| Cyclist | 30 |
| Pedestrian | 5 |

## Các điểm đã tự kiểm

- Đủ 6 frame và đúng danh sách frame L4.
- Đã đối chiếu lớp nhãn với 5 lớp trong `guideline_v0.md`.
- Đã kiểm tra trường `yaw`: 82 hộp có yaw 0, 16 hộp có yaw π và 1 hộp có yaw khác; các hộp này cần được đối chiếu camera nếu chưa ghi bằng chứng riêng.
- Đã kiểm tra biến động số hộp: tổng tăng 17 hộp so với pre-label; các frame tăng nhiều nhất là `s01f49` (+10) và `s01f39` (+6), cần ưu tiên đối chiếu vật thể thêm.
- Chưa kết luận đạt đối với đáy hộp, tâm hộp và hướng đầu chỉ từ CSV; các mục này cần xác nhận trực quan trên Top/Side/Front và camera.
- Không tự sửa thêm snapshot sau khi xuất; mọi chỉnh sửa tiếp theo phải thực hiện trong CVAT rồi xuất lại CSV.

## Kết luận

`r1_L4_T.csv` đã được tự review ở mức hồ sơ và kiểm tra định lượng. Trạng thái: **chờ xác nhận trực quan các ca yaw khác 0/π, các hộp thêm ở s01f39 và s01f49, cùng đáy/kích thước/tâm trên CVAT**.
