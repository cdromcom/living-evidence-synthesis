# Draft message to arXiv user support (not sent)

Send through the user support form at https://arxiv.org/support/general_help (the Terms of Use for arXiv APIs give this route for questions about limits and acceptable use). Fill in the three bracketed items first. Nothing in this draft was sent by Claude.

---

**Subject:** HTTP 403 from export.arxiv.org/api/query since 2026-12-01 — request to review

Hello,

Since the evening of 2026-12-01, every request I send to the arXiv API returns HTTP 403 Forbidden with an empty page. I would like to ask whether my address has been blocked, why, and how to have it reviewed.

**What I am doing.** I am an academic researcher running a living systematic review of experiments that benchmark AI-assisted research evaluation. It is non-commercial. I use the arXiv API only to retrieve titles, abstracts and metadata for screening. I plan about 11 search queries per run, sent one after another, once a week at most.

**What I did before the block.**
- On 2026-12-01 a script of mine sent one count query (about 3,900 hits) and then ten more count queries (`max_results=1`), with a pause of about 3.2 seconds between requests and a single connection at a time.
- The first 403 came at about 22:55 US Eastern time that evening. I am estimating that time from my own notes, not from server logs.
- All requests were GET requests to `https://export.arxiv.org/api/query`, for example `search_query=all:kappa&max_results=1`.
- My User-Agent was `LIVES-review-search/1.0 (research use)`. Since then I have added my email address to it, in the form `LIVES-review-search/1.0 (research use; mailto:[your email])`.

**What happened after.** Every request since then has returned 403, including the one-term query above. Over the following day I sent about ten to fifteen single requests while checking whether the block had lifted. While diagnosing, I also tried two VPN exits and then my home connection, and each returned 403. I have since stopped sending requests, because I understand that repeated requests after a 403 are treated as abuse. Pages on arxiv.org (for example an abstract page) load normally in my browser.

**My IP address** at the time of the most recent attempt: [your public IP address, for example from https://ipinfo.io/ip].

**What I am asking.**
1. Is my address blocked, and for what reason?
2. If I broke a rule, which one, so that I can fix my script?
3. How can I get the block reviewed or lifted?

I will keep to one request every 3 seconds on a single connection, and I will add the acknowledgement that your API page asks for ("Thank you to arXiv for use of its open access interoperability.") to my project website.

Thank you,
[your name]
[your institution and email]
