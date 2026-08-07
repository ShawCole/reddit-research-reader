# reddit-research-reader

A **read-only**, personal-use Reddit research script. It reads public posts and
top comments from a small set of business-discussion subreddits (e.g.
r/smallbusiness, r/marketing, r/Entrepreneur) a few times per day and writes a
short local digest of recurring themes for the author's own market-research
notes.

## What it does

- Reads hot-post listings + up to 3 top comments per post from ~5 public
  subreddits, via [PRAW](https://praw.readthedocs.io/) with its default rate
  limiting enabled (`read_only = True` is set explicitly).
- Writes one local Markdown digest file per day. That's it.

## What it deliberately does NOT do

Per Reddit's [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy)
and Data API Terms:

- **No write actions** — never posts, comments, votes, messages, or moderates.
- **No commercialization** — data is never sold, licensed, shared, used for
  ads targeting, or used to train AI/ML models.
- **No user profiling** — usernames are never stored; no attempt to identify,
  re-identify, or match Redditors to any off-platform data.
- **No bulk retention** — raw API responses are discarded; only the short
  thematic digest is kept locally.
- **Low volume** — a handful of listing reads per run, a few runs per day;
  far below the 100 queries/minute limit.

## Setup

```bash
pip install praw
export REDDIT_CLIENT_ID=...      # from your script-type app
export REDDIT_CLIENT_SECRET=...
export REDDIT_USERNAME=...
export REDDIT_PASSWORD=...
python3 reader.py
```

## License

MIT — see script header. Personal-use research tool; not a product.
