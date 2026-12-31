# Anthropox

**Anthropox:** a human-caused outbreak of surveillance anxiety, treated with
checklists, crawler controls, and evidence.

Anthropox compiles practical anti-AI-training and content-control measures for
GitHub and websites, focused on Anthropic crawlers, hosted-agent traffic,
known source networks, and AI training controls.
The same controls apply across AI training crawlers.

No spying claim appears here. Public content can be viewed, copied, quoted,
archived, and scraped. Controls reduce exposure, state permission boundaries,
and improve provenance. No control guarantees exclusion from every dataset or
model.

## What each control does

| Control | Effect | Limit |
|---|---|---|
| `robots.txt` | Signals crawler access preference | Voluntary protocol, future crawling only |
| `ai.txt` | States AI-use reservation | Emerging convention, uneven support |
| `NOTICE.md` | Reserves AI training and text/data mining rights | Legal effect depends on jurisdiction and facts |
| Private repository | Restricts ordinary public access | Collaborators and platform terms still apply |
| Copilot opt-out | Controls covered Copilot interaction data | Public repository content sits outside that setting |
| Signed commits | Supports author provenance | Identity proof depends on key custody |
| Artifact attestations | Links release artifact to workflow and commit | Provenance proof, security proof excluded |
| Secret scanning | Finds exposed credentials | Rotation remains required after exposure |
| Branch protection | Controls merge path | Repository administrators retain defined powers |
| Network blocklist | Drops known Anthropic source addresses at host or edge | Breaks integrations; misses user-mediated and cloud egress |

## Contents

- [Anthropic crawler controls](docs/anthropic.md)
- [Anthropic network blocking](docs/network-blocking.md)
- [Robotic fork and attribution](docs/robotic-attribution.md)
- [GitHub checklist](checklists/github.md)
- [Website checklist](checklists/website.md)
- [Templates](templates/)
- [Audit script](scripts/audit_anthropox.py)
- [Quiz plan](quiz/README.md)
- [Sources](docs/sources.md)

## Quick start

1. Copy `templates/robots.txt` to website root.
2. Copy `templates/ai.txt` to website root.
3. Add `NOTICE.md` to each public repository.
4. Complete GitHub and website checklists.
5. Choose crawler, agent, or all-known network profile after reading collateral effects.
6. Run audit script against a local repository.

```bash
python3 scripts/audit_anthropox.py /path/to/repository
```

## Rights

AI training and text and data mining require prior written permission from
Neil Beckwith. See [NOTICE.md](NOTICE.md).
