# Website checklist

- [ ] Serve `robots.txt` from root of every host and subdomain.
- [ ] Serve `ai.txt` from root of every host and subdomain.
- [ ] Block training crawlers while retaining search indexing where desired.
- [ ] Repeat general disallow rules inside named crawler groups.
- [ ] Add footer reservation: “AI training and text and data mining require
      prior written permission from Neil Beckwith.”
- [ ] Keep quiz pages free of footer reservation under Neil's site rule.
- [ ] Add `NOTICE.md` to source repository, excluded from published output.
- [ ] Use authentication for private content; crawler directives provide no
      access control.
- [ ] Use rate limits and bot management for abusive crawling.
- [ ] Verify crawler identity through published IP ranges before enforcement.
- [ ] Monitor logs for crawler tokens, request volume, and ignored directives.
- [ ] Review CDN, Pages mirror, staging, preview, API, RSS, sitemap, and asset
      hosts as separate crawl surfaces.
- [ ] Redirect mirror hosts to canonical domain.
- [ ] Keep secrets and private files outside public web roots.
