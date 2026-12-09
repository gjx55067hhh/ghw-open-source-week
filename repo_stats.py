"""Fetch public GitHub repository stats using the GitHub REST API.

Built for Global Hack Week: Open Source Week - hacks the public GitHub REST API.

Usage:
    python repo_stats.py octocat/Hello-World
    python repo_stats.py gjx55067hhh/ghw-open-source-week
"""

import json
import sys
import urllib.request

API_ROOT = "https://api.github.com"


def fetch_repo_stats(repo_full_name):
    """Return the JSON stats GitHub publishes for a public repository."""
    url = "%s/repos/%s" % (API_ROOT, repo_full_name)
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "ghw-open-source-week",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "octocat/Hello-World"
    stats = fetch_repo_stats(repo)
    license_info = stats.get("license") or {}
    print("Repository : %s" % stats.get("full_name"))
    print("Description: %s" % stats.get("description"))
    print("Stars      : %s" % stats.get("stargazers_count"))
    print("Forks      : %s" % stats.get("forks_count"))
    print("Open issues: %s" % stats.get("open_issues_count"))
    print("Language   : %s" % stats.get("language"))
    print("License    : %s" % license_info.get("spdx_id"))
    print("Updated at : %s" % stats.get("updated_at"))


if __name__ == "__main__":
    main()
