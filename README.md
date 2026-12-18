# Thiết lập quy trình ký số USB Token và đóng dấu văn bản PDF chuẩn pháp lý

> **Nhóm chuyên môn:** TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân | **Kho độc lập:** `vbc-official/dgt-digital-signature-workflow` | **Giấy phép:** MIT

Hướng dẫn thiết lập quy trình ký số bằng USB Token, HSM hoặc Remote Signing trên văn bản PDF (chuẩn PAdES), cấu hình hiển thị chữ ký và đóng dấu thời gian đúng quy định văn thư lưu trữ điện tử.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết lập quy trình ký số USB Token và đóng dấu văn bản PDF chuẩn pháp lý** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp cần chuẩn hóa việc ký số hợp đồng, công văn gửi cơ quan nhà nước, hóa đơn, biên bản nghiệm thu dưới dạng PDF.
- Cần cấu hình phần mềm ký số (Adobe Acrobat, Foxit, phần mềm ký số nội bộ) hiển thị đúng thông tin pháp nhân, người ký, ngày ký và con dấu.
- Gặp lỗi chữ ký số không hợp lệ, lỗi mất chữ ký khi ghép file PDF hoặc không xác minh được trên hệ thống Dịch vụ công.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `dgt-digital-signature-workflow` để thực hiện: Thiết lập quy trình ký số USB Token và đóng dấu văn bản PDF chuẩn pháp lý."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết lập quy trình ký số USB Token và đóng dấu văn bản PDF chuẩn pháp lý."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết lập quy trình ký số USB Token và đóng dấu văn bản PDF chuẩn pháp lý."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 30/2020/NĐ-CP về công tác văn thư - quy chuẩn kỹ thuật hiển thị chữ ký số của người có thẩm quyền và chữ ký số của cơ quan, tổ chức trên văn bản điện tử.
- Luật Giao dịch điện tử 2023 và quy chuẩn kỹ thuật chữ ký số trên tài liệu PDF (PAdES).
- Thông tư hướng dẫn định dạng thông điệp dữ liệu và quy trình kiểm tra chứng thư số.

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
| **Loại chứng thư số sử dụng** | USB Token cá nhân/tổ chức, HSM server hoặc Remote Signing từ nhà cung cấp CA công cộng được cấp phép. |
| **Loại văn bản cần ký** | Công văn hành chính gửi cơ quan nhà nước, hợp đồng kinh tế hai bên hay hồ sơ nộp Dịch vụ công. |
| **Mẫu hình ảnh chữ ký & con dấu** | Ảnh chữ ký tay nền trong suốt (PNG) của người có thẩm quyền và ảnh con dấu đỏ tổ chức (nếu áp dụng mẫu văn thư). |
| **Phần mềm ký số** | Công cụ ký (VD: VNPT-CA, Viettel-CA, BKAV, MISA, Adobe Acrobat hoặc module ký số tích hợp web). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại chứng thư số sử dụng": "<USB Token cá nhân/tổ chức, HSM server hoặc Remot>",
  "Loại văn bản cần ký": "<Công văn hành chính gửi cơ quan nhà nước, hợp đồ>",
  "Mẫu hình ảnh chữ ký & con dấu": "<Ảnh chữ ký tay nền trong suốt (PNG) của người có>",
  "Phần mềm ký số": "<Công cụ ký (VD: VNPT-CA, Viettel-CA, BKAV, MISA,>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chuẩn hóa file PDF trước khi ký số
  - Xuất văn bản sang chuẩn PDF/A hoặc PDF thông thường không đặt mật khẩu khóa chỉnh sửa (nếu đặt password khóa sẽ không ký số được).
  - Kiểm tra lề, vị trí trống tại mục Người đại diện ký để đặt khung hiển thị chữ ký số không che mất nội dung văn bản.

### Bước 2: Cấu hình khung hiển thị chữ ký số theo chuẩn NĐ 30/2020/NĐ-CP
  - Đối với văn bản hành chính/công văn: Ký số người có thẩm quyền (hiển thị chữ ký tay) tại vị trí ký và ký số của tổ chức (hiển thị hình ảnh con dấu đỏ, tên tổ chức, thời gian ký) trùm lên 1/3 chữ ký về phía bên trái.
  - Đối với hợp đồng kinh tế: Đảm bảo hiển thị rõ tên đơn vị/người ký, ngày giờ ký chính xác theo định dạng chuẩn.

### Bước 3: Thực hiện ký số đa bên tuần tự đúng kỹ thuật
  - Bên A thực hiện ký số với chế độ cho phép bên khác ký tiếp (không chọn Lock document after signing khi còn bên B chưa ký).
  - Bên B mở file đã có chữ ký của Bên A và ký bổ sung vào trường chữ ký thứ 2; tuyệt đối không in ra scan lại hoặc dùng công cụ ghép/nén PDF làm vỡ chữ ký cũ.

### Bước 4: Tích hợp Dấu thời gian (Timestamp) và LTV
  - Cấu hình URL máy chủ Timestamp (TSA) của nhà cung cấp CA trong phần mềm ký số.
  - Bật nhúng thông tin kiểm tra thu hồi chứng thư số (CRL/OCSP) vào file PDF để đảm bảo hiệu lực xác minh lâu dài.

### Bước 5: Kiểm tra xác thực chữ ký số sau khi ký
  - Mở file PDF thành phẩm bằng phần mềm đọc PDF chuẩn hoặc công cụ kiểm tra chữ ký số của Trung tâm Chứng thực điện tử quốc gia (NEAC).
  - Xác nhận trạng thái Valid (dấu tích xanh), không có cảnh báo Document has been altered since signature was applied.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc bất khả xâm phạm: Sau khi đã ký số, MỌI thao tác chỉnh sửa nội dung, nén file PDF, đổi kích thước trang hay xóa trang đều làm chữ ký số bị vô hiệu hóa ngay lập tức.
- Quy tắc vị trí dấu tổ chức (NĐ 30/2020): Hình ảnh dấu của cơ quan/tổ chức đặt trùm lên khoảng 1/3 hình ảnh chữ ký của người có thẩm quyền về phía bên trái.
- Quy tắc ký nhiều bên: Bên ký trước KHÔNG được khóa tài liệu (Lock document) để giữ quyền thêm chữ ký hợp lệ cho bên ký sau.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Bên A ký số xong, Bên B lại mở file bằng trình duyệt rồi bấm Print to PDF để in lại, làm mất hoàn toàn chữ ký số mật mã của Bên A.
- [!] Cắm USB Token ký nhưng máy tính sai múi giờ hoặc chưa cài chứng thư số gốc (Root CA) của Bộ TT&TT nên hiển thị dấu chấm hỏi vàng.
- [!] Gửi file hợp đồng đã ký số nhưng lại nén/giảm dung lượng PDF bằng công cụ online miễn phí làm hỏng cấu trúc chữ ký.

### Checklist đầu ra bắt buộc
- [ ] Tài liệu hướng dẫn cấu hình phần mềm ký số (Adobe/Plugin) chuẩn vị trí và hiển thị theo NĐ 30/2020/NĐ-CP.
- [ ] Quy trình ký số đa bên (Bên A -> Bên B) không làm hỏng chữ ký cũ.
- [ ] Hướng dẫn cấu hình Timestamp (TSA) và kiểm tra tính hợp lệ trên công cụ NEAC / Adobe Reader.
- [ ] Checklist xử lý các lỗi thường gặp khi nộp hồ sơ PDF ký số lên Cổng Dịch vụ công.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/dgt-digital-signature-workflow.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\dgt-digital-signature-workflow` (Windows) hoặc `~/.gemini/config/plugins/dgt-digital-signature-workflow` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/dgt-digital-signature-workflow/` vào `.agents/skills/dgt-digital-signature-workflow` hoặc `.claude/skills/dgt-digital-signature-workflow`.

### Cấu trúc tệp trong Repository
```text
dgt-digital-signature-workflow/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/dgt-digital-signature-workflow/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
