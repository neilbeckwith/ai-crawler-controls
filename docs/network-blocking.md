# Anthropic network blocking

Network blocking is the packet-level layer beneath robots directives. It can
stop known Anthropic source addresses before HTTP parsing, and it can also
break legitimate Anthropic integrations. Choose the narrowest profile that
matches the goal.

## Profiles

| Profile | Contents | Use |
|---|---|---|
| `crawler` | Anthropic-published crawler prefixes | Training/search crawler exclusion with least collateral damage |
| `agent` | Crawler plus hosted-browser prefixes | Also exclude Claude-Agent browser visits |
| `all_known` | Crawler, hosted browser, outbound service ranges, announced ASN prefixes | Maximum known-source exclusion; connectors, webhooks, Git hosts, file downloads, and replies can break |

Generated files:

- Plaintext: `data/ips.txt`, `data/ips-crawler.txt`, `data/ips-agent.txt`
- Source data: `data/anthropic-networks.json`
- nftables: `network/anthropic-all.nft`, `network/anthropic-crawler.nft`
- Cloudflare: `network/cloudflare/rule-inline.txt`, `rule.txt`, `sources.csv`
- Gcore: `network/gcore/cdn-ip-acl.json`, `waap-advanced-rule.json`

## Refresh

```bash
python3 scripts/update_anthropic_networks.py
python3 scripts/update_anthropic_networks.py --check
```

The updater reads ARIN RDAP entity `AP-2440`, RIPEstat announced prefixes,
Anthropic crawler prefixes, Anthropic hosted-browser prefixes, and Anthropic
platform outbound IP documentation. It applies no firewall, Cloudflare, or
Gcore change. Review the diff before deployment. A weekly GitHub Actions
workflow is included for repositories whose owner approves automated commits.

## nftables

Review the selected file, validate syntax, then load it:

```bash
sudo nft --check --file network/anthropic-crawler.nft
sudo nft --file network/anthropic-crawler.nft
```

The table hooks host input only. Forwarded traffic, containers behind NAT,
and reverse proxies need controls at their actual ingress point. Rollback:

```bash
sudo nft delete table inet ai_crawler_controls_anthropic
```

Persistence belongs in the host's existing nftables configuration after any
reset commands. Keep console or out-of-band access before loading `all_known`.

## Cloudflare

Create a WAF custom rule with action **Block** and paste
`network/cloudflare/rule-inline.txt`, or import `sources.csv` into an
account-level IP list named `anthropic_sources` and use `rule.txt`.
Scope the rule to intended hostnames. CSV import adds and updates entries;
withdrawn addresses need explicit removal. ASN matching can catch future
announcements from registered Anthropic ASNs, including traffic classes that
prefix lists cannot distinguish.

## Limits

- Known-source lists miss cloud-provider egress, user-mediated fetching,
  licensed datasets, syndication, and direct user uploads.
- Shared service ranges do not identify an individual customer or purpose.
- IP rules cannot reliably separate `ClaudeBot`, `Claude-User`, and
  `Claude-SearchBot` where Anthropic publishes overlapping ranges.
- Blocking crawler addresses can prevent retrieval of `robots.txt`; keep
  robots directives as the policy signal and network rules as enforcement.
- Address ownership and routing change. Stale rules create false confidence
  and collateral blocking.
