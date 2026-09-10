import json
import random
import subprocess
from datetime import datetime, timedelta

# Variables for configuration
START_DATE = "2019-01-01"  # Start date (format: YYYY-MM-DD)
END_DATE = "2019-06-30"    # End date (format: YYYY-MM-DD)
MAX_COMMITS_PER_DAY = 6    # Max commits per day
MIN_COMMITS_PER_DAY = 0    # Min commits per day
FILE_PATH = "./data.json"  # JSON file to store commit data
TXT_FILE_PATH = "./commit_dates.txt"  # Text file to store commit dates

# Convert start and end date to datetime objects
start_date = datetime.strptime(START_DATE, "%Y-%m-%d")
end_date = datetime.strptime(END_DATE, "%Y-%m-%d")

# Realistic commit message templates
COMMIT_MESSAGES = [
    # Feature additions
    "feat: add user authentication flow",
    "feat: implement chat history persistence",
    "feat: add support for multiple languages",
    "feat: integrate OpenAI API for responses",
    "feat: add conversation context tracking",
    "feat: implement session management",
    "feat: add user feedback collection",
    "feat: create admin dashboard",
    "feat: add real-time chat updates",
    "feat: implement message queuing system",
    
    # Bug fixes
    "fix: resolve memory leak in chat handler",
    "fix: correct timezone handling in timestamps",
    "fix: handle empty user input gracefully",
    "fix: resolve connection timeout issues",
    "fix: correct API rate limiting logic",
    "fix: fix encoding issue with special characters",
    "fix: resolve database connection pool exhaustion",
    "fix: correct error handling in message processing",
    "fix: fix UI rendering issue on mobile",
    "fix: resolve duplicate message sending",
    
    # Refactoring
    "refactor: improve code structure and organization",
    "refactor: optimize database queries",
    "refactor: clean up unused imports and code",
    "refactor: improve error handling patterns",
    "refactor: restructure API endpoints",
    "refactor: optimize response time",
    "refactor: improve code readability",
    "refactor: extract common utilities",
    "refactor: simplify authentication logic",
    "refactor: improve logging system",
    
    # Documentation
    "docs: update README with setup instructions",
    "docs: add API documentation",
    "docs: update code comments",
    "docs: add deployment guide",
    "docs: improve inline documentation",
    "docs: update changelog",
    "docs: add troubleshooting section",
    "docs: update configuration examples",
    
    # Testing
    "test: add unit tests for chat handler",
    "test: add integration tests",
    "test: improve test coverage",
    "test: add edge case tests",
    "test: fix flaky tests",
    
    # Configuration and dependencies
    "chore: update dependencies",
    "chore: update requirements.txt",
    "chore: configure environment variables",
    "chore: update gitignore",
    "chore: add pre-commit hooks",
    "chore: update project structure",
    "chore: configure CI/CD pipeline",
    
    # UI/UX improvements
    "style: improve UI responsiveness",
    "style: update color scheme",
    "style: improve mobile layout",
    "style: add loading indicators",
    "style: improve accessibility",
    
    # Performance
    "perf: optimize database indexing",
    "perf: reduce API response time",
    "perf: implement caching layer",
    "perf: optimize frontend bundle size",
    
    # Security
    "security: add input validation",
    "security: implement rate limiting",
    "security: update authentication tokens",
    "security: fix XSS vulnerability",
    
    # General updates
    "update: improve error messages",
    "update: enhance user experience",
    "update: modify configuration settings",
    "update: adjust timeout values",
    "update: improve logging",
    "update: change default settings",
]

def generate_commit_message():
    """Generate a random realistic commit message"""
    return random.choice(COMMIT_MESSAGES)

def make_commit(n):
    if n == 0:
        subprocess.run(["git", "push"])
        return

    # Randomly pick a commit date within the specified range
    days_range = (end_date - start_date).days
    random_days_offset = random.randint(0, days_range)
    commit_date = start_date + timedelta(days=random_days_offset)

    # Randomly decide how many commits to make on this day
    commits_today = random.randint(MIN_COMMITS_PER_DAY, MAX_COMMITS_PER_DAY)

    for _ in range(commits_today):
        date_str = commit_date.isoformat()
        commit_message = generate_commit_message()

        data = {"date": date_str}
        print(f"{date_str}: {commit_message}")

        # Write commit date to JSON file
        with open(FILE_PATH, "w") as f:
            json.dump(data, f)

        # Write commit date to text file
        with open(TXT_FILE_PATH, "a") as f_txt:
            f_txt.write(f"{date_str}: {commit_message}\n")

        # Add and commit to Git with realistic message
        subprocess.run(["git", "add", FILE_PATH])
        subprocess.run(["git", "commit", "--date", date_str, "-m", commit_message])

    make_commit(n - 1)

# Start making commits
make_commit(80)