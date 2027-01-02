---
title: Proxy Vote Recovery
description: Check delivery acknowledgments and retry unfinished manual votes
published: true
date: '2027-01-02T02:00:00.000Z'
tags: []
editor: markdown
dateCreated: '2027-01-02T02:00:00.000Z'
---

# Proxy Vote Recovery

First identify which step failed. A proxy accepting a vote, a backend receiving it and an offline player collecting a reward are separate events.

## Failed manual votes

In **7.2+**, run `/votingpluginproxy vote <player> <site>` for a new manual vote. If storage fails and the proxy returns an unfinished ID, save the exact player, site and ID. Restore storage, then run the following with proxy administrator access.

```text
/votingpluginproxy retryvote <player> <site> <id>
```

Use only the ID returned for that attempt. A new `vote` command starts another vote. Never invent an ID or append one to the normal command. In **7.1.1**, the separate retry command is unavailable.

## A backend missed a vote

1. Run `/votingpluginproxy status`. Check the intended backend name, player location, routing policy and transport connectivity. For plugin messaging, verify a player connection is available.
2. Review the proxy and backend logs for the same vote ID. In **7.2+**, compatible backends advertise acknowledgment support. The proxy records the destination and payload in `ProxyVoteDeliveryOutbox.dat` and retries outstanding delivery about every ten seconds. Allow time for capability discovery after startup.
3. Restore the original backend connection and watch for acknowledgment. A completed receipt protects against redelivery when a reply is lost. Receipt release is a separate exchange, so a remaining outbox entry alone does not justify another grant.
4. If delivery completed but a player is missing rewards, check the backend's [offline reward state](/votingplugin/offline-reward-recovery). On [NeoForge](/votingplugin/neoforge-setup), acknowledgment can mean the vote was durably retained for later processing.

Older backends can use legacy delivery without the same receipt guarantees. Upgrade both ends together where possible. A disconnected backend can accumulate a backlog even while other destinations continue processing.

## Before a restart or restore

Pause intake, stop writers cleanly and preserve the entire proxy and backend data directories alongside the matching database backup. Keep queues, receipts, journals and transport keys together. Do not delete the outbox or edit cache IDs to force delivery. For ambiguous HTTP callbacks, follow [HTTP troubleshooting](/votingplugin/proxy-method-http).

After recovery, verify one online vote and one offline vote followed by login. Compare totals, points and rewards on each intended server before resuming normal intake.

[Delivery protocol and recovery files in 7.2](https://github.com/BenCodez/VotingPlugin/blob/7.2/docs/proxy-vote-delivery.md)
