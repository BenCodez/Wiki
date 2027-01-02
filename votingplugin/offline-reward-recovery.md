---
title: Offline Reward Recovery
description: Inspect interrupted offline vote and NameMC rewards without repeating completed effects
published: true
date: '2027-01-02T02:00:00.000Z'
tags: []
editor: markdown
dateCreated: '2027-01-02T02:00:00.000Z'
---

# Offline Reward Recovery

In **7.2+**, a pending marker can survive a crash or failed storage write. It protects a player from receiving the same money, items or commands twice. A restart or a timeout alone cannot tell you which effects ran.

## Inspect from the server console

Omit the leading slash in the console. Use `VotingPlugin.Admin` or the corresponding `VotingPlugin.Commands.AdminVote.OfflineVoteRecovery` or `VotingPlugin.Commands.AdminVote.NameMCLikeRecovery` permission.

```text
av OfflineVoteRecovery list
av OfflineVoteRecovery <uuid|name> status
av NameMCLikeRecovery <uuid> status
```

Use a UUID if the exact stored name is ambiguous. Compare the pending batch, queued votes and completed stages with logs, economy transactions, inventory records and external command results. Legacy queues store site names without unique vote IDs. A matching prefix confirms only the sequence and count of site names. Repeated names or newly appended votes can produce the same sequence. Verify the original batch and its effects independently before removing or retrying any entries.

## Resolve a batch

1. Pause vote intake and reward processing. Let callbacks finish, stop all backends sharing the database and take a consistent backup. Bring up only the recovery server with intake and player access paused.
2. Run `status` again. The single-use preview expires after five minutes. If the queue changes, inspect it again.
3. Run `av OfflineVoteRecovery <uuid|name> <action> [token]`. The same console can omit the token after previewing. Choose the action using the evidence below.

| Evidence | Action | Result |
| --- | --- | --- |
| Some effects ran or the result is uncertain | `partial` or `unknown` | Keeps the batch quarantined. Confirm this before supplying only verified missing effects manually. |
| All effects are accounted for | `delivered` | Removes the reviewed queue prefix and marker. Later votes remain queued. |
| No effects ran | `retry` | Clears the marker and retains the votes for normal processing. Completed stages prevent whole-batch retry. |
| An audit confirms the original prefix was already removed | `already-cleared` | Removes an orphaned marker. A different queue alone is insufficient evidence. |

For example, if status shows 36 pending out of 144 queued and independent records confirm the original 36 are still at the front and were fully delivered, resolving the original prefix leaves 108 later votes. If the evidence is inconclusive, keep all 144 queued and the batch quarantined. Never clear the entire queue to resolve that batch.

For NameMC use `av NameMCLikeRecovery <uuid> delivered <token>` or `av NameMCLikeRecovery <uuid> retry <token>`. The token is mandatory. Leave uncertain deliveries pending.

On shared storage the first mutation request prompts for confirmation without changing data. After verifying other writers are stopped, repeat the identical command from the same console within 30 seconds. Confirmation does not lock other servers. Recheck status before restoring traffic.

In **7.1.1**, these recovery commands are unavailable. Preserve the original data and review delivery records before any manual grants.

See [recovery details for 7.2](https://github.com/BenCodez/VotingPlugin/blob/7.2/docs/reward-recovery.md), [offline vote limits](/votingplugin/offline-vote-limits) and [proxy delivery](/votingplugin/proxy-vote-recovery).
