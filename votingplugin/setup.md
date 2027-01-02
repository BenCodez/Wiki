---
title: Setup
description: VotingPlugin installation and initial configuration
published: true
date: '2026-11-10T00:46:30.407Z'
tags: []
editor: markdown
dateCreated: '2025-08-31T03:20:39.536Z'
---

# Setup VotingPlugin

> **New to VotingPlugin?** Follow the dedicated [Getting Started](/VotingPlugin/Getting-Started) guides first: [Standalone](/VotingPlugin/Getting-Started-Standalone), [Proxy Network](/VotingPlugin/Getting-Started-Proxy), and [First-vote Verification](/VotingPlugin/Getting-Started-Verification). This page remains a configuration reference.
{.is-info}

> **VotingPlugin 7.2** requires Java 21 on servers and proxies. For experimental modded servers, follow [NeoForge Setup](/votingplugin/neoforge-setup).
{.is-info}

**Upgrading to 7.2+?** Start with the [7.2 upgrade checklist](/votingplugin/upgrade-and-rollback#preparing-for-72), especially for SQLite or Velocity. After verifying the service names for all intended sites, set `AutoCreateVoteSites: false` in `Config.yml` to stop automatic site creation and its periodic warning. The default remains `true`.

**Upgrading an existing server?** Follow [Upgrading and Rollback](/VotingPlugin/Upgrade-and-Rollback) before replacing JARs or migrating data.

## 1. Install a vote listener

Use a compatible listener such as:

- [VotifierPlus](https://github.com/BenCodez/VotifierPlus)
- [NuVotifier](https://github.com/NuVotifier/NuVotifier)

See [Votifier Troubleshooting](/VotingPlugin/Votifier-Troubleshooting) when votes are not reaching the server.

## 2. Configure a proxy network when applicable

VotingPlugin must be installed on the proxy and each backend server when using VotingPlugin's proxy integration. The normal layout places VotifierPlus on the proxy, though custom routing layouts may differ.

Choose one `BungeeMethod` value and use it consistently across the connected servers:

- `PLUGINMESSAGING`
- `REDIS`
- `MQTT`
- `MYSQL`
- `SOCKETS`
- [HTTP](/votingplugin/proxy-method-http) in 7.2+

The default is `PLUGINMESSAGING`. Follow the [method-specific instructions](/votingplugin/proxy-setups) before switching.

See [Proxy Setups](/VotingPlugin/Proxy-Setups).

## 3. Configure vote sites

VotingPlugin can create vote sites automatically from received votes when `AutoCreateVoteSites: true`, or they can be added through `/av gui`, VotingPluginEditor, or `VoteSites.yml`. For sites with maintained presets, an operator can run `/av VotePresets` **in game** (or `/av VotePresets https://your-listing.example/vote`) for guided setup; see [VotingPlugin Presets](/VotingPlugin/VotingPlugin-Presets).

```yaml
VoteSites:
  MinecraftServers:
    Enabled: true
    ServiceSite: MinecraftServers.org
    VoteURL: https://minecraftservers.org/vote/example
    VoteDelay: 24h
    DisplayItem:
      Material: DIAMOND
      Amount: 1
    Rewards:
      Messages:
        Player: '&aThanks for voting on %ServiceSite%!'
      Commands:
      - 'give %player% diamond 1'
```

| Field | Description |
|---|---|
| `ServiceSite` | Must exactly match the service name sent by the vote listener |
| `VoteDelay` | Voting interval in hours; use `VoteDelayMin` for minute offsets |
| `VoteURL` | URL shown to players |
| `Rewards` | Reward section processed for the vote |

Use `/av servicesites` or the console output from a received vote to confirm the service name.

Once every intended site is configured and tested, set
`AutoCreateVoteSites: false` in `Config.yml` and reload VotingPlugin. This keeps
the configured sites while preventing unexpected service identifiers from
automatically creating additional entries. In **7.2+**, you can still add a site through `/av gui`. For **7.1.1**, follow the older [service site instructions](/votingplugin/service-sites).

## 4. Configure rewards

Rewards can be created with `/av gui`, directly in a vote-site or special-reward section, or in files under `/plugins/VotingPlugin/Rewards/`.

See [Rewards](/VotingPlugin/Rewards) and [Reward Examples](/VotingPlugin/Reward-Examples).

## 5. Permissions

`VotingPlugin.Player` grants the main player commands by default. See [Commands and Permissions](/votingplugin/commands-permissions) for all nodes.

## 6. Restart and test

Restart the server and proxy after changing network settings.

- `/av vote <player> <site>` or `/votingpluginproxy vote <player> <site>` tests VotingPlugin processing and proxy communication.
- A real or listener-generated vote tests the public Votifier port, token/key, service-site value, and complete delivery path.

Run both tests and verify service-site matching, storage, forwarding, and rewards in the logs. An administrative test alone does not prove the public vote listener is reachable.


