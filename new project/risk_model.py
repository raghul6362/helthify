# risk_model.py

def predict_risk(age, bp_level, disease, tablet):
    
    risk_score = 0

    # Age risk
    if age > 60:
        risk_score += 2

    # BP risk
    if bp_level.lower() == "high":
        risk_score += 2

    # Disease based risk
    if disease.lower() in ["heart disease", "kidney disease"]:
        risk_score += 3

    # Tablet risk logic
    if tablet.lower() in ["ibuprofen", "diclofenac"] and bp_level.lower() == "high":
        risk_score += 3

    # Risk Decision
    if risk_score >= 6:
        return "HIGH RISK ❌ Avoid this tablet. Consult doctor immediately."
    elif risk_score >= 3:
        return "MODERATE RISK ⚠ Take only under medical supervision."
    else:
        return "LOW RISK ✅ Generally safe."