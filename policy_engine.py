import yaml, re

class PolicyEngine:
    def __init__(self, policy_path: str):
        with open(policy_path) as f:
            self.policy = yaml.safe_load(f)

    def check(self, content: str) -> dict:
        matched = []
        for rule in self.policy["rules"]:
            if re.search(rule["pattern"], content, re.IGNORECASE):
                matched.append(rule["name"])
                if rule["action"] == "block":
                    return {
                        "decision": "block",
                        "reason": f"Matched rule: {rule['name']}",
                        "matched_rules": matched,
                        "risk_score": 1.0
                    }
        return {
            "decision": "allow",
            "reason": None,
            "matched_rules": matched,
            "risk_score": round(len(matched) * 0.2, 2)
        }
