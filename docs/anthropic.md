# Anthropic crawler controls

Checked 2026-12-31 against Anthropic support material surfaced in current
search results and Neil's existing crawler templates.

## Current documented tokens

- `ClaudeBot`: bulk web collection that could contribute to model training.
- `Claude-User`: retrieval connected with an individual user request.
- `Claude-SearchBot`: search indexing and answer visibility.
- `Claude-Agent`: browser activity connected with a user task, distinct from
  bulk crawling.

Legacy or observed tokens retained in Neil's template:

- `anthropic-ai`
- `Claude-Web`

Legacy tokens provide defence in depth. Current documented token control
centres on `ClaudeBot`, `Claude-User`, and `Claude-SearchBot`.

## Training block, search retained

```text
User-agent: ClaudeBot
Disallow: /

User-agent: anthropic-ai
Disallow: /

User-agent: Claude-Web
Disallow: /
```

`Claude-User` and `Claude-SearchBot` remain governed by general rules in
Neil's template. Blocking those tokens reduces retrieval and search visibility.

## Full Anthropic crawler block

```text
User-agent: ClaudeBot
User-agent: Claude-User
User-agent: Claude-SearchBot
User-agent: anthropic-ai
User-agent: Claude-Web
Disallow: /
```

## Limits

- `robots.txt` belongs at root of every host and subdomain.
- Named crawler group replaces general `User-agent: *` group for that crawler.
- Restriction signals future material exclusion from Anthropic training data.
- Restriction cannot remove material already collected or trained into a model.
- IP blocking can prevent crawler access to `robots.txt`; Anthropic guidance
  treats robots directives as preferred control.
- User-agent strings can be spoofed. Published crawler IP ranges support
  verification where log analysis matters.
- Content supplied directly to Claude, copied by users, syndicated elsewhere,
  or obtained through licensed datasets sits outside website crawler control.
