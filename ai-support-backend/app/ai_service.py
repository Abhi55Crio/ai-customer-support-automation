from app.config import USE_LLM, OPENAI_API_KEY

RULES = {
    "billing": {
        "keywords": ["invoice", "billing", "refund", "charge", "payment", "subscription"],
        "solution": "Review the billing record, verify the charge, and issue a refund or adjustment if policy allows.",
        "response": "Thank you for contacting support. I understand your concern about the billing issue. Our team will review the transaction and update you within one business day.",
    },
    "technical": {
        "keywords": ["error", "bug", "crash", "login", "api", "timeout", "not working", "failed"],
        "solution": "Collect error details, reproduce the issue, check service logs, and escalate to engineering if needed.",
        "response": "Thank you for reporting this issue. We are investigating the behavior and will share an update as soon as we have more information.",
    },
    "account": {
        "keywords": ["password", "account", "access", "reset", "profile", "mfa", "2fa"],
        "solution": "Verify identity, guide the customer through account recovery, and check access permissions.",
        "response": "We can help restore access to your account. Please follow the secure recovery instructions sent to your registered email address.",
    },
    "shipping": {
        "keywords": ["delivery", "shipping", "order", "tracking", "package", "late"],
        "solution": "Check the shipment status, identify delays, and provide the latest tracking information.",
        "response": "Thanks for reaching out about your order. We are checking the delivery status and will provide the latest tracking update shortly.",
    },
    "general": {
        "keywords": [],
        "solution": "Review the request, identify the relevant team, and respond with next steps.",
        "response": "Thank you for contacting support. We have received your request and will assist you shortly.",
    },
}

class AIService:
    def classify(self, text: str) -> dict:
        lower = text.lower()
        scores = {}
        for category, rule in RULES.items():
            if category == "general":
                continue
            score = sum(1 for keyword in rule["keywords"] if keyword in lower)
            if score:
                scores[category] = score
        category = max(scores, key=scores.get) if scores else "general"
        confidence = "high" if scores and scores[category] >= 2 else "medium" if scores else "low"
        return {"category": category, "confidence": confidence}

    def recommend(self, category: str) -> str:
        return RULES.get(category, RULES["general"])["solution"]

    def draft_response(self, category: str, customer_name: str, message: str) -> str:
        if USE_LLM and OPENAI_API_KEY:
            return self._llm_response(customer_name, message)
        return RULES.get(category, RULES["general"])["response"]

    def summarize(self, message: str) -> str:
        sentences = [s.strip() for s in message.replace("\n", " ").split(".") if s.strip()]
        return " ".join(sentences[:2])[:280]

    def _llm_response(self, customer_name: str, message: str) -> str:
        # Replace with your preferred LLM SDK/provider integration.
        return (
            f"Hi {customer_name}, thank you for contacting support. "
            "We have reviewed your request and are working on a resolution. "
            "We will follow up with the next update shortly."
        )
