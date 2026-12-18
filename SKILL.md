---
name: xnk-bill-of-lading-sea-air
description: >-
  Kích hoạt khi: Khi hãng tàu hoặc Forwarder gửi bản nháp vận đơn (Draft B/L / Draft AWB) để xác nhận trước khi phát hành bản chính. Rà soát nội dung Vận đơn đường biển (Master B/L, House B/L, Surrendered B/L, Seaway Bill) và Vận đơn hàng không (MAWB, HAWB) để đảm bảo đúng pháp lý sở hữu hàng hóa, nhận hàng nhanh và hợp lệ thanh toán. Đầu ra: Phiếu kiểm tra Draft B/L / AWB (từng trường thông tin Đạt / Cần sửa).
---

# Kiểm tra Vận đơn đường biển (B/L) và đường hàng không (AWB)

> **Nhóm chuyên môn:** Xuất Nhập Khẩu, Hải quan & Logistics | **Repository:** `vbc-official/xnk-bill-of-lading-sea-air`

## 1. Khi nào kích hoạt
- Khi hãng tàu hoặc Forwarder gửi bản nháp vận đơn (Draft B/L / Draft AWB) để xác nhận trước khi phát hành bản chính.
- Khi cần quyết định nên lấy Original B/L, Surrendered B/L hay Seaway Bill dựa trên tiến độ thanh toán.
- Khi phát hiện sai sót trên vận đơn đã phát hành cần làm thủ tục tu chỉnh vận đơn (B/L Amendment) hoặc chỉnh sửa Manifest.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Bộ luật Hàng hải Việt Nam 2015 và Quy tắc Hague-Visby / Hamburg về vận đơn đường biển.
- Công ước Montreal 1999 về vận chuyển hàng không quốc tế (điều chỉnh AWB).
- Điều 19, 20, 21, 23 của UCP 600 về kiểm tra chứng từ vận tải.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bản nháp Vận đơn (Draft B/L hoặc Draft AWB)** | Toàn bộ mặt trước của vận đơn. |
| **Invoice & Packing List chuẩn** | Để đối chiếu số kiện, trọng lượng, thể tích, mô tả hàng hóa. |
| **Phương thức thanh toán đang dùng** | T/T trả trước, T/T trả sau, D/P, D/A hay L/C để chọn loại B/L phù hợp. |
| **Yêu cầu từ hợp đồng/L/C (nếu có)** | Cách ghi Shipper, Consignee, Notify Party, Freight Prepaid/Collect. |

## 4. Quy trình thực hiện từng bước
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

## 5. Công thức & Quy tắc kiểm soát
- Master B/L do Hãng tàu phát hành (nhận hàng trực tiếp tại hãng tàu); House B/L do Forwarder phát hành (lấy D/O tại Forwarder, dễ phát sinh thêm phí local).
- AWB KHÔNG phải là chứng từ sở hữu hàng hóa (Non-negotiable); hàng đến sân bay người nhận có tên trên AWB có thể nhận hàng ngay mà không cần xuất trình AWB gốc.
- Với D/P hoặc L/C, Shipper tuyệt đối không phát hành Surrendered B/L hay Seaway Bill trước khi ngân hàng xác nhận thanh toán/chấp nhận.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Chủ quan không kiểm tra Draft B/L trước giờ Cut-off, đến khi tàu chạy mới phát hiện sai tên Consignee hoặc sai số Seal phải tốn phí sửa Manifest và chậm thông quan.
- [!] Xuất hàng thanh toán T/T trả sau nhưng lại đồng ý phát hành Seaway Bill hoặc ghi đích danh người mua trên AWB mà không có bảo đảm, dẫn đến mất hàng mất tiền.
- [!] Khai báo nhầm số lượng container/kiện hoặc quên kiểm tra điều khoản 'Shipper's Load, Count and Seal' khi tự đóng hàng.

### Checklist đầu ra bắt buộc
- [ ] Phiếu kiểm tra Draft B/L / AWB (từng trường thông tin Đạt / Cần sửa).
- [ ] Khuyến nghị hình thức phát hành vận đơn an toàn theo phương thức thanh toán.
- [ ] Checklist đối chiếu khớp số liệu B/L với Packing List và Manifest.
- [ ] Hướng dẫn thủ tục ký hậu vận đơn (Endorsement) nếu là To Order B/L.
