# OAuth Navigator

**Live demo:** https://oauth-navigator-apm.attentiveloon10.chatgpt.site
A focused APM Integrations take-home prototype. It helps agent builders decide whether to create a custom provider OAuth app, understand testing vs production, and plan the launch.

## Run locally
Requirements: Python 3.10+, Node 20+ (Node supplies the shared retrieval agent).
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000. No service credentials are required. The local Flask version is a developer demo; do not expose it directly to the internet. Hosted Sites requires a Cloudflare Worker rather than a Python server, so the deployment uses the same HTML, JSON and retrieval agent via a Worker.

## Build/test hosted version
```bash
python scripts/build.py
node --test test.mjs
```
Build emits dist/server/index.js. Deploy as an ES module Worker with the supplied hosting manifest.

## Product decisions
- Three guides rather than 100: GitHub illustrates personal authorization vs organization policy; Slack illustrates distribution, pilot requirements and review queue; Gmail illustrates risk-based scope review and assessments.
- First show launch path, hands-on effort, and approval waiting separately. Estimates are editorial planning ranges unless explicitly attributed to provider documentation.
- Managed OAuth can avoid custom registration; check the integration platform's directory before starting. The guide does not assert current managed support for any individual app.
- Evidence is visible on each guide, along with agent/human ownership, blockers, and the limit of verification.
- Checklists save only in browser storage. Share curated guides by URL fragment; live guides use a URL-encoded snapshot and Markdown download, without a database. Very long links may be truncated by messaging tools; use the download instead.
- No OAuth credentials are collected. No process contacts providers or submits apps for users.
- Live generation is a bounded retrieval/extraction agent, not an LLM and not a comprehensive web-search engine. It tries public HTTPS documentation paths and follows relevant links within the supplied domain. Name-only input guesses a .com domain and checks common developer documentation routes; it requires identity confirmation. An exact official docs URL is recommended for an unfamiliar app. No evidence means unknown, not invented claims. JS-only pages, blocked hosts, redirects outside the provider domain, or unsupported domains may yield no evidence. No provider approval SLA is inferred from excerpts. It cannot solve CAPTCHAs or logged-in setup screens.

## Evidence and setup attempts
Independent research agents checked official documentation on 4 Dec 2026. See src/guides.json for sources and linked steps. 
- GitHub: registration URL attempted via web retrieval, inaccessible. No account registration or token test. Current docs say up to 10 callback URLs and expiring user tokens by default; do not rely on old single-redirect guides.
- Slack: public Your Apps screen opened; sign-in required. No account actions. The current docs distinguish commercial Marketplace distribution from pilot/testing, and 10 active workspace installs are required during review.
- Gmail: Branding console inaccessible, Gmail API console JavaScript failed. No account actions. Sensitive vs restricted scopes materially change timeline; publishing does not equal verification.
- All account-specific policies, approval outcomes and end-to-end token exchanges remain untested.

## QA
Automated tests cover seed data/source integrity, HTTP home route, unsafe local input rejection, and live generation against a mocked HTTP document containing OAuth evidence. Mocked data tests verify the code path, not external availability. The deployed site's network access may vary; the UI reports missing evidence.
- Flask test client returned 200 for / and /api/guides, 400 for empty research input.
- Public deployment browser test: GitHub guide loaded, checklist counter changed from 0/5 to 1/5 and was reset. Notion authorization docs URL was submitted live: 20 page attempts, four relevant results (some repeated sections of the same document). Copy share link returned Link copied. Duplicate fragment links and identical evidence were then filtered and generated guide URLs were made directly reloadable. Name-only Notion initially returned no evidence, so common authorization/authentication paths were added to discovery. No account registration was tested.
- Local network retrieval of Notion returned no evidence; hosted retrieval had access.
## Files
- app.py — small Flask server (routes return page, library or research result).
- src/index.html — UI, search, checklist and sharing.
- src/guides.json — researched seed guides.
- src/research.mjs — bounded public-document retrieval, evidence extraction and provisional guide creation.
- scripts/build.py — embeds assets in a deployable Worker.
- test.mjs — automated checks.
## Future work
Add authoritative name lookup and semantic research using a search/LLM tool, source-level claim verification and review of generated guides; robust SSRF/DNS protection and rate limiting; persistent guide IDs and accounts; scope-specific effort estimates and provider console walkthroughs with permission. 
