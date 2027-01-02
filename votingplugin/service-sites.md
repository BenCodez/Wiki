---
title: Service-sites
description: ''
published: true
date: '2026-11-10T00:51:35.742Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:23.897Z'
---

# Service Sites

The service site is the identifier supplied by the voting website through
Votifier. VotingPlugin uses it to decide which entry in `VoteSites.yml` should
process the vote.

Most voting websites use a domain-like value, but the website controls the
actual value. Do not guess it from the public vote URL.

The [Minecraft Server Lists reference](/VotingPlugin/Minecraft-Server-Lists) is also consumed by VotingPlugin at runtime. Read [Vote-site catalog and preset verification](/VotingPlugin/Vote-Site-Catalog-Notes) for explanation; do not edit its parser-consumed list format.

## Find the received value

Send a real or administrative test vote and check the console for messages like:

```text
[VotifierPlus] Debug: Received vote record -> Vote (from:SERVICESITEHERE username:BenCodez ...)
[VotingPlugin] Received a vote from service site 'SERVICESITEHERE' by player 'BenCodez'!
```

You can also run `/av servicesites` after the vote to view service sites that
VotingPlugin has received. Put the value in the applicable `VoteSites.yml`
entry:

```yaml
VoteSites:
  ExampleVoteSite:
    Enabled: true
    ServiceSite: 'SERVICESITEHERE'
```

Matching is case-insensitive, but otherwise the received service-site text
must match the configured value.

## Supported names

> In **7.2+**, incoming service names are validated before site creation. In 7.1.1, matching and automatic creation did not use this validator.
{.is-warning}

In **7.2+**, service names can include domain names, spaces, Unicode letters and
URL punctuation such as `:`, `/`, `?`, `=`, `&`, `%`, `+` and `#`.

The [standard 7.2 validator](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/java/com/bencodez/votingplugin/util/ServiceSiteValidator.java) applies these rules to new names:

- Include at least one visible base character. Whitespace, combining marks and invisible fillers alone do not qualify.
- Use at most 2,048 UTF-16 code units.
- Avoid square brackets, single and double quotes, backticks, backslashes and the section sign (`§`).
- Control and formatting characters, line and paragraph separators, and unpaired surrogates are invalid.

The legacy check for already configured identifiers allows the delimiters in the third rule. The [7.2 proxy](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/java/com/bencodez/votingplugin/proxy/VotingPluginProxy.java) applies the standard check to incoming votes even if a backend already has that name configured.

Rejected values produce a bounded warning beginning with
`Rejected vote with invalid service site`. Correct the service-site value at
the voting website; do not create a differently named `VoteSites.yml` entry to
work around the rejection.

## Automatic vote-site creation

With `AutoCreateVoteSites: true`, VotingPlugin attempts to create a missing
`VoteSites.yml` entry from a valid received service site. Dots and whitespace
are converted to underscores for the internal vote-site key, while the
original text is retained as `ServiceSite`.

Use automatic creation while discovering the service-site values sent by your
voting websites. Review every generated entry, replace its placeholder
`VoteURL`, and configure its delay, display item, and rewards.

After all intended sites are configured, set `AutoCreateVoteSites: false` in
`Config.yml` and reload VotingPlugin. Existing configured sites continue to
work, while a new, previously unmatched service identifier no longer generates
another entry.

In **7.2+**, leave automatic creation disabled when deliberately adding sites through `/av gui` or administrative commands. The periodic warning stops once automatic creation is disabled. Manual names must still pass validation.

In **7.1.1**, temporarily enable automatic creation and reload to add a site through the GUI, then disable it and reload again. On either version, you can edit `VoteSites.yml` directly and reload before testing.

## Enforce the vote delay

`VoteDelay` controls `/vote next`, but it does not reject an early vote unless
`WaitUntilVoteDelay` is enabled for that site:

```yaml
VoteSites:
  ExampleVoteSite:
    ServiceSite: 'SERVICESITEHERE'
    VoteDelay: 24h
    WaitUntilVoteDelay: true
```

Enable this only when the voting website's real voting interval matches the
configured delay. Otherwise a legitimate vote can be discarded without its
normal rewards. `VotingPlugin.BypassWaitUntilVoteDelay` bypasses this check.

> In **7.2+**, use `WaitUntilVoteDelayRewards` for feedback when a real vote arrives too early. In **7.1.1**, the vote is logged and rejected without this reward.
>
> ```yaml
> VoteSites:
>   ExampleVoteSite:
>     WaitUntilVoteDelay: true
>     WaitUntilVoteDelayRewards:
>       Messages:
>         Player: '&cThat vote was too early and was not accepted.'
> ```
>
> It supports `%ServiceSite%`, `%SiteName%`, `%VoteDelay%`, and `%VoteURL%`.
> Proxy-side rejection feedback requires VotingPlugin 7.2+ on the
> proxy and receiving backend, `ProcessRewards: true` on the backend, and an
> online player whose current backend is known. An offline proxy rejection is
> still logged but does not send this reward to a backend.
{.is-warning}

If VotingPlugin never logs that it received the vote, follow
[Votifier Troubleshooting](https://github.com/BenCodez/VotingPlugin/wiki/Votifier-Troubleshooting).
Known examples are listed under
[Minecraft Server Lists](https://github.com/BenCodez/VotingPlugin/wiki/Minecraft-Server-Lists).

