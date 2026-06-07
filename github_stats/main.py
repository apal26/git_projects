import os
import requests
import time
from datetime import datetime
import matplotlib.pyplot as plt  # pyplot: stateful plotting API (figures, axes, plot/show/save)
import matplotlib.dates as mdates  # helpers for formatting date/times on the x-axis

# Set it in your terminal: export GITHUB_TOKEN="your_token_here"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
REPO_OWNER = "llvm"
REPO_NAME = "circt"

# 2. Setup reusable request headers
headers = {
    "Accept": "/vnd.gitapplicationhub+json",
    "X-GitHub-Api-Version": "2022-11-28",
}
if GITHUB_TOKEN:
    headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

def get_repo_overview():
    """Fetches high-level stats like stars, forks, and language."""
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        print(f"--- Overview for {REPO_OWNER}/{REPO_NAME} ---")
        print(f"Stars: {data.get('stargazers_count')}")
        print(f"Forks: {data.get('forks_count')}")
        print(f"Open Issues: {data.get('open_issues_count')}")
        print(f"Primary Language: {data.get('language')}\n")
    else:
        print(f"Failed to fetch overview. Status code: {response.status_code}")

def get_commit_activity():
    """Fetches weekly commit volumes for the past year."""
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/stats/commit_activity"
    
    # GitHub computes stats on-demand, which might return a 202 (Accepted) initially
    # using exponential backoff to wait for the stats to be ready
    cnt = 5
    for attempt in range(10):
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            activity = response.json()
            # Return the weekly activity list (each item has 'week' and 'total')
            return activity
        elif response.status_code == 202:
            print(f"GitHub is compiling stats. Retrying in {cnt} seconds...")
            time.sleep(cnt)
            cnt = cnt * 2
        else:
            print(f"Failed to fetch commit stats. Status: {response.status_code}")
            return None


def plot_w_total(activity, title=None, output=None):
    """Plot w['total'] values from a commit-activity list.

    Parameters
    - activity: list of dicts, each with keys including 'week' (unix timestamp) and 'total'
    - title: optional plot title
    - output: if provided, save the plot to this filename instead of showing it
    """
    if not activity:
        print("No activity data to plot.")
        return

    # Extract x (datetime) and y (total) values
    xs = []
    ys = []
    for item in activity:
        # item may have 'week' timestamp (seconds since epoch) and 'total'
        week_ts = item.get('week')
        if week_ts is not None:
            xs.append(datetime.fromtimestamp(week_ts))
        else:
            xs.append(None)
        ys.append(item.get('total', 0))

    # If no explicit datetimes, use indices
    if all(x is None for x in xs):
        xs = list(range(len(ys)))

    plt.figure(figsize=(10, 4))  # create a new figure with specified width/height in inches
    plt.plot(xs, ys, marker='o', linestyle='-')  # plot x vs y with circle markers and solid line
    plt.fill_between(xs, ys, alpha=0.2)  # shade the area under the curve for visual emphasis
    plt.title(title or f"Commits per week for {REPO_OWNER}/{REPO_NAME}")  # set the plot title
    plt.xlabel("Week")  # label for the x-axis
    plt.ylabel("Commits (w['total'])")  # label for the y-axis
    plt.grid(True)  # enable a grid to make reading values easier

    # If x values are datetimes, format them nicely
    if isinstance(xs[0], datetime):
        ax = plt.gca()  # get the current Axes instance on the current figure
        ax.xaxis.set_major_locator(mdates.AutoDateLocator())  # choose sensible tick locations for dates
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))  # format tick labels as 'YYYY-MM-DD'
        plt.gcf().autofmt_xdate()  # auto-rotate date labels to prevent overlap for readability

    if output:
        plt.savefig(output, bbox_inches='tight')  # save the current figure to a file, trimming extra whitespace
        print(f"Saved plot to {output}")
    else:
        plt.show()  # display the figure interactively (blocks until closed in many environments)

    plt.close()  # close the figure to free memory (important when creating many plots)

if __name__ == "__main__":
    get_repo_overview()
    activity = get_commit_activity()
    if activity:
        # Save plot to a file to avoid requiring an interactive display
        plot_w_total(activity, output="commits.png")
    else:
        print("No commit activity available to plot.")
