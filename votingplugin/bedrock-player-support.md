---
title: Bedrock Player Support
description: >-
  Configure consistent Geyser/Floodgate player names for standalone and proxy
  voting
published: true
date: '2026-08-12T02:28:51.730Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:17:57.836Z'
---

# Bedrock Player Support

VotingPlugin identifies a Bedrock player by the prefix used by Geyser/Floodgate.
The default is a period, so a Bedrock player whose base name is `Example` votes
as `.Example`.

> In **7.2+**, username validation accepts the configured Bedrock prefix. Exact known Java names take priority over a prefixed fallback.
{.is-info}

## Proxy and backend configuration

Set `BedrockPlayerPrefix` to the prefix actually used for Bedrock player names.
On a standalone server, configure it in `Config.yml`. On a proxy network, use
the same value in the proxy `bungeeconfig.yml` and every backend `Config.yml`:

```yaml
BedrockPlayerPrefix: '.'
```

Restart the affected proxy and servers after changing the value. Players must
enter the complete in-game name, including the prefix, on every voting site.
If a voting site rejects or removes the prefix character, it cannot reliably
address that Bedrock identity.

## Identity safety

Treat the prefixed and unprefixed names as different accounts. For example,
`.Example` (Bedrock) and `Example` (Java) may both exist. Do not remove the
prefix to work around a voting-site form, because the vote could be credited to
the Java identity instead.

Choose the prefix before players begin voting and keep it consistent. Changing
it later can leave existing vote data under the old player name; back up the
VotingPlugin data and plan an identity/data migration before doing so.

## Change the Floodgate prefix

In **7.2+**, back up player data and pause voting before changing the prefix. Leave `OnlineMode` unchanged. This command updates Floodgate UUID records. It skips name-based offline-mode records and Java players.

1. Temporarily disable `AllowUnjoined` to prevent duplicate records. Change Floodgate's prefix and match `BedrockPlayerPrefix` in `Config.yml` and the proxy's `bungeeconfig.yml`.
2. Restart and run `/av ChangeBedrockPrefix <old> <new>` once per database, for example `/av ChangeBedrockPrefix _ .`. Use a backend sharing the proxy database. A proxy-only database cannot be updated by this backend command.
3. Review skipped name collisions. Prefixes must differ and neither may start with the other. Restart other servers and proxies sharing those records, verify a known account and restore the intended voting policy.

Permission is `VotingPlugin.Commands.AdminVote.ChangeBedrockPrefix`. In **7.1.1**, the bulk command is unavailable. Stored names may remain unchanged until players rejoin.

[Prefix change details](https://github.com/BenCodez/VotingPlugin/blob/7.2/docs/bedrock-prefix-change.md)

## Troubleshooting

- Confirm the player's exact in-game name, including case and prefix.
- Confirm `BedrockPlayerPrefix` is identical on the proxy and all backends.
- Send a test vote and check which username the voting site actually delivers.
- Follow [Votifier Troubleshooting](https://github.com/BenCodez/VotingPlugin/wiki/Votifier-Troubleshooting)
  if the listener does not receive the expected name.

