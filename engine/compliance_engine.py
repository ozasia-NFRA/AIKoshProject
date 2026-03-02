def evaluate(document, rules):
    results = []
    text = document["text"].lower()
    numbers = document["numbers"]

    for rule in rules:
        rule_name = rule["rule"]
        status = "COMPLIANT"
        reason = "Condition satisfied"

        # ---- Structure / presence rules ----
        if "present" in rule_name.lower() or "disclosed" in rule_name.lower():
            keyword = rule_name.replace(" present", "").replace(" disclosed", "")
            if keyword.lower() not in text:
                status = "NON_COMPLIANT"
                reason = f"{keyword} not found in document"

        # ---- Arithmetic rule (real logic) ----
        if rule_name == "Assets = Liabilities + Equity":
            a = numbers.get("Total Assets")
            l = numbers.get("Total Liabilities")
            e = numbers.get("Equity")

            if a is None or l is None or e is None:
                status = "INSUFFICIENT_DATA"
                reason = "Missing numeric values"
            elif round(a, 2) != round(l + e, 2):
                status = "NON_COMPLIANT"
                reason = f"{a} != {l + e}"
            else:
                status = "COMPLIANT"
                reason = "Assets match Liabilities + Equity"

        results.append({
            "id": rule["id"],
            "framework": rule["framework"],
            "rule": rule_name,
            "status": status,
            "reason": reason
        })

    return results