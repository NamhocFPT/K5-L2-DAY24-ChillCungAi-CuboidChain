# Review L1 vòng 2 · K2 là TV2 (Dự thảo chờ K2 xác nhận)

## Phạm vi

- Phần việc: L1
- Tác giả nhãn: TV1 (`Nam`)
- Người kiểm K1: TV3 (`Thang`)
- Người kiểm K2: TV2 (`HoangAnh`)
- Máy/CVAT: CVAT local trên máy tác giả TV1 (Task 38, Job 34)
- Frame: `s01f01`, `s01f11`, `s01f21`, `s01f31`, `s01f41`, `s01f51`
- Bản trước review: `r2_L1_K1.csv` (`[CHỜ SỐ HỘP SAU K1]`)
- Bản sau review cần xuất từ CVAT: `r2_L1_K2.csv` (bản v1 chốt để QC 5 & so Gold)

## Checklist K2 cần xác nhận theo `guideline_v1.md`

- [ ] Đối chiếu lại toàn bộ các hộp K1 (`TV3`) vừa sửa hoặc xóa để bắt lỗi `nguon_loi=K1` (nếu có).
- [ ] Soát kỹ các lỗi còn sót (`nguon_loi=PL` hoặc `T`), đặc biệt:
  - Hướng đầu `yaw` và cạnh dài `l > w` (`ĐX-06`, tránh lỗi `E1` ngược đầu).
  - Đáy hộp `z` chạm nền trong bán kính 2 m và không cắt nóc `h` (`ĐX-01`, `ĐX-03`).
  - Các góc camera `cam07`/`cam08` trong `≤ 30 m` đảm bảo không sót `E5` nặng (`ĐX-04`).
- [ ] Ghi mọi lỗi phát hiện vào `ket-qua/audit_log_r2.csv` (`round=2, lat=L1, tac_gia=TV1, nguoi_kiem=TV2, luot=3`, kèm `co_bi_script_co`).
- [ ] Lưu CVAT, chạy `python ket-qua/checks.py` kiểm lần cuối và xuất `ket-qua/snapshots/r2_L1_K2.csv`.

## Kết luận K2

- [CHỜ TV2 XÁC NHẬN SAU KHI KIỂM TRÊN CVAT TASK 38]
