# Session · Day 24

- Mã nhóm: ChillCungAi
- Lớp: K5-L2
- Ngày: 2026-12-10
- Số thành viên: 4 (TV1, TV2, TV3, TV4)

## Danh sách frame

- Nguồn: nhóm tự chọn (được coach cho phép), dữ liệu Data-VF.
- SEED: không dùng ngẫu nhiên. Cách chọn tất định: 24 frame rải đều trong `sequence_01`, chỉ số `round(1 + i·58/23)` với i = 0…23, rồi chia xen kẽ cho 4 phần việc (phần việc m nhận frame thứ m, m+4, m+8…).
- Tệp: `local/frames.txt` (24 dòng, thứ tự như dưới).
- SHA256 danh sách frame: `6e795b944ca2d10f4625a0fc07215af90429e465ffe476e6c02130261f6fd36a`
- CVAT 2.83.0, cvat-sdk 2.83.0.

## Lịch chuyền vòng 1 (`schedule.csv`)

| Phần việc | Frame | T | K1 | K2 |
| --- | --- | --- | --- | --- |
| L1 | s01f01 s01f11 s01f21 s01f31 s01f41 s01f51 | TV1 | TV2 | TV3 |
| L2 | s01f04 s01f14 s01f24 s01f34 s01f44 s01f54 | TV2 | TV3 | TV4 |
| L3 | s01f06 s01f16 s01f26 s01f36 s01f46 s01f56 | TV3 | TV4 | TV1 |
| L4 | s01f09 s01f19 s01f29 s01f39 s01f49 s01f59 | TV4 | TV1 | TV2 |

## Ghi chú pre-label và snapshot

- L2 (task CVAT 38): pre-label PointPillars (`best_config.json` Day 14) đã lọc hộp ma (xe ego, Cyclist dọc hàng rào, điểm tin cậy thấp, xe lơ lửng) và chuẩn hóa hướng phương tiện về `-y`: 209 → 109 hộp.
- `r0_L2.csv` lấy từ chính file pre-label đã nạp vào task 38, vì snapshot r0 chưa được xuất từ CVAT trước khi tác giả sửa.
- Chi phí sửa L2 lượt T (r0 → r1_T): 18,6 (xóa 27, thêm 8, sửa 5; giữ 77); vẽ từ đầu 90 → tiết kiệm 79,3%.
- L4: `r0_L4.csv` được tái tạo bằng PointPillars với `d14_116/best_config.json` trên đúng 6 frame L4 sau khi không tìm thấy pre-label gốc trên remote Day 14; cần ghi nhận đây là bản tái tạo nếu coach yêu cầu đối chiếu provenance.

## Vai phụ trách

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | TV1 |
| Gom audit và snapshot | TV2 |
| Sprint script | TV3 |
| Nghiệm thu QC 5 | TV4 |
