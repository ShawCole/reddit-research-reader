#!/usr/bin/env python3
"""reddit-research-reader — a read-only, personal-use Reddit research script.

Reads public posts and top comments from a small set of business-discussion
subreddits and writes a short local digest of recurring themes, for the
author's own market-research notes.

Explicitly out of scope (by design, and per Reddit's Responsible Builder
Policy / Data API Terms):
  - NO write actions of any kind: no posting, commenting, voting, messaging,
    flairing, or moderation.
  - NO data resale, licensing, or sharing; no ads targeting; no AI/ML training.
  - NO user identification, profiling, or matching to off-platform data.
    Usernames are never stored.
  - NO retention beyond the local digest file; raw API responses are discarded.
  - Low volume: a handful of listing reads per run, a few runs per day —
    far below the 100 QPM limit. PRAW's built-in rate limiting is left on.

Auth: script-type app credentials via environment variables (never hardcoded):
  REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USERNAME, REDDIT_PASSWORD
"""

import datetime
import os
import sys

import praw

SUBREDDITS = [
    "smallbusiness",
    "marketing",
    "Entrepreneur",
    "startups",
    "advertising",
]

POSTS_PER_SUBREDDIT = 15
COMMENTS_PER_POST = 3
DIGEST_DIR = os.path.expanduser("~/reddit-research-digests")


def make_client() -> praw.Reddit:
    required = ["REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET",
                "REDDIT_USERNAME", "REDDIT_PASSWORD"]
    missing = [k for k in required if not os.environ.get(k)]
    if missing:
        sys.exit(f"Missing env vars: {', '.join(missing)}")
    return praw.Reddit(
        client_id=os.environ["REDDIT_CLIENT_ID"],
        client_secret=os.environ["REDDIT_CLIENT_SECRET"],
        username=os.environ["REDDIT_USERNAME"],
        password=os.environ["REDDIT_PASSWORD"],
        user_agent=(
            "linux:reddit-research-reader:v0.1 "
            f"(by /u/{os.environ['REDDIT_USERNAME']}) read-only research"
        ),
    )


def collect(reddit: praw.Reddit) -> list[str]:
    """Read hot posts + a few top comments per subreddit. Titles and comment
    text only — no usernames, no permalink retention beyond the digest."""
    lines = []
    for name in SUBREDDITS:
        lines.append(f"\n## r/{name}")
        for post in reddit.subreddit(name).hot(limit=POSTS_PER_SUBREDDIT):
            if post.stickied:
                continue
            lines.append(f"- ({post.score}) {post.title}")
            post.comment_sort = "top"
            post.comments.replace_more(limit=0)
            for comment in post.comments[:COMMENTS_PER_POST]:
                body = " ".join(comment.body.split())
                if len(body) > 200:
                    body = body[:200] + "…"
                lines.append(f"    · {body}")
    return lines


def main() -> None:
    reddit = make_client()
    reddit.read_only = True  # belt-and-suspenders: refuse write scopes
    lines = collect(reddit)
    os.makedirs(DIGEST_DIR, exist_ok=True)
    today = datetime.date.today().isoformat()
    path = os.path.join(DIGEST_DIR, f"{today}.md")
    with open(path, "w") as f:
        f.write(f"# Reddit research digest — {today}\n")
        f.write("\n".join(lines) + "\n")
    print(f"Digest written: {path}")


if __name__ == "__main__":
    main()
