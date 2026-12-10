# Guideline gán nhãn 3D Cuboid · v0 (Nhóm ChillCungAi)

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
- **[R-ChillCungAi-1] Hướng đầu xe (`yaw`):** Quy ước hướng đầu của mọi phương tiện (kể cả xe ego) là `-y`, luôn đối chiếu ảnh camera để mũi tên chỉ đúng đầu xe. Sai lệch cho phép `≤ 30°`; lệch `> 90°` tính là **ngược đầu** (mức nặng).
- **[R-ChillCungAi-2] Đáy hộp chạm mặt đường (`z`):** Hạ nguyên khối hộp ở góc nhìn `Side` sao cho đáy chạm hàng điểm mặt đường tại vị trí vật, sai số `≤ 0.20 m` (không kéo riêng cạnh đáy làm méo chiều cao).
- **[R-ChillCungAi-3] Che khuất (`occluded`):** Bật `occluded = True` khi vật bị che từ **15–20%** thân trở lên trên camera hoặc mất mảng điểm rõ ở một phần thân; dùng phần kích thước chuẩn của loại vật để suy rộng hộp, không co hộp theo phần nhìn thấy.
- **[R-ChillCungAi-4] Vật thưa điểm ở xa:** Vật trong khoảng `30–50 m` có ít nhất `≥ 3` điểm LiDAR (hoặc thấy rõ hình dạng trên camera) vẫn phải gán hộp; nếu hoàn toàn không xác định được biên, ghi ca chờ phân xử trong nhật ký/QC5. Không gán hộp lên tường, cây, cột điện hoặc cụm nhiễu mặt đất.
- **[R-ChillCungAi-5] Ranh giới `Car` / `Truck` (bán tải, van):** Xe con/SUV/MPV 4–7 chỗ và xe bán tải nhỏ không thùng cao gán `Car`; xe tải thùng rời/thùng kín, xe van chở hàng cỡ lớn có chiều dài `> 5.5 m` hoặc chiều cao `> 2.1 m` gán `Truck`.

## 3. Bảng mã lỗi chuẩn (ghi vào `audit_log`)
| Mã | Tên lỗi | Tiêu chí nhận biết | Mức mặc định |
| :--- | :--- | :--- | :--- |
| `E1` | Sai hướng | Yaw lệch `> 90°` (ngược đầu: `nang`); lệch `30°–90°` (`chinh`) | `nang` / `chinh` |
| `E2` | Sai đáy z | Đáy hộp lơ lửng hoặc chìm `> 0.30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | Dài/rộng/cao lệch `> 15%` hoặc ngoài khoảng chuẩn | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian` ↔ `Cyclist` là `nang`; cặp khác `chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật rõ trong `≤ 50 m` chưa có hộp (`≤ 30 m`: `nang`, `> 30 m`: `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (nhiễu mặt đất, tường, cây) | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch cụm điểm rõ (`> 0.30 m` hoặc BEV-IoU `[0.5, 0.7)`) | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai quy tắc 15–20% | `nhe` |
