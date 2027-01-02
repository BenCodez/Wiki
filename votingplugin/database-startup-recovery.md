---
title: Database Startup Recovery
description: Configure MySQL startup retries and verify that storage is available
published: true
date: '2027-01-02T02:00:00.000Z'
tags: []
editor: markdown
dateCreated: '2027-01-02T02:00:00.000Z'
---

# Database Startup Recovery

In **7.2+**, a Bukkit backend using `DataStorage: MYSQL` can wait for temporary connection failures, such as an unavailable database or exhausted connections. SQLite is unaffected. These settings control startup only.

**Fresh installations** include the retry settings below. **Existing installations** without `Database.AutoReconnect` still fail immediately. To opt in, merge the nested block into the existing `Database` section of `Config.yml`. Keep your connection settings.

```yaml
Database:
  AutoReconnect:
    Enabled: true
    RetryDelays: [5, 10, 30, 60, 300]
    MaxRetries: -1
    LogRecovery: true
```

The delays are positive seconds between attempts. After the first four retries, the server waits five minutes between subsequent attempts. `MaxRetries` counts retries after the initial connection. Use `-1` for unlimited retries, `0` to disable them or a positive number for a finite limit.

## While the server is waiting

Commands and vote listeners wait for storage. Direct votes sent during this period are not buffered by startup recovery. Pause incoming votes or use a sender that can retain and retry them. Avoid repeatedly restarting a waiting backend.

1. Check the first connection error and database availability. Resolve exhausted connection limits, driver issues or incorrect configuration at the source.
2. Once storage connects, check startup completion, a known player's totals and the expected database. Players who joined during startup may need to reconnect for login rewards.
3. Verify a single vote from intake through reward delivery. On networks, check the [proxy queue](/votingplugin/proxy-vote-recovery) before manually issuing any votes.

In **7.1.1**, restore database access before starting the plugin. For SQLite or missing JDBC drivers see [upgrade and rollback](/votingplugin/upgrade-and-rollback).

[Tagged Config.yml](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/resources/Config.yml#L115-L136)
