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

TOPIC_KEYWORDS = {
    "giao_hang": "giao hàng", "phi_ship": "phí ship", "doi_tra": "đổi trả",
    "cod": "COD", "huy_don": "hủy đơn", "tra_cuu_don": "tra cứu đơn",
    "san_pham": "sản phẩm", "hoan_tien_khan": "hoàn tiền khẩn",
    "khieu_nai": "khiếu nại", "du_lieu_ca_nhan": "dữ liệu cá nhân",
    "tranh_chap_thanh_toan": "tranh chấp thanh toán",
}

def handle(message: str) -> dict:
    """Route a natural-language support question using the documented policy map."""
    topic = next((name for name, keyword in TOPIC_KEYWORDS.items() if keyword.lower() in message.lower()), None)
    if topic is None:
        return {"action": "handoff", "answer": "Mình đã chuyển yêu cầu cho nhân viên hỗ trợ để xử lý an toàn."}
    if topic in ESCALATION_TOPICS:
        return {"action": "handoff", "answer": "Mình đã chuyển yêu cầu cho nhân viên hỗ trợ để xử lý an toàn."}
    return {"action": "resolved", "answer": RESPONSES[topic]}
