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

## Stranger test cần thực hiện

Đưa One-Pager cho hai bạn cùng lớp đọc trong hai phút, không giải thích trước. Ghi lại câu trả lời cho ba câu sau và số lần họ phải hỏi lại:

1. Bán gì, cho ai, tính tiền theo đơn vị nào?
2. Có lãi không; số nào chứng minh?
3. Tiếp cận khách qua đâu và vì sao?

Mục tiêu: người đọc hỏi lại không quá 3 câu. Người phụ trách: Chu Thị Yến Khanh. Hạn: 15/09/2026.
