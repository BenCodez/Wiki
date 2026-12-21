---
title: Proxy-Setups
description: Details of proxy setups
published: true
date: '2026-11-10T00:06:03.599Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:02.764Z'
---

> ⚙️ **Running on Velocity with VotingPlugin 7.1.1**
>
> Velocity requires the JDBC driver selected by `DbType`. Install the [MySQLDriver build](https://bencodez.com/job/MySQLDriver/) when the platform does not already provide the required driver.
{.is-info}

### Preparing a network for 7.2-SNAPSHOT

**Velocity drivers.** The proxy setting `AutoDownloadMissingDatabaseDriver` in `bungeeconfig.yml` defaults to `true`. With this setting enabled, Velocity can supply a missing MySQL, MariaDB or PostgreSQL driver by staging the checksum-pinned standard [MySQLDriver v1.1](https://github.com/BenCodez/MySQLDriver/releases/tag/v1.1) JAR. **VotingPlugin cannot process votes while the required driver is missing.** After the download, restart the proxy to load the driver. Existing installations are left in place. Install custom drivers manually and confirm the proxy connects to the intended database before testing delivery.

**Redis, MQTT and multi-proxy Redis.** The default `SharedTransportAuthentication: COMPATIBILITY` permits legacy unsigned traffic during upgrades. Restrict broker access. Schedule a coordinated change before requiring signed traffic.

1. Back up the current keys and settings. Upgrade all participants and securely copy the voting proxy's `secretkey.key` to the other proxies and backends. Keep this file out of support reports.
2. Once every participant has the matching key and compatible build, set `SharedTransportAuthentication: REQUIRED` across the network in the proxy `bungeeconfig.yml` and backend `BungeeSettings.yml`. Reload or restart all participants together. Mixed signing modes can reject votes.
3. Test an online vote, an offline vote followed by login, and a restart. Check totals and rewards on each intended backend and look for rejected messages or a growing delivery queue.

`CommunicationEncryption` defaults to `false`. For encrypted non-HTTP messages, distribute the same key first, then enable encryption everywhere and restart all participants together. An enabled receiver rejects plaintext. HTTP uses TLS. Keep broker access controls in place in either case.

> 💾 **Database Requirement**
>
> All VotingPlugin proxy methods require a shared SQL database, with the proxy and every participating backend using compatible connection and table settings.
>
> With the released default `BungeeManageTotals: true`, the **proxy** manages user vote totals and points. If it is false, each backend adds its own totals; the 7.1.1 default configuration describes that layout as unsupported.
>
> Backend servers process rewards, milestones, streaks, and other gameplay behavior according to their own settings.
{.is-info}

> 📨 **Votifier Configuration**
>
> In the standard layout, **VotifierPlus/NuVotifier** runs on the proxy and VotingPlugin handles forwarding to backends. Custom Votifier routing can differ, but each vote must enter VotingPlugin only once to avoid duplicate processing.
{.is-info}

---

# Proxy Methods

**Looking for a worked example?** [Single proxy + survival/skyblock network configuration](/VotingPlugin/Proxy-Examples) shows matching proxy and backend YAML, routing policies, listener setup, and first-vote tests for 7.1.1.

VotingPlugin supports multiple communication methods between your **proxy (BungeeCord/Velocity)** and backend servers. Select one `BungeeMethod` and configure it consistently on the proxy and participating backends.

| Method | Description |
|--------|-------------|
| [PLUGINMESSAGING](/VotingPlugin/Proxy-method-PLUGINMESSAGING) | Uses the proxy plugin-message channel; this is the 7.1.1 release default. |
| [HTTP](/VotingPlugin/proxy-method-HTTP) | Development-only transport using one proxy TLS listener and outbound mutually authenticated backend connections. VotingPlugin 7.1.1 does not include it. |
| [REDIS](/VotingPlugin/proxy-method-REDIS) | Uses a private Redis service for cross-server messages. |
| [MQTT](/VotingPlugin/proxy-method-MQTT) | Uses an MQTT broker for cross-server messages. |
| [SOCKETS](/VotingPlugin/proxy-method-SOCKETS) | Uses direct TCP socket connections and requires explicit peer addresses, secrets, and firewall rules. |
| [MYSQL](/VotingPlugin/proxy-method-MYSQL) | Uses the shared database as the communication path; the 7.1.1 defaults do not recommend this method. |

---

## How It Works

![VotingPlugin proxy architecture showing vote websites, VotifierPlus, proxy communication methods, backend servers, and shared MySQL storage](/assets/VotingPlugin/votingplugin-proxy-architecture.svg)

> This diagram shows the typical single-proxy network layout. Multi-proxy setups and custom Votifier routing may use a different topology. The supported communication methods converge through one selected/configured path to the backend servers.
{.is-info}

When a player votes:

1. The **proxy** receives the vote from **VotifierPlus/NuVotifier**.
2. VotingPlugin validates and records the vote; it updates totals when `BungeeManageTotals: true`.
3. The proxy forwards or caches the vote using the configured `BungeeMethod`.
4. The selected backend server or servers process rewards and gameplay behavior according to `SendVotesToAllServers`, `ProcessRewards`, server restrictions, and reward settings.

> With `BungeeManageTotals: true`, the proxy is the central controller for vote tracking and forwarding. Backend servers focus on reward delivery and gameplay logic.

---

## Abilities

VotingPlugin’s proxy integration provides network-wide support for:

- 🌍 **Global or per-server rewards**
- 🎉 **Proxy-wide or individual server vote parties**
- ⏰ **Global time synchronization** (via the experimental `GlobalData` setting)
- 🧱 **Server blocklist/allowlist controls**
- 🔁 **Multi-proxy synchronization**
- 📊 **Centralized vote totals and logging when `BungeeManageTotals: true`**
- ⚙️ **Local reward and streak logic on backend servers**

---

## Dedicated Voting Proxy

> **Development builds only:** A dedicated voting proxy is not available in VotingPlugin 7.1.1. Development builds containing merged PRs [#1550](https://github.com/BenCodez/VotingPlugin/pull/1550) and [#1551](https://github.com/BenCodez/VotingPlugin/pull/1551) can run VotingPlugin on one central proxy while separate regional proxies carry players.
>
> See [Dedicated Voting Proxy](/VotingPlugin/Dedicated-Voting-Proxy) for the architecture, prerequisites, routing behavior, configuration, security model, migration, and validation steps.
{.is-warning}

---

## Control WebUI

> **Development builds only:** VotingPlugin 7.1.1 does not include Control connector or hosting settings. Compatible development builds can enroll proxies and backends in the optional [VotingPlugin Control WebUI](/VotingPlugin/Control-WebUI) for reviewed configuration changes and bounded diagnostics. Control does not replace the selected vote transport.
{.is-warning}

---

## Multi-Proxy Support

For networks with multiple proxies, `MultiProxyMethod` supports **SOCKETS** or **REDIS** synchronization between proxies. This is separate from the backend `BungeeMethod` selected for communication between a proxy and its backend servers.

> ⚠️ **Note:** The 7.1.1 bundled configuration labels multi-proxy support as work in progress. Test vote delivery and duplicate prevention before using it in production.
>
> See [Multi-Proxy Setup](/VotingPlugin/Multi-Proxy-Setup).
{.is-warning}

---

## More Technical Details (Summary)

The proxy receives and manages votes from Votifier before forwarding them to backend servers.

### Proxy Responsibilities
- 📨 **Receives votes** from VotifierPlus/NuVotifier in the standard layout.
- 🕓 **Handles time-change conditions** when `GlobalData` is enabled.
- 🧩 **Resolves UUIDs** and supports configured Bedrock prefixes.
- 💾 **Manages totals** when `BungeeManageTotals: true`.
- 🎉 **Updates vote-party progress** and routes configured vote broadcasts.
- 🔁 **Forwards or caches votes** depending on player presence and configuration.
- 🌐 **Supports multi-proxy synchronization** when explicitly enabled and configured.

### Backend Responsibilities
- Executes rewards, milestones, and streak processing when enabled.
- Handles in-game logic and GUI-related features.
- Adds its own totals only when `BungeeManageTotals: false`.

---

### Common Config Keys
| Key | File/location | Description |
|-----|---------------|-------------|
| `BungeeManageTotals` | Proxy `bungeeconfig.yml` | Enables proxy-managed totals; true is the supported 7.1.1 default. |
| `SendVotesToAllServers` | Proxy `bungeeconfig.yml` | Sends votes to all eligible backends or only the player’s selected/current server. |
| `AllowUnJoined` | Proxy `bungeeconfig.yml` | When false, the proxy validates that the player has joined before accepting the vote. Capitalization is significant. |
| `AllowUnjoined` | Backend `Config.yml` | When true, a backend accepts forwarded votes without repeating the proxy’s joined-player check. |
| `WaitForUserOnline` | Proxy `bungeeconfig.yml` | Queues votes until the player logs in. |
| `ProcessRewards` | Backend `Config.yml` | Controls whether that backend processes rewards for forwarded votes. |
| `GlobalData` | Proxy `bungeeconfig.yml` and backend `BungeeSettings.yml` | Enables experimental global time/reset coordination; align it on all participating instances. |
| `MultiProxySupport` | Proxy `bungeeconfig.yml` | Enables synchronization between multiple proxies. |
| `PrimaryServer` | Proxy `bungeeconfig.yml` | Marks the primary proxy for supported multi-proxy responsibilities. |

---

## Simple flow reference

![Simple VotingPlugin proxy flow showing votes entering VotifierPlus and VotingPlugin on the proxy, passing through one selected BungeeMethod, and reaching backend servers](/assets/VotingPlugin/proxy-flow-simple-reference.svg)

This compact version preserves the older proxy-flow overview. The detailed architecture near the top of this page is the authoritative reference for communication methods and shared storage.

---

*For the release implementation, see [`VotingPluginProxy.java` at tag 7.1.1](https://github.com/BenCodez/VotingPlugin/blob/7.1.1/VotingPlugin/src/main/java/com/bencodez/votingplugin/proxy/VotingPluginProxy.java).*

