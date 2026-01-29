from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import json

app = FastAPI()

DATA_FILE = "data/analytics.json"

def load_data():
    try:
        with open(DATA_FILE) as f:
            return json.load(f)
    except:
        return []

@app.get("/")
def home():
    return {"message": "Go to /dashboard"}


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    data = load_data()

    total_prs = len(data)
    total_issues = sum(d["issue_count"] for d in data)

    # Issue frequency
    issue_freq = {}
    timeline = []

    for d in data:
        timeline.append(d["issue_count"])
        for issue in d["issues"]:
            issue_freq[issue] = issue_freq.get(issue, 0) + 1

    issue_labels = list(issue_freq.keys())
    issue_values = list(issue_freq.values())

    rows = ""
for d in data:
    rows += f"""
    <tr>
        <td>{d['repo']}</td>
        <td>{d['pr_number']}</td>
        <td>{d['issue_count']}</td>
        <td>{d['timestamp']}</td>
    </tr>
    """


    html = f"""
    <html>
    <head>
        <title>PR Analytics Dashboard</title>
        <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
        <style>
            body {{ font-family: Arial; padding: 40px; background: #f8f9fa; }}
            h1 {{ margin-bottom: 30px; }}
            .card {{ background: white; padding: 20px; margin-bottom: 30px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
            canvas {{ max-width: 600px; }}
        </style>
    </head>

    <div class="card">
    <h2> PR Review History</h2>
    <table border="1" cellpadding="8" cellspacing="0">
        <tr>
            <th>Repository</th>
            <th>PR Number</th>
            <th>Issues Found</th>
            <th>Reviewed At</th>
        </tr>
        {rows}
    </table>
</div>


    <body>
        <h1> PR Analytics Dashboard</h1>

        <div class="card">
            <h2>Total PRs Reviewed</h2>
            <p>{total_prs}</p>
        </div>

        <div class="card">
            <h2>Total Issues Detected</h2>
            <p>{total_issues}</p>
        </div>

        <div class="card">
            <h2>Most Common Issues</h2>
            <canvas id="issueChart"></canvas>
        </div>

        <div class="card">
            <h2>Issues Over Time</h2>
            <canvas id="timelineChart"></canvas>
        </div>

        <script>
            const issueCtx = document.getElementById('issueChart');
            new Chart(issueCtx, {{
                type: 'bar',
                data: {{
                    labels: {issue_labels},
                    datasets: [{{
                        label: 'Issue Count',
                        data: {issue_values},
                    }}]
                }}
            }});

            const timelineCtx = document.getElementById('timelineChart');
            new Chart(timelineCtx, {{
                type: 'line',
                data: {{
                    labels: {list(range(1, len(timeline)+1))},
                    datasets: [{{
                        label: 'Issues per PR',
                        data: {timeline},
                        tension: 0.3
                    }}]
                }}
            }});
        </script>
    </body>
    </html>
    """
    return html
