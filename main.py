from github import get_pr_files
from rules import check_code_smells
from llm import explain_issue

OWNER = "octocat"
REPO = "Hello-World"
PR_NUMBER = 1

files = get_pr_files(OWNER, REPO, PR_NUMBER)

for f in files:
    patch = f.get("patch", "")
    if not patch:
        continue

    issues = check_code_smells(patch)

    if not issues:
        continue

    print(f"\n📄 Review for {f['filename']}:")

    for issue in issues:
        explanation = explain_issue(patch, issue)
        print("\n🔍 Issue:", issue)
        print("💬 Review Comment:")
        print(explanation)
