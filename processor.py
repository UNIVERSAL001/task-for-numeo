from models import Order, RefundRequest, RefundNotFound, UnhandledEmail
from utils import extract_order_id, assess_importance, simple_rag_answer, send_email_stub

def process_incoming(db, gmail_account, incoming: dict):
    subject = incoming.get("subject") or ""
    body = incoming.get("body") or ""
    from_email = incoming.get("from") or "unknown@example.com"
    text = (subject + "\n" + body).lower()

    # Oddiy kategoriya aniqlash
    category = "other"
    if any(word in text for word in ["refund", "money back", "return"]):
        category = "refund"
    elif "?" in text or text.startswith(("how", "what", "where", "when")):
        category = "question"

    if category == "question":
        answer = simple_rag_answer(body)
        if answer:
            send_email_stub(from_email, f"Re: {subject}", answer)
        else:
            ue = UnhandledEmail(user_email=from_email, subject=subject, body=body, importance="high")
            db.add(ue); db.commit()

    elif category == "refund":
        order_id = extract_order_id(body)
        if not order_id:
            send_email_stub(from_email, f"Re: {subject}", "Iltimos, order ID yuboring (masalan: ORD1234).")
            ue = UnhandledEmail(user_email=from_email, subject=subject, body=body, importance=assess_importance(body))
            db.add(ue); db.commit()
            return
        order = db.query(Order).filter(Order.order_id == order_id).first()
        if order:
            rr = RefundRequest(order_id=order_id, user_email=from_email)
            db.add(rr); db.commit()
            send_email_stub(from_email, f"Re: {subject}", f"Order {order_id} refund qabul qilindi. 3 kun ichida qayta ishlanadi.")
        else:
            send_email_stub(from_email, f"Re: {subject}", f"Order ID {order_id} topilmadi.")
            rnf = RefundNotFound(user_email=from_email, provided_order_id=order_id, raw_message=body)
            db.add(rnf); db.commit()

    else:
        imp = assess_importance(body)
        ue = UnhandledEmail(user_email=from_email, subject=subject, body=body, importance=imp)
        db.add(ue); db.commit()
