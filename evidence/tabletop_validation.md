# Mô phỏng kiểm chứng stakeholder

Ngày: 27/08/2026  
Mục đích: kiểm tra giả thuyết sản phẩm, kênh và One-Pager trước khi tiếp cận thật. Đây là mô phỏng, không phải bằng chứng khách hàng hay partner thật.

## Mô phỏng merchant

| Persona | Bối cảnh | Phản hồi về đề xuất | Băn khoăn | Điều chỉnh sản phẩm |
|---|---|---|---|---|
| Chủ shop thời trang | 120 ticket/tuần; Zalo OA đông lúc 20:00–22:00 | Muốn phản hồi nhanh về giao hàng và đổi trả | Không muốn bot tự duyệt hoàn tiền | Chuyển yêu cầu hoàn tiền sang người thật; thêm guardrail rõ ràng |
| Quản lý vận hành shop mỹ phẩm | 180 ticket/tuần; nhiều câu hỏi COD | Cần tra cứu đơn hàng và một inbox thống nhất | Nhân viên phải thấy ngay ticket được chuyển tiếp | Thêm handoff qua Zalo OA/Haravan và tóm tắt hội thoại |
| Founder shop đồ gia dụng | 90 ticket/tuần; 2 nhân viên CSKH | Chỉ trả tiền khi ticket được giải quyết | Cần giới hạn chi tiêu | Tính phí theo ticket giải quyết ($0.99) và đặt cảnh báo/giới hạn tháng |

## Mô phỏng partner: Haravan

**Góc nhìn partner:** cần tăng giá trị cho merchant nhưng không muốn tăng gánh nặng triển khai hay hỗ trợ.  
**Đề xuất được kiểm tra:** AI agent dựng sẵn cho giao hàng, đổi trả, COD và tra cứu đơn; partner nhận playbook onboarding merchant có thể lặp lại và dashboard theo dõi ticket.  
**Trạng thái:** Haravan — chưa liên hệ; outreach dự kiến 15/09/2026.  
**Việc cần làm trước outreach:** chuẩn bị brief pilot 3 merchant và điều khoản xử lý dữ liệu.

## Mô phỏng stranger test

Hai persona người đọc độc lập đọc One-Pager trong hai phút.

| Câu hỏi | Kết quả đọc | Câu hỏi lại |
|---|---|---|
| Bán gì, cho ai, tính tiền theo đơn vị nào? | Cả hai xác định: AI support agent cho SME thương mại điện tử, tính theo ticket giải quyết. | Không |
| Có lãi không? | Cả hai xác định Cost/Job trực tiếp $0.249 và Gross Margin trực tiếp 74.9%. | “Overhead có được tính chưa?” |
| Tiếp cận khách qua đâu, vì sao? | Cả hai xác định Partner-Led qua Haravan vì CAC của sales trực tiếp không khả thi. | “Haravan đã đồng ý chưa?” |

**Kết quả mô phỏng:** 2 câu hỏi lại (mục tiêu ≤3). Bản One-Pager tiếp theo cần làm rõ overhead $50/tháng và trạng thái partner chưa xác nhận.
