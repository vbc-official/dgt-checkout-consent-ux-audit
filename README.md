# Kiểm chuẩn giao diện rà soát đơn hàng và checkbox đồng ý Điều 12

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-checkout-consent-ux-audit` | **Giấy phép:** MIT

Kiểm tra toàn diện giao diện trang thanh toán (Checkout UX) trên website/app TMĐT nhằm đảm bảo tuân thủ cơ chế giao kết hợp đồng trực tuyến, bước rà soát đơn hàng và checkbox đồng ý Điều kiện giao dịch chung không tích sẵn.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm chuẩn giao diện rà soát đơn hàng và checkbox đồng ý Điều 12** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Chuẩn bị nộp hồ sơ thông báo Mẫu 01 hoặc đăng ký Sàn Mẫu 02/05 trên online.gov.vn (nội dung thường bị chuyên viên trả về sửa).
- Thiết kế lại trang Checkout để loại bỏ các mẫu giao diện thao túng (dark patterns) theo Luật Bảo vệ quyền lợi người tiêu dùng 2023.
- Cần kiểm tra tích hợp đồng thời checkbox đồng ý Điều kiện giao dịch chung và Chính sách bảo vệ dữ liệu cá nhân.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-checkout-consent-ux-audit` để thực hiện: Kiểm chuẩn giao diện rà soát đơn hàng và checkbox đồng ý Điều 12."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm chuẩn giao diện rà soát đơn hàng và checkbox đồng ý Điều 12."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm chuẩn giao diện rà soát đơn hàng và checkbox đồng ý Điều 12."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 52/2013/NĐ-CP (sửa đổi) và Nghị định 248/2026/NĐ-CP - quy định về quy trình giao kết hợp đồng sử dụng chức năng đặt hàng trực tuyến.
- Luật Giao dịch điện tử 2023 - giá trị pháp lý của thông điệp dữ liệu và xác nhận giao kết hợp đồng điện tử.
- Luật Bảo vệ quyền lợi người tiêu dùng 2023 - cấm tự động tích chọn dịch vụ/điều khoản gây bất lợi hoặc che giấu phí phát sinh.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Ảnh chụp hoặc URL trang Checkout** | Toàn bộ các bước từ Giỏ hàng -> Nhập địa chỉ -> Chọn thanh toán -> Rà soát đơn -> Xác nhận đặt hàng. |
| **Cấu trúc giá & phí hiển thị** | Cách hiển thị giá gốc, giảm giá, thuế VAT, phí vận chuyển, phụ phí đóng gói hoặc bảo hiểm đơn hàng. |
| **Các checkbox hiện có** | Nội dung văn bản cạnh checkbox, trạng thái mặc định (checked hay unchecked) và liên kết mở popup chính sách. |
| **Email/Màn hình xác nhận đơn** | Nội dung thông báo gửi cho khách ngay sau khi bấm nút Đặt hàng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Ảnh chụp hoặc URL trang Checkout": "<Toàn bộ các bước từ Giỏ hàng -> Nhập địa chỉ -> >",
  "Cấu trúc giá & phí hiển thị": "<Cách hiển thị giá gốc, giảm giá, thuế VAT, phí v>",
  "Các checkbox hiện có": "<Nội dung văn bản cạnh checkbox, trạng thái mặc đ>",
  "Email/Màn hình xác nhận đơn": "<Nội dung thông báo gửi cho khách ngay sau khi bấ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra bước rà soát và chỉnh sửa đơn hàng trước khi chốt
  - Xác minh người mua được xem lại toàn bộ thông tin: tên hàng, số lượng, đơn giá, tổng tiền thanh toán, địa chỉ nhận, phương thức giao và trả tiền.
  - Kiểm tra sự tồn tại của nút Quay lại / Chỉnh sửa thông tin trước bước xác nhận cuối cùng.

### Bước 2: Kiểm chuẩn checkbox đồng ý Điều kiện giao dịch chung
  - Đảm bảo có checkbox rõ ràng với nội dung: Tôi đã đọc và đồng ý với Điều kiện giao dịch chung và Chính sách bảo mật.
  - Kiểm tra trạng thái mặc định PHẢI để trống (unchecked), người dùng phải chủ động tích mới kích hoạt nút Đặt hàng.

### Bước 3: Rà soát loại bỏ Dark Patterns và phí ẩn
  - Loại bỏ mọi checkbox tích sẵn cho dịch vụ cộng thêm (bảo hiểm hàng hóa, gói quà, đăng ký nhận bản tin quảng cáo).
  - Đảm bảo tổng số tiền cuối cùng (bao gồm VAT và phí ship) hiển thị rõ ràng trước khi khách bấm Đặt hàng.

### Bước 4: Kiểm tra cơ chế gửi xác nhận giao kết hợp đồng
  - Xác minh hệ thống tự động hiển thị trang Đặt hàng thành công kèm mã đơn hàng và gửi email/SMS xác nhận có thể lưu trữ được.
  - Đảm bảo khách hàng có nút Hủy đơn hàng hoặc hướng dẫn hủy đơn ngay trên trang chi tiết đơn hàng.

### Bước 5: Lập báo cáo lỗi UX và đề xuất sửa code giao diện
  - Ghi nhận các điểm không đạt kèm ảnh chụp minh họa và câu chữ chuẩn pháp lý cần thay thế.
  - Kiểm thử lại trên cả phiên bản Desktop, Mobile Web và App sau khi đội kỹ thuật cập nhật.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc 0-1 cho Checkbox: Trạng thái mặc định luôn = 0 (Unchecked); Nút Đặt hàng chỉ hoạt động khi Checkbox = 1 (User Checked).
- Quy tắc minh bạch giá: Tổng tiền hiển thị ở bước cuối = Giá hàng hóa + Thuế + Phí vận chuyển + Phí dịch vụ (không phát sinh phụ phí sau khi bấm Đặt hàng).
- Quy tắc tách bạch đồng ý: Đồng ý Điều kiện giao dịch chung (bắt buộc để mua hàng) phải tách rời với đồng ý nhận tin quảng cáo/tiếp thị (tùy chọn).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Để dòng chữ mờ: Bằng việc bấm Đặt hàng, bạn mặc nhiên đồng ý... mà không có checkbox chủ động tích chọn.
- [!] Checkbox bị tích sẵn (pre-checked) hoặc gộp chung đồng ý mua hàng với đồng ý nhận email marketing.
- [!] Phí vận chuyển hoặc phụ phí cổng thanh toán chỉ hiện ra sau khi khách đã bấm xác nhận đặt hàng.

### Checklist đầu ra bắt buộc
- [ ] Bảng kiểm chuẩn Checkout UX (Pass/Fail) theo tiêu chí Bộ Công Thương và Luật Bảo vệ NTD 2023.
- [ ] Bộ câu chữ chuẩn cho Checkbox đồng ý điều khoản và màn hình rà soát đơn hàng.
- [ ] Danh sách lỗi Dark Patterns cần loại bỏ trên Desktop và Mobile App.
- [ ] Bằng chứng ảnh chụp luồng Checkout đã sửa đạt chuẩn phục vụ nộp hồ sơ online.gov.vn.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-checkout-consent-ux-audit.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-checkout-consent-ux-audit` (Windows) hoặc `~/.gemini/config/plugins/dgt-checkout-consent-ux-audit` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-checkout-consent-ux-audit/` vào `.agents/skills/dgt-checkout-consent-ux-audit` hoặc `.claude/skills/dgt-checkout-consent-ux-audit`.

### Cấu trúc tệp trong Repository
```text
dgt-checkout-consent-ux-audit/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-checkout-consent-ux-audit/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
