# GitHub checklist

## Visibility and rights

- [ ] Choose private visibility for unpublished, sensitive, or commercially
      valuable work.
- [ ] Treat every public repository as copyable and scrapeable.
- [ ] Add `NOTICE.md` with AI training and text/data mining reservation.
- [ ] Add a licence only when reuse permission is intentional.
- [ ] Remember GitHub Terms permit viewing and forking public repositories.
- [ ] Keep secrets, personal data, private datasets, and credentials outside
      every repository, public or private.
- [ ] Review forks, mirrors, releases, packages, gists, issues, discussions,
      wiki pages, and GitHub Pages output as separate publication surfaces.
- [ ] Exclude `NOTICE.md` from published Pages output when site footer carries
      the one-sentence reservation.

## Copilot controls

- [ ] Open GitHub Copilot settings.
- [ ] Set **Allow GitHub to use my data for AI model training** to
      **Disabled** where the setting appears.
- [ ] Review product-improvement code-snippet collection.
- [ ] Set suggestions matching public code to **Block** when licence hygiene
      matters.
- [ ] Remember Copilot interaction opt-out excludes public repository content
      from its scope.
- [ ] Treat private code sent to Copilot as interaction input, distinct from
      private repository content at rest.

## Repository security

- [ ] Enable secret scanning.
- [ ] Enable push protection.
- [ ] Enable Dependabot alerts and security updates.
- [ ] Enable code scanning with CodeQL or another configured scanner.
- [ ] Protect `main` with a ruleset or branch protection rule.
- [ ] Require pull requests, status checks, conversation resolution, and
      linear history where workflow supports those controls.
- [ ] Block force pushes and branch deletion.
- [ ] Require signed commits after signing keys and recovery process are ready.
- [ ] Restrict Actions permissions to least privilege.
- [ ] Pin third-party Actions to full commit SHAs.
- [ ] Review workflow `pull_request_target`, artifact, cache, and token scopes.
- [ ] Enable private vulnerability reporting where appropriate.
- [ ] Add `SECURITY.md` with reporting route and supported versions.

## Provenance

- [ ] Sign commits with GPG, SSH, or S/MIME signing supported by GitHub.
- [ ] Protect signing keys with passphrase and backup plan.
- [ ] Publish release checksums.
- [ ] Generate artifact attestations for release binaries, packages, and
      checksum manifests.
- [ ] Verify attestations with GitHub CLI before trusting a downloaded build.
- [ ] Keep release notes tied to commit SHA and build workflow.

## Account

- [ ] Enable two-factor authentication.
- [ ] Use passkeys or hardware-backed authentication where available.
- [ ] Review personal access tokens, OAuth apps, GitHub Apps, SSH keys, and
      active sessions.
- [ ] Prefer fine-grained tokens with short expiry and narrow repository scope.
- [ ] Keep recovery codes offline.
