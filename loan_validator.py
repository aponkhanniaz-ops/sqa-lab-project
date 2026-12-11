"""Banking Loan Application System - input validator (Lab 02)."""

RULES = {
    "age":          (21, 60,        "Age must be between 21 and 60 years"),
    "income":       (20000, 200000, "Monthly income must be between 20,000 and 200,000 BDT"),
    "credit_score": (300, 850,      "Credit score must be between 300 and 850"),
    "loan_amount":  (50000, 5000000,"Loan amount must be between 50,000 and 5,000,000 BDT"),
}

def validate_application(age, income, credit_score, loan_amount):
    values = {"age": age, "income": income,
              "credit_score": credit_score, "loan_amount": loan_amount}
    for field, (lo, hi, msg) in RULES.items():
        v = values[field]
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return f"Rejected - Invalid {field.replace('_', ' ')} (non-numeric)"
        if v < lo or v > hi:
            return f"Rejected - {msg}"
    return "Accepted"
