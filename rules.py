import re

def check_code_smells(code):
    issues = []

    # Security risks
    if "eval(" in code:
        issues.append("Use of eval() is a security risk.")

    if "exec(" in code:
        issues.append("Use of exec() is a security risk.")

    # Hardcoded secrets (very common!)
    secret_patterns = [
        r"AKIA[0-9A-Z]{16}",              # AWS key
        r"secret\s*=\s*['\"].+['\"]",
        r"password\s*=\s*['\"].+['\"]",
        r"api_key\s*=\s*['\"].+['\"]"
    ]

    for pattern in secret_patterns:
        if re.search(pattern, code):
            issues.append("Possible hardcoded secret detected.")

    # Performance smell
    if "for" in code and "for" in code.split("for", 1)[1]:
        issues.append("Nested loop detected — possible O(n²) performance issue.")

    # Exception handling smell
    if "except:" in code:
        issues.append("Bare except detected — should catch specific exceptions.")

    return issues
