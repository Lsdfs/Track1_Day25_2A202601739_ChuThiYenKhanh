# Mô phỏng kiểm chứng stakeholder

Ngày: 27/08/2026  
Mục đích: kiểm tra giả thuyết sản phẩm, kênh và One-Pager trước khi tiếp cận thật. Đây là mô phỏng, không phải bằng chứng khách hàng hay partner thật.

## Mô phỏng merchant

| Persona | Bối cảnh | Phản hồi về đề xuất | Băn khoăn | Điều chỉnh sản phẩm |
|---|---|---|---|---|
| Chủ shop thời trang | 120 ticket/tuần; Zalo OA đông lúc 20:00–22:00 | Muốn phản hồi nhanh về giao hàng và đổi trả | Không muốn bot tự duyệt hoàn tiền | Chuyển yêu cầu hoàn tiền sang người thật; thêm guardrail rõ ràng |
| Quản lý vận hành shop mỹ phẩm | 180 ticket/tuần; nhiều câu hỏi COD | Cần tra cứu đơn hàng và một inbox thống nhất | Nhân viên phải thấy ngay ticket được chuyển tiếp | Thêm handoff qua Zalo OA/Haravan và tóm tắt hội thoại |
| Founder shop đồ gia dụng | 90 ticket/tuần; 2 nhân viên CSKH | Chỉ trả tiền khi ticket được giải quyết | Cần giới hạn chi tiêu | Tính phí theo ticket giải quyết ($0.99) và đặt cảnh báo/giới hạn tháng |

## Mô phỏng PLG onboarding

**Luồng được kiểm tra:** merchant tạo tài khoản từ landing page, chọn mẫu knowledge base cho giao hàng/đổi trả/COD, thử 20 ticket miễn phí và nhúng widget chat hoặc kết nối Zalo OA.  
**Giá trị nhận được trước khi mua:** merchant thấy containment, ticket handoff và chi phí theo ticket giải quyết trong dashboard.  
**Điểm cần cải thiện:** thêm checklist onboarding 5 phút, template chính sách theo ngành hàng và cảnh báo giới hạn chi tiêu.  
**Người phụ trách / hạn:** Founder — 15/09/2026.

## Pilot mô phỏng

| Chỉ số | Kết quả mô phỏng |
|---|---:|
| Thời lượng | 4 tuần |
| Merchant tham gia | 3 |
| Ticket xử lý | 600 |
| Ticket tự giải quyết | 492 (82%) |
| Ticket handoff | 108 (18%) |
| Thời gian tiết kiệm | 49.2 giờ (6 phút/ticket tự giải quyết) |

Kết quả này là mô phỏng dựa trên bộ eval nội bộ 200 ticket; cần thay bằng log pilot thật khi triển khai.

## Mô phỏng stranger test

Hai persona người đọc độc lập đọc One-Pager trong hai phút.

| Câu hỏi | Kết quả đọc | Câu hỏi lại |
|---|---|---|
| Bán gì, cho ai, tính tiền theo đơn vị nào? | Cả hai xác định: AI support agent cho SME thương mại điện tử, tính theo ticket giải quyết. | Không |
| Có lãi không? | Cả hai xác định Cost/Job trực tiếp $0.249 và Gross Margin trực tiếp 74.9%. | “Overhead có được tính chưa?” |
| Tiếp cận khách qua đâu, vì sao? | Cả hai xác định PLG qua landing page, widget chat và Zalo OA vì sales trực tiếp không khả thi. | “Tự cài trong bao lâu?” |

**Kết quả mô phỏng:** 2 câu hỏi lại (mục tiêu ≤3). Bản One-Pager tiếp theo cần làm rõ overhead $50/tháng và thời gian onboarding tự phục vụ.
