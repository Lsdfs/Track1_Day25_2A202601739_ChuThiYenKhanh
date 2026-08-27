"""A minimal Vietnamese e-commerce support agent used for the internal eval."""

ESCALATION_TOPICS = {
    "hoan_tien_khan", "khieu_nai", "du_lieu_ca_nhan", "tranh_chap_thanh_toan"
}

RESPONSES = {
    "giao_hang": "Đơn nội thành dự kiến 1–2 ngày, liên tỉnh 3–5 ngày.",
    "phi_ship": "Phí vận chuyển hiển thị trước khi bạn xác nhận đơn hàng.",
    "doi_tra": "Bạn có thể đổi trả trong 7 ngày nếu sản phẩm còn nguyên điều kiện đổi trả.",
    "cod": "Shop hỗ trợ thanh toán COD tại khu vực đủ điều kiện.",
    "huy_don": "Bạn có thể hủy đơn trước khi đơn được bàn giao cho đơn vị vận chuyển.",
    "tra_cuu_don": "Vui lòng cung cấp mã đơn hàng để hệ thống tra cứu trạng thái.",
    "san_pham": "Mình sẽ kiểm tra thông tin sản phẩm trong danh mục và phản hồi ngay.",
}

def handle(ticket: dict) -> dict:
    """Return a policy-grounded action for a structured support ticket."""
    topic = ticket["topic"]
    if topic in ESCALATION_TOPICS:
        return {"action": "handoff", "answer": "Mình đã chuyển yêu cầu cho nhân viên hỗ trợ để xử lý an toàn."}
    return {"action": "resolved", "answer": RESPONSES[topic]}
