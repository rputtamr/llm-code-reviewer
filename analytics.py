import json
import os
from datetime import datetime

DATA_FILE = "data/analytics.json"

def log_review(repo, pr_number, issues):
    os.makedirs("data", exist_ok=True)

    record = {
        "repo": repo,
        "pr_number": pr_number,
        "issue_count": len(issues),
        "issues": issues,
        "timestamp": datetime.utcnow().isoformat()
    }

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
    else:
        data = []

    data.append(record)

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
