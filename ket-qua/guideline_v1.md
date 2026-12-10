# Guideline gán nhãn 3D Cuboid · v1 (Nhóm ChillCungAi)

## 1. Phạm vi & 5 lớp cố định
- **5 lớp:** `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`.
- **Ngưỡng gán:** Gán mọi vật thuộc 5 lớp trong phạm vi **≤ 50 m** có cụm điểm LiDAR hoặc thấy rõ trên camera.
- **Kích thước tham chiếu (dài × rộng × cao, mét):**
  - `Car`: 3.5–5.5 × 1.6–2.1 × 1.3–1.9
  - `Truck`: 5.0–12.0 × 2.0–2.8 × 2.2–4.0
  - `Bus`: 7.5–13.5 × 2.2–2.7 × 2.7–3.8
  - `Pedestrian`: 0.4–1.1 × 0.4–1.0 × 1.3–2.0
  - `Cyclist`: 1.2–2.2 × 0.5–1.1 × 1.3–2.0

## 2. Quy tắc đo được (Rule ID)
- **[R-ChillCungAi-1] Hướng đầu xe (`yaw`) và cạnh dài (`l > w`) [ĐX-06]:** Khi gán `Car`, `Truck`, `Bus`, `Cyclist`, cạnh dài `l` phải nằm dọc trục đầu xe (`l > w`) và `yaw` đo theo hướng đầu xe thật trên camera (không đặt cứng `0` hoặc `π`); quy ước hướng tiến của ego là `-y`. Sai lệch cho phép `≤ 30°`; lệch `> 90°` tính là **ngược đầu** (mức nặng). Đạt `0` hộp xe có `l < w` và `0` cờ `R_HEADING_PCA` trước khi export.
- **[R-ChillCungAi-2] Đáy chạm nền tại chỗ & kiểm lại nóc (`z`, `h`) [ĐX-01, ĐX-03]:** Khi mặt đường quanh vật có nhiều mức (bồn cây, dải phân cách, làn ngược chiều thấp hơn), hạ nguyên khối hộp ở view `Side` sao cho đáy chạm điểm mặt đường ngay dưới thân vật trong bán kính `2 m`, đạt `|đáy − nền| ≤ 0.20 m` (không lấy ngọn bồn cây hay làn khác làm nền). Sau khi chỉnh `z`, kiểm lại `h` để ôm điểm nóc, không còn điểm của vật nằm trên nắp hộp quá `0.10 m`.
- **[R-ChillCungAi-3] Che khuất (`occluded`):** Bật `occluded = True` khi vật bị che từ **15–20%** thân trở lên trên camera hoặc mất mảng điểm rõ ở một phần thân; dùng kích thước chuẩn của loại vật để suy rộng hộp, không co hộp theo phần nhìn thấy.
- **[R-ChillCungAi-4] Lọc hộp ma bụi cây & quét vật gần bị sót [ĐX-02, ĐX-04]:**
  - Vật trong `30–50 m` có `≥ 3` điểm LiDAR (hoặc thấy rõ trên camera) vẫn phải gán hộp; nếu không xác định được biên, ghi ca chờ phân xử.
  - Khi xuất snapshot lượt `T`, phải quét đủ camera trái, phải và phía sau (`cam07`, `cam08`) tìm `Cyclist` và `Pedestrian` trong `≤ 30 m` mà pre-label bỏ sót, đạt `0` lỗi `E5` mức nặng ở lượt `K1`.
  - Không gán hộp lên tường, cây, cột điện hoặc nhiễu mặt đất; nếu cụm điểm nghi `Cyclist`/`Pedestrian` không thấy người trên camera và đứng yên giữa 2 frame liền nhau trong khi vật thật đã di chuyển thì xóa (không giữ hộp trên bụi cây).
- **[R-ChillCungAi-5] Ranh giới `Car` / `Truck` (bán tải, van):** Xe con/SUV/MPV 4–7 chỗ và xe bán tải nhỏ không thùng cao gán `Car`; xe tải thùng rời/thùng kín, xe van chở hàng cỡ lớn có chiều dài `> 5.5 m` hoặc chiều cao `> 2.1 m` gán `Truck`.
- **[R-ChillCungAi-6] Ánh xạ mã frame và file `.bin` khi tạo task [ĐX-05]:** Khi tạo task CVAT, frame `s01fXX` phải lấy đúng tệp `sorted(lidar/*.bin)[XX]` đếm từ `0`, đạt tên tệp frame đầu tiên khớp danh sách frame đã khóa trong `session.md`.

## 3. Bảng mã lỗi chuẩn (ghi vào `audit_log_r2.csv`)
| Mã | Tên lỗi | Tiêu chí nhận biết | Mức mặc định |
| :--- | :--- | :--- | :--- |
| `E1` | Sai hướng | Yaw lệch `> 90°` (ngược đầu: `nang`); lệch `30°–90°` (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy z | Đáy hộp lơ lửng hoặc chìm `> 0.30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | Dài/rộng/cao lệch `> 15%` hoặc ngoài khoảng chuẩn (kể cả cắt nóc) | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian` ↔ `Cyclist` là `nang`; cặp khác `chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật rõ trong `≤ 50 m` chưa có hộp (`≤ 30 m`: `nang`, `> 30 m`: `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (nhiễu mặt đất, tường, bụi cây) | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch cụm điểm rõ (`> 0.30 m` hoặc BEV-IoU `[0.5, 0.7)`) | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai quy tắc 15–20% | `nhe` |

## 4. Changelog v0 → v1 (gắn mã đề xuất đã duyệt trong `cr_form.csv`)
| Mã đề xuất | Rule ID | Thay đổi từ v0 sang v1 |
| :--- | :--- | :--- |
| `ĐX-01` | `R-ChillCungAi-2` | Bổ sung quy định lấy điểm nền trong bán kính `2 m` ngay dưới thân vật, không lấy ngọn bồn cây hay làn ngược chiều (`|đáy − nền| ≤ 0.20 m`). |
| `ĐX-02` | `R-ChillCungAi-4` | Bổ sung tiêu chí đối chiếu camera + kiểm tra cụm điểm đứng yên giữa 2 frame liên tiếp để loại hộp ma `Cyclist`/`Pedestrian` trên bụi cây. |
| `ĐX-03` | `R-ChillCungAi-2` | Bổ sung bước kiểm lại chiều cao `h` sau khi hạ `z`, không để điểm của vật nằm trên nắp hộp quá `0.10 m`. |
| `ĐX-04` | `R-ChillCungAi-4` | Bổ sung bước quét đủ camera trái/phải/sau (`cam07`, `cam08`) tìm `Cyclist`/`Pedestrian` `≤ 30 m` bị pre-label bỏ sót trước khi xuất lượt `T`. |
| `ĐX-05` | `R-ChillCungAi-6` | Thêm quy tắc mới chuẩn hóa ánh xạ `s01fXX` → `sorted(lidar/*.bin)[XX]` (đếm từ `0`) khi tạo task CVAT. |
| `ĐX-06` | `R-ChillCungAi-1` | Làm rõ `l` là cạnh dài dọc trục đầu xe (`l > w`), đặt `yaw` theo camera (không đặt cứng `0`/`π`), đạt `0` cờ `R_HEADING_PCA` trước khi export. |
