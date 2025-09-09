import re

# Oddiy regex orqali Order ID topish
ORDER_ID_REGEX = re.compile(r"\bORD[-_ ]?[0-9]{3,}\b", re.IGNORECASE)

def extract_order_id(text: str):
    if not text:
        return None
    m = ORDER_ID_REGEX.search(text)
    return m.group(0).strip() if m else None

def assess_importance(text: str):
    t = (text or "").lower()
    if any(x in t for x in ["urgent", "asap", "immediately"]):
        return "high"
    if "please" in t or "kindly" in t:
        return "medium"
    return "low"

# Mini knowledge base
KB = [
    {"title": "Shipping time", "content": "Our shipping time is 3-5 business days."},
    {"title": "Refund policy", "content": "Refunds processed within 3 business days after approval."},
    {"title": "Payment methods", "content": "We accept cards, PayPal and bank transfer."},
]

def simple_rag_answer(question: str):
    q = (question or "").lower()
    found = []
    for doc in KB:
        if q in doc["content"].lower():
            found.append(doc)
    if not found:
        return None
    texts = [f"{d['title']}: {d['content']}" for d in found]
    return "Men quyidagilarni topdim:\n\n" + "\n\n".join(texts)

# Email yuborish (dummy)
def send_email_stub(to_email: str, subject: str, body: str):
    print("=== SEND EMAIL ===")
    print("To:", to_email)
    print("Subject:", subject)
    print("Body:", body)
    print("==================")
