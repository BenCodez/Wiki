---
title: Offline Vote Limits
description: Limit queued backend rewards per player and vote site
published: true
date: '2027-01-02T02:00:00.000Z'
tags: []
editor: markdown
dateCreated: '2027-01-02T02:00:00.000Z'
---

# Offline Vote Limits

Use `OfflineVotesLimit` in the backend `Config.yml` to cap how many votes the backend queues locally for each player and site. The feature is disabled by default. To keep up to five per site, edit the existing section.

```yaml
OfflineVotesLimit:
  Enabled: true
  Amount: 5
```

In **7.2+**, votes forwarded by VotingPlugin on BungeeCord or Velocity bypass this local queue. `OfflineVotesLimit` does not limit those votes or the proxy backlog. See [proxy recovery](/votingplugin/proxy-vote-recovery).

For locally queued votes, the backend checks the existing count for that player and site before adding another offline entry. Five votes from site A leave room for five from site B. A sixth vote from A does not replace an earlier entry. Normal accounting rules still apply, so totals can exceed the number of queued rewards.

- Votes that deliver immediately bypass this queue. Review offline reward settings before testing.
- To control how soon a player can vote again, use [vote delays](/votingplugin/service-sites). To pay once for a replay batch, see [AnySiteRewards](/votingplugin/where-to-set-rewards).

## Verify the limit

On a standalone test server, set `Amount: 1`, reload and use a known offline player. Send two eligible votes for one site and one for another, respecting the sites' delays. With per-vote rewards queued until login, expect one queued reward per site. Check the debug log for `offline vote limit reached`. Restore your intended limit after testing.

[Backend queue decision in 7.2](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/java/com/bencodez/votingplugin/core/vote/SharedVoteProcessor.java)
