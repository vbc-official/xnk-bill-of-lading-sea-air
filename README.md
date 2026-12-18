# Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Kho độc lập:** `vbc-official/xnk-bill-of-lading-sea-air` | **Giấy phép:** MIT

Rà soát nội dung Vận đơn đường biển (Master B/L, House B/L, Surrendered B/L, Seaway Bill) và Vận đơn hàng không (MAWB, HAWB) để đảm bảo đúng pháp lý sở hữu hàng hóa, nhận hàng nhanh và hợp lệ thanh toán.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi hãng tàu hoặc Forwarder gửi bản nháp vận đơn (Draft B/L / Draft AWB) để xác nhận trước khi phát hành bản chính.
- Khi cần quyết định nên lấy Original B/L, Surrendered B/L hay Seaway Bill dựa trên tiến độ thanh toán.
- Khi phát hiện sai sót trên vận đơn đã phát hành cần làm thủ tục tu chỉnh vận đơn (B/L Amendment) hoặc chỉnh sửa Manifest.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `xnk-bill-of-lading-sea-air` để thực hiện: Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Hàng hải Việt Nam 2015 và Quy tắc Hague-Visby / Hamburg về vận đơn đường biển.
- Công ước Montreal 1999 về vận chuyển hàng không quốc tế (điều chỉnh AWB).
- Điều 19, 20, 21, 23 của UCP 600 về kiểm tra chứng từ vận tải.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bản nháp Vận đơn (Draft B/L hoặc Draft AWB)** | Toàn bộ mặt trước của vận đơn. |
| **Invoice & Packing List chuẩn** | Để đối chiếu số kiện, trọng lượng, thể tích, mô tả hàng hóa. |
| **Phương thức thanh toán đang dùng** | T/T trả trước, T/T trả sau, D/P, D/A hay L/C để chọn loại B/L phù hợp. |
| **Yêu cầu từ hợp đồng/L/C (nếu có)** | Cách ghi Shipper, Consignee, Notify Party, Freight Prepaid/Collect. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Bản nháp Vận đơn (Draft B/L hoặc Draft AWB)": "<Toàn bộ mặt trước của vận đơn.>",
  "Invoice & Packing List chuẩn": "<Để đối chiếu số kiện, trọng lượng, thể tích, mô >",
  "Phương thức thanh toán đang dùng": "<T/T trả trước, T/T trả sau, D/P, D/A hay L/C để >",
  "Yêu cầu từ hợp đồng/L/C (nếu có)": "<Cách ghi Shipper, Consignee, Notify Party, Freig>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra các bên liên quan (Shipper, Consignee, Notify Party)
  - Xác định loại vận đơn: Vận đơn đích danh (Straight B/L ghi tên người nhận cụ thể) hay Vận đơn theo lệnh (To Order B/L dùng cho L/C hoặc D/P).
  - Đảm bảo tên, địa chỉ, mã số thuế (nếu nước nhập yêu cầu) của Consignee và Notify Party chính xác tuyệt đối.

### Bước 2: Đối chiếu thông tin cảng, tàu, container và hàng hóa
  - Kiểm tra Tên tàu/Số chuyến (Vessel/Voyage), Cảng xếp (POL), Cảng dỡ (POD), Số Container/Số Seal (đối với FCL).
  - Đối chiếu Số kiện, Gross Weight, CBM với Packing List và Invoice.

### Bước 3: Kiểm tra tình trạng bốc hàng và ghi chú sạch (Clean On-Board)
  - Đảm bảo vận đơn có ghi chú 'Clean' hoặc không có ghi chú xấu về bao bì/hàng hóa hư hỏng.
  - Kiểm tra ngày 'Shipped on board' (ngày hàng thực tế lên tàu) khớp tiến độ hợp đồng và L/C.

### Bước 4: Kiểm tra điều khoản cước phí và loại phát hành vận đơn
  - Xác nhận mục Freight ghi 'Freight Prepaid' (nếu bán CIF/CFR/CPT/CIP/DDP) hoặc 'Freight Collect' (nếu bán FOB/EXW/FCA).
  - Chọn đúng hình thức phát hành: Original B/L (3 bản gốc, dùng giữ quyền sở hữu khi chưa thu đủ tiền), Surrendered B/L (đã thu tiền, lấy hàng nhanh không cần gửi B/L gốc), hoặc Seaway Bill.

### Bước 5: Xác nhận phát hành hoặc yêu cầu sửa đổi kịp thời
  - Gửi xác nhận Draft B/L trước giờ cắt máng (SI Cut-off) để tránh phí chỉnh sửa Manifest (thường 40-100 USD/lần).
  - Lưu giữ bản scan B/L chính thức và theo dõi lộ trình tàu (Tracking) để kịp thời gửi chứng từ cho bên mua.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Master B/L do Hãng tàu phát hành (nhận hàng trực tiếp tại hãng tàu); House B/L do Forwarder phát hành (lấy D/O tại Forwarder, dễ phát sinh thêm phí local).
- AWB KHÔNG phải là chứng từ sở hữu hàng hóa (Non-negotiable); hàng đến sân bay người nhận có tên trên AWB có thể nhận hàng ngay mà không cần xuất trình AWB gốc.
- Với D/P hoặc L/C, Shipper tuyệt đối không phát hành Surrendered B/L hay Seaway Bill trước khi ngân hàng xác nhận thanh toán/chấp nhận.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Chủ quan không kiểm tra Draft B/L trước giờ Cut-off, đến khi tàu chạy mới phát hiện sai tên Consignee hoặc sai số Seal phải tốn phí sửa Manifest và chậm thông quan.
- [!] Xuất hàng thanh toán T/T trả sau nhưng lại đồng ý phát hành Seaway Bill hoặc ghi đích danh người mua trên AWB mà không có bảo đảm, dẫn đến mất hàng mất tiền.
- [!] Khai báo nhầm số lượng container/kiện hoặc quên kiểm tra điều khoản 'Shipper's Load, Count and Seal' khi tự đóng hàng.

### Checklist đầu ra bắt buộc
- [ ] Phiếu kiểm tra Draft B/L / AWB (từng trường thông tin Đạt / Cần sửa).
- [ ] Khuyến nghị hình thức phát hành vận đơn an toàn theo phương thức thanh toán.
- [ ] Checklist đối chiếu khớp số liệu B/L với Packing List và Manifest.
- [ ] Hướng dẫn thủ tục ký hậu vận đơn (Endorsement) nếu là To Order B/L.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/xnk-bill-of-lading-sea-air.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\xnk-bill-of-lading-sea-air` (Windows) hoặc `~/.gemini/config/plugins/xnk-bill-of-lading-sea-air` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/xnk-bill-of-lading-sea-air/` vào `.agents/skills/xnk-bill-of-lading-sea-air` hoặc `.claude/skills/xnk-bill-of-lading-sea-air`.

### Cấu trúc tệp trong Repository
```text
xnk-bill-of-lading-sea-air/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/xnk-bill-of-lading-sea-air/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
