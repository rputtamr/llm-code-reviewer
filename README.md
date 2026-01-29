# LLM-Powered Code Review & PR Analytics Platform

An automated system that uses Large Language Models to review GitHub pull requests, generate intelligent feedback, and visualize development analytics through an interactive dashboard.

---

## Overview

This project automates the code review process by combining GitHub's API with LLM intelligence. It analyzes pull request diffs, applies customizable review rules, generates semantic embeddings for code understanding, and presents insights through a FastAPI-powered dashboard.

---

## Features

**Automated Code Reviews**
- Analyzes PR diffs using LLM APIs
- Provides feedback on code quality, best practices, and potential bugs
- Applies configurable review rules and standards

**Semantic Code Analysis**
- Generates embeddings for code similarity detection
- Enables intelligent pattern matching across codebases

**PR Analytics Dashboard**
- Visualizes pull request activity and trends
- Tracks review history and team velocity
- Interactive FastAPI-based web interface

**GitHub Integration**
- Fetches PR metadata, diffs, and comments via REST API
- Supports repository-level and organization-level analysis

**Secure Configuration**
- Environment-based secrets management
- No credentials committed to version control

---

## Tech Stack

| Category | Technologies |
|----------|-------------|
| Language | Python |
| Backend Framework | FastAPI |
| APIs | GitHub REST API, OpenAI API |
| AI/ML | LLM integration, Embeddings |
| Frontend | HTML, JavaScript, Chart.js |
| Configuration | Environment variables, dotenv |

---

## Project Structure

```
llm-code-reviewer/
├── main.py           # Application entry point
├── dashboard.py      # FastAPI routes and dashboard logic
├── llm.py            # LLM integration for code analysis
├── github.py         # GitHub API client
├── analytics.py      # PR metrics and data aggregation
├── embeddings.py     # Semantic code embeddings
├── rules.py          # Configurable review rules engine
├── requirements.txt  # Python dependencies
└── __pycache__/      # Compiled Python files
```

---

## Setup & Installation

**1. Clone the Repository**
```bash
git clone https://github.com/rputtamr/llm-code-reviewer.git
cd llm-code-reviewer
```

**2. Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows
```

**3. Install Dependencies**
```bash
pip install -r requirements.txt
```

**4. Configure Environment Variables**

Create a `.env` file in the project root:
```
GITHUB_TOKEN=your_github_personal_access_token
OPENAI_API_KEY=your_openai_api_key
```

**5. Run the Application**
```bash
uvicorn dashboard:app --reload
```

Open your browser to `http://127.0.0.1:8000`

---

## What I Learned

Building this project provided hands-on experience with several important areas of modern software development:

**LLM Integration & Prompt Engineering**
- Learned to design effective prompts that produce consistent, actionable code review feedback
- Understood token limits, context windows, and how to structure code diffs for optimal LLM analysis
- Gained experience handling API rate limits and error responses gracefully

**API Design & Integration**
- Built a clean abstraction layer for GitHub's REST API
- Implemented proper authentication, pagination, and error handling for third-party APIs
- Learned to design internal APIs that are modular and testable

**Embeddings & Semantic Search**
- Explored how vector embeddings can represent code semantically
- Understood the tradeoffs between different embedding models for code analysis
- Implemented similarity search for detecting related code patterns

**Backend Architecture with FastAPI**
- Structured a Python application with clear separation of concerns
- Built async endpoints for responsive dashboard performance
- Implemented proper dependency injection and configuration management

**DevOps & Security Practices**
- Managed secrets securely using environment variables
- Configured `.gitignore` to prevent credential leaks
- Understood the importance of GitHub's push protection for API keys

**Data Visualization**
- Transformed raw PR data into meaningful metrics
- Built interactive charts that communicate development trends clearly

---

## How This Benefits Companies

This project addresses real pain points in software development workflows and demonstrates skills directly applicable to enterprise environments:

**Reduces Code Review Bottlenecks**
- Manual code reviews are time-consuming and can delay deployments
- Automated pre-screening catches common issues before human reviewers get involved
- Teams can focus their review time on architecture and business logic rather than style issues

**Improves Code Quality at Scale**
- Enforces consistent standards across large teams and repositories
- New developers receive immediate feedback aligned with team practices
- Reduces bugs that slip through to production, lowering incident response costs

**Provides Engineering Visibility**
- Dashboards give engineering managers insight into PR velocity and review patterns
- Identifies bottlenecks in the development process
- Supports data-driven decisions about team capacity and process improvements

**Accelerates Developer Onboarding**
- New hires learn codebase conventions through automated feedback
- Reduces the burden on senior engineers for basic code review
- Creates a consistent learning experience regardless of reviewer availability

**Cost Efficiency**
- LLM-based reviews cost significantly less than senior engineer time
- Reduces time-to-merge for straightforward changes
- Scales horizontally without hiring additional reviewers

**Applicable to Real Enterprise Use Cases**
- Similar patterns are used by companies like GitHub (Copilot), Sourcegraph, and CodeClimate
- Skills transfer directly to roles involving developer tooling, DevOps automation, and platform engineering

---

## Future Improvements

- Dockerized deployment for easy self-hosting
- OAuth-based GitHub authentication for multi-user support
- Webhook integration for real-time PR analysis
- Support for multiple repositories and organizations
- Advanced metrics: review latency, code churn, reviewer workload distribution
- Integration with Slack/Teams for review notifications
- Fine-tuned models for company-specific coding standards

---

## Security Notes

- API keys are never committed to version control
- GitHub Push Protection is enabled on the repository
- All secrets are managed via environment variables
- The `.env` file is excluded via `.gitignore`

---

## License

MIT License - feel free to use this project as a foundation for your own tools.

---

## Contact

**Repo Owner:** [rputtamr](https://github.com/rputtamr)

Questions, feedback, or collaboration ideas? Open an issue or reach out directly.
