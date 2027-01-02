---
title: NeoForge Setup
description: Experimental proxy voting on Minecraft 1.21.1 with NeoForge 21.1
published: true
date: '2027-01-02T02:00:00.000Z'
tags: []
editor: markdown
dateCreated: '2027-01-02T02:00:00.000Z'
---

# NeoForge Setup

**Experimental in 7.2+** for Minecraft 1.21.1 with NeoForge 21.1. Receive votes through VotingPlugin on Velocity or BungeeCord. Keep Votifier on the proxy. Direct Votifier intake, plugin messaging and HTTP are unavailable on this backend.

## Install and configure

1. Put `VotingPlugin.jar` in `mods/`. If the loader cannot see SQLite JDBC, install [NeoForge-MySQLDriver-1.1.jar](https://github.com/BenCodez/MySQLDriver/releases/tag/v1.1) alongside it. The provider also supplies the MySQL driver for MySQL transport.
2. Start once, then stop the server. Edit `config/votingplugin/`. Keep `DataStorage: SQLITE` even when using MySQL to transport votes.
3. In `VoteSites.yml`, match `ServiceSite` to the incoming service, set the URL and enable the intended site. Fresh examples are disabled. Keep one plain console command or one plain `Messages.Player` action across the site and `EverySiteReward` combined.
4. Set `BungeeManageTotals: true` on the proxy. Match the backend's `Server` to its proxy mapping and `BungeeServer.Name` to `ProxyServerName`. Exclude this backend from delegated broadcasts. `ProxyBroadcast.Enabled: false` delegates broadcasts to backends and can prevent acknowledgment. For the example below, merge these settings into the proxy configuration.

```yaml
ProxyBroadcast:
  Enabled: true
  Scope:
    Mode: ALL_EXCEPT
    Servers: [neoforge-survival]
```

Previously queued envelopes keep their original broadcast flags. Drain pending votes before switching totals mode.

## Socket example

For a same-host test, set `ProxyServerName: proxy1` on the proxy. Copy the network `secretkey.key` privately to the backend. Provision a separate random 32-byte Base64 socket authentication key for this backend alone and place the matching file in both VotingPlugin data directories.

Backend `BungeeSettings.yml`

```yaml
UseBungeecord: true
BungeeMethod: SOCKETS
Server: neoforge-survival
BungeeServer:
  Name: proxy1
  Host: 127.0.0.1
  Port: 1297
SpigotServer:
  Host: 127.0.0.1
  Port: 1298
SocketAuthenticationKeyFile: neoforge-socket-auth.key
```

Proxy `bungeeconfig.yml`

```yaml
BungeeMethod: SOCKETS
BungeeServer:
  Host: 127.0.0.1
  Port: 1297
SpigotServers:
  neoforge-survival:
    Host: 127.0.0.1
    Port: 1298
    AuthenticationKeyFile: neoforge-socket-auth.key
BungeeManageTotals: true
```

For separate hosts, replace loopback addresses with the appropriate private listener and peer addresses. Restrict each listener to its peer.

## Redis, MQTT or MySQL

Choose `REDIS`, `MQTT` or `MYSQL` on both sides. Match Redis or MQTT prefixes and connection details, or configure `Database` in `Config.yml` for MySQL. These three transports require a separate proxy signing identity and the same network `secretkey.key` where shared authentication or encryption is enabled.

**Check before switching.** Proxy-origin signing requires `MultiProxySupport: false`, `VoteCacheUseMySQL: false` and a proxy-private local vote cache. MySQL message transport can still be used. Changing the setting does not migrate an existing shared cache or establish private ownership. Preserve pending records and verify the cache before enabling signing.

- On the proxy, set `SpigotServers.<backend>.ProxySigningKeyFile` to the private signing file. Keep it exclusively on the proxy.
- On NeoForge, set `ProxyVerificationKeyFile` to the matching public verifier in `BungeeSettings.yml`. Both paths are relative to the respective data directory. Keys are provisioned separately from `secretkey.key`.
- Follow the [transport requirements and key formats](https://github.com/BenCodez/VotingPlugin/blob/7.2/docs/neoforge-vote-transports.md) before enabling intake. Drain pending deliveries before changing proxy identity or signing keys.

## Verify a vote

Restart after edits. Check startup warnings, then test one online and one offline vote followed by login. Acknowledgment confirms retention and can precede reward completion. Messages wait for login. Console rewards also wait unless the site explicitly enables offline delivery. Proxy totals are imported when a vote completes, so a later reset or points change may not appear until another vote.

Bukkit formatting, item rewards, multiple actions and monthly awards are unsupported. Existing settings survive upgrades. An unsupported site action can leave a vote pending even after a clean startup. Keep pending records and investigate uncertain effects before issuing manual rewards.

[NeoForge runtime and reward limits](https://github.com/BenCodez/VotingPlugin/blob/7.2/docs/neoforge-bootstrap.md)
