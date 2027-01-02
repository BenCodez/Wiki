---
title: Web Support
description: Display VotingPlugin data through third-party web integrations
published: true
date: '2026-09-17T02:00:51.343Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:31.670Z'
---

# Web Support

In **7.2+**, use the optional [VotingPlugin Control WebUI](/votingplugin/control-webui) for configuration, diagnostics, vote logs and staged updates. The 7.1.1 release lacks the connector and hosting settings.

For a public player leaderboard, the third-party projects below can read SQL data. Check their maintenance status and database requirements separately.

## Third-party integrations

- [VoteTop](https://www.spigotmc.org/resources/vt-votetop.36368/) — standalone vote leaderboard.
- [VoteTop for NamelessMC](https://www.spigotmc.org/resources/vt-votetop-for-namelessmc.36872/) — older NamelessMC integration.
- [Nameless-VotingPlugin](https://github.com/samerton/Nameless-VotingPlugin) — community NamelessMC module. An alternate package is available from the [NamelessMC resource page](https://namelessmc.com/resources/resource/2-namelessmc-voting-plugin-integration/).

These links are provided as third-party options, not as guarantees that a project supports VotingPlugin 7.2 or the current NamelessMC release. Check the integration's supported schema and versions before deploying it.

## VotingPlugin storage

For VotingPlugin 7.2, the backend storage key is:

```yaml
DataStorage: MYSQL
```

Do **not** use `StorageType`; VotingPlugin does not read that key. Configure the matching `Database.DbType` and JDBC-driver settings from the bundled [7.2 `Config.yml`](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/resources/Config.yml).

## Database hardening

- Create a separate, least-privilege database user for the website. Prefer read-only access to only the tables and columns the integration needs.
- Do not reuse VotingPlugin's database password in web application source code, public configuration, screenshots, or support logs.
- Keep the database on a private network or restrict its firewall to the game servers and web host.
- Use encrypted database transport when traffic crosses hosts or untrusted networks, and validate the database certificate where the driver supports it.
- Protect the website with HTTPS and keep the web integration, CMS, and dependencies updated.
- Back up the database before installing an integration that performs migrations or writes to VotingPlugin tables.

Test a copy of the data first when an integration has not been verified against your VotingPlugin release.

