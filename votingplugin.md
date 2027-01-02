---
title: VotingPlugin
description: Overview and quick start for VotingPlugin
published: true
date: '2026-11-09T23:10:35.247Z'
tags: []
editor: markdown
dateCreated: '2025-08-31T02:55:49.572Z'
---

# VotingPlugin — Overview

VotingPlugin is a highly configurable Minecraft voting and rewards system for **Spigot/Paper**, with optional **BungeeCord/Velocity** proxy support.

## Highlights

- Reliable handling for online and offline votes
- Flexible site, milestone, top-voter, streak, and vote-party rewards
- Standalone-server and proxy-network support
- PlaceholderAPI integration
- In-game administration and configuration tools
- SQLite and external SQL storage (MySQL, MariaDB, or PostgreSQL)

## Choosing a setup

In **7.2+**, start with [standalone setup](/votingplugin/getting-started-standalone), a [proxy network](/votingplugin/getting-started-proxy) or [experimental NeoForge 1.21.1](/votingplugin/neoforge-setup). Use [Control](/votingplugin/control-webui) for optional configuration management and diagnostics.

For delayed votes, check [database startup](/votingplugin/database-startup-recovery), [proxy delivery](/votingplugin/proxy-vote-recovery) and [offline rewards](/votingplugin/offline-reward-recovery) in that order.

## Supported Platforms

- **Spigot/Paper:** 1.19+
- **Proxies:** BungeeCord, Waterfall, and Velocity
- **Vote listeners:** VotifierPlus, NuVotifier, and compatible alternatives

## Default File Layout

Use the default resources bundled with your installed VotingPlugin version, or select its matching tag from the [release list](https://github.com/BenCodez/VotingPlugin/releases) and open `VotingPlugin/src/main/resources`. The [master branch](https://github.com/BenCodez/VotingPlugin/tree/master/VotingPlugin/src/main/resources) contains development defaults that may differ.

### Backend server files

Path: `/plugins/VotingPlugin/`

| File / folder | Description |
|---|---|
| `Rewards/` | Reward files and generated directly defined rewards |
| `TopVoter/` | Previous top-voter data when enabled |
| `BungeeSettings.yml` | Backend proxy-network settings |
| `Config.yml` | Main plugin configuration |
| `GUI.yml` | GUI configuration |
| `Shop.yml` | VoteShop configuration |
| `ServerData.yml` | Internal vote-party and top-voter data; do not edit |
| `SpecialRewards.yml` | AllSites, VoteParty, milestone, cumulative, and other special rewards |
| `Users.db` | SQLite player data |
| `VoteSites.yml` | Vote-site definitions, delays, URLs, and rewards |

### Proxy files

| File | Description |
|---|---|
| `bungeeconfig.yml` | Proxy-side VotingPlugin configuration |
| `nonvotedplayerscache.json` | Cache used with `AllowUnJoined: false` |
| `secretkey.key` | Encryption key used by SOCKETS and optional plugin-message encryption |
| `votecache.json` | Vote cache used by PLUGINMESSAGING |

## Quick Start

**New server administrators:** Start with the dedicated [Getting Started](/VotingPlugin/Getting-Started) section rather than configuring everything at once.

- [Standalone Server Quick Start](/VotingPlugin/Getting-Started-Standalone) — install VotingPlugin and VotifierPlus on one Paper/Spigot server, add your first site and reward.
- [Proxy Network Quick Start](/VotingPlugin/Getting-Started-Proxy) — connect Velocity/BungeeCord, shared SQL storage, and backend rewards.
- [Verify Your First Vote](/VotingPlugin/Getting-Started-Verification) — test VotingPlugin processing separately from the public vote listener and website.

For individual settings, the [existing Setup reference](/VotingPlugin/setup) and [File Layout](/VotingPlugin/File-Layout) are still available. Check the [release notes](https://github.com/BenCodez/VotingPlugin/releases/latest) for the current stable version and its Java requirements.

## How a Vote Is Processed

The exact path depends on whether the server is standalone or part of a proxy network, but this diagram shows a typical proxy-network lifecycle:

![Complete VotingPlugin vote lifecycle, from clicking a vote link through validation, processing, storage, rewards, streaks, milestones, and vote-party progress](/assets/VotingPlugin/complete-vote-lifecycle.svg)

> Standalone servers skip proxy forwarding and process the vote locally. Configuration can change where totals, vote parties, and rewards are processed.
{.is-info}

## Commands and Permissions

| Command | Description |
|---|---|
| `/vote` | Shows vote sites and player totals |
| `/v` | Alias for `/vote` |
| `/adminvote` | Administration command root |
| `/av` | Alias for `/adminvote` |

`VotingPlugin.Player` is the main permission for player commands and is granted by default unless changed in `Config.yml`.

See [Commands and Permissions](/votingplugin/commands-permissions) for the full list.

## Storage

VotingPlugin supports:

- **SQLite** — default local storage in `Users.db`
- **External SQL (`DataStorage: MYSQL`)** — recommended for proxy networks and multi-server installations. Select MySQL, MariaDB, or PostgreSQL using `Database.DbType` and ensure the corresponding JDBC driver is available. See [data storage and driver setup](/votingplugin/transferring-data-storage-within-plugin).

## Reward System

Rewards can include commands, messages, experience, points, items, titles, action bars, random ranges, and more. Offline rewards are normally delivered when the player next joins.

See [Rewards](/VotingPlugin/Rewards) and [Reward Examples](/VotingPlugin/Reward-Examples).

## Configuration Highlights

| Option / file | Description |
|---|---|
| `OnlineMode` | Controls online/offline UUID handling; see [Online / Offline Mode](/VotingPlugin/Online-Offline-Mode) |
| `VoteReminderOptions` and `VoteReminders` | Current configurable reminder system; see [Vote Reminders](/VotingPlugin/VoteReminders) |
| Top-voter settings | Monthly and weekly tracking and resets |
| `BungeeSettings.yml` | Backend proxy-network configuration |
| `SpecialRewards.yml` | AllSites, VoteParty, milestone, cumulative, and other special rewards |

## Network / Proxy Setup

VotingPlugin supports these `BungeeMethod` values, matching the current default configuration:

- **PLUGINMESSAGING** — recommended for most networks
- **REDIS** — Redis pub/sub communication
- **MQTT** — MQTT broker communication
- **MYSQL** — MySQL-backed message queue
- **SOCKETS** — direct socket communication; advanced and not recommended for most networks

See [Proxy Setups](/VotingPlugin/Proxy-Setups).

## Troubleshooting

- Confirm the vote listener is installed and receiving votes.
- Verify vote-site ports, tokens, public keys, and service-site names.
- Use `/adminvote` test commands.
- Review server and proxy logs.
- See [Votifier Troubleshooting](/VotingPlugin/Votifier-Troubleshooting) and the [FAQ](/VotingPlugin/faq).

## Related Pages

- [Setup](/VotingPlugin/setup)
- [File Layout](/VotingPlugin/File-Layout)
- [Service Sites](/VotingPlugin/Service-sites)
- [Rewards](/VotingPlugin/Rewards)
- [Vote Reminders](/VotingPlugin/VoteReminders)
- [Proxy Setups](/VotingPlugin/Proxy-Setups)
- [Online / Offline Mode](/VotingPlugin/Online-Offline-Mode)
- [Commands and Permissions](/votingplugin/commands-permissions)

## Support

Report issues on the [VotingPlugin GitHub repository](https://github.com/BenCodez/VotingPlugin/issues) or ask in the support Discord.

> Keep VotingPlugin and your vote-listener plugin updated for the best compatibility.

