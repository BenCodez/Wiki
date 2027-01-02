---
title: Proxy Communication Security
description: Choose authentication, message encryption and Redis TLS for a voting network
published: true
date: '2027-01-02T02:00:00.000Z'
tags: []
editor: markdown
dateCreated: '2027-01-02T02:00:00.000Z'
---

# Proxy Communication Security

In **7.2+**, choose settings for the transport you use. Apply proxy settings in `bungeeconfig.yml` and Bukkit backend settings in `BungeeSettings.yml`. Keep the existing `OnlineMode` value. It controls player identity.

| Setting | Default | Scope |
| --- | --- | --- |
| `SharedTransportAuthentication` | `COMPATIBILITY` | Redis, MQTT and multi-proxy Redis messages |
| `CommunicationEncryption` | `false` | Proxy/backend and multi-proxy message contents |
| `Redis.SSL` | `false` | Each client's connection to its Redis endpoint |
| `MultiProxyRedis.SSL` | `false` | Separate proxy link only. Ignored when `MultiProxyRedis.UseExistingConnection` is `true`. |

[HTTP](/votingplugin/proxy-method-http) already uses mutually authenticated TLS. Follow its enrollment steps for each backend. [NeoForge](/votingplugin/neoforge-setup) also requires transport-specific proof of proxy identity.

## Require authenticated messages

1. Back up the configuration and current key files privately. Restrict broker access to intended clients. If upgrading from **7.1.1**, leave `COMPATIBILITY` active until all participants support authentication. This mode sends unsigned messages and accepts legacy unsigned traffic. Multi-proxy Redis can also use the old unprefixed channel.
2. Securely distribute the voting proxy's `secretkey.key` to every participating node in the same network. Keep unrelated networks on separate keys and prefixes. Never include keys in support reports.
3. Confirm connectivity, pause intake and change `SharedTransportAuthentication: REQUIRED` on all participants together. Reload or restart them. Mixed settings can reject traffic. Check clocks if fresh messages are rejected.
4. Test an online vote, a queued vote followed by login and a restart. Check acknowledgments, totals and grants on each intended backend before resuming intake.

## Encrypt message contents

After all nodes have the same key, set `CommunicationEncryption: true` across the network in a coordinated restart. Receivers with encryption enabled reject plaintext. Keep broker permissions and connection security in place. Before changing a key or rolling back, stop intake and account for outstanding [deliveries](/votingplugin/proxy-vote-recovery).

## Enable Redis TLS

In **7.2+**, set `SSL: true` inside the existing `Redis` section on each client connecting to a TLS endpoint. Match the provider's hostname and TLS port. For multi-proxy Redis, check `MultiProxyRedis.UseExistingConnection` on each proxy.

- With `false` (the default), configure the separate TLS endpoint and set `MultiProxyRedis.SSL: true`.
- With `true`, the shared connection uses `Redis.SSL`. Set `Redis.SSL: true` because the proxy ignores `MultiProxyRedis.SSL` in this mode.

Verify connectivity and certificate trust before reopening intake. **7.1.1** clients need a protected connection such as a local TLS tunnel when crossing untrusted networks.

See [Redis setup](/votingplugin/proxy-method-redis) and the [7.2 transport reference](https://github.com/BenCodez/VotingPlugin/blob/7.2/docs/shared-transport-authentication.md).
