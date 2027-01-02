---
title: VoteMilestones
description: ''
published: true
date: '2026-08-12T02:29:13.978Z'
tags: []
editor: markdown
dateCreated: '2026-01-26T02:35:50.692Z'
---

# VoteMilestones

VoteMilestones allow you to run rewards when a player’s **vote totals, points, or site counts** reach specific conditions.

This system replaces legacy milestone systems such as `FirstVote`, `Cumulative`, and `MileStones`. VotingPlugin 7.2 remains backward-compatible by compiling legacy sections into runtime milestones when the configuration loads.

This page explains **how VoteMilestones really work**, followed by **lots of real examples**.

---

## Checking an edited total in 7.2+

On a standalone server, wait for a manual total edit to finish, then use `/av votemilestone check Alex` (short form `/av vm check Alex`). This requires `VotingPlugin.Commands.AdminVote.VoteMilestone.Check` or `VotingPlugin.Admin`.

**This can pay rewards.** The check uses the current all-time, daily, weekly and monthly totals, including legacy `MileStones`. It respects configured thresholds, groups and limits. It does not replay missed votes. With `Limit: NONE`, repeating a check at the same eligible total can pay again. Proxy mode refuses the check. Points, cumulative rewards, first votes, site completion, streaks, parties and date events are outside its scope.

## Date events in 7.2+

Use `DateVoteMilestones` in `SpecialRewards.yml` to count eligible votes during a fixed event independently of lifetime and monthly totals. The bundled example is disabled. For a standalone event, choose your own dates and add a unique ID under the existing section.

```yaml
DateVoteMilestones:
  winter_drive:
    Enabled: true
    CountFakeVotes: false
    DisplayName: 'Winter drive'
    Start: '2027-01-01T00:00:00'
    End: '2027-02-01T00:00:00'
    Timezone: 'UTC'
    AccountingServer: ''
    VoteSites: []
    Milestones:
      TenVotes:
        Enabled: true
        At: 10
        Rewards:
          Messages:
            Player: '&aThanks for ten winter votes!'
```

The start is inclusive and the end is exclusive. This event counts all configured sites throughout January UTC. To restrict it, list the keys from `VoteSites.yml`. The example excludes fake votes explicitly because `CountFakeVotes` defaults to `true`.

On a proxy network, an empty `AccountingServer` disables new event counting. Choose one backend and put its exact, case-sensitive `Server` name from `BungeeSettings.yml` in every participating configuration. Use identified all-server delivery and matching reward definitions. Back up the event ledger on its owner. Changing the owner does not move that data.

After reloading, open `/vote dateevents` or inspect progress with `/av DateVoteMilestone Status Alex winter_drive`. Check one eligible vote during the event and confirm the count increases once. After counting starts, use a new event ID for changes to dates, timezone, site filters, owner or thresholds. Preserve the original ledger and queued reward definitions.

In **7.2+**, use `/av DVM Preview Alex winter_drive` to inspect without paying rewards. See [date event commands and permissions](/votingplugin/commands-permissions) for count edits, forced grants and the duplicate payment risk of `ForceNoLimits`.

## Where VoteMilestones are configured

Regular milestones and their group options belong in the following file. The separate `DateVoteMilestones` section shown above goes at the same level as `VoteMilestones`.

```
plugins/VotingPlugin/SpecialRewards.yml
```

Use these two root sections for regular milestones.

```yml
VoteMilestonesOptions:
VoteMilestones:
```

---

## How VoteMilestones work

On **every vote**, VotingPlugin:

1. Updates the relevant total (votes, points, sites, etc.)
2. Evaluates **all VoteMilestones**
3. Determines which milestones match
4. Applies **group selection rules**
5. Applies **limits** (cooldowns / windows)
6. Executes rewards

VoteMilestones are **not automatically one-time** unless you use a `Limit`.

---

## VoteMilestonesOptions (group selection)

Groups control **how many milestones can trigger per vote**.

```yml
VoteMilestonesOptions:
  Groups:
    Default: ALL
    RankRewards: HIGHEST
```

### Group modes

| Mode      | Meaning                                        |
| --------- | ---------------------------------------------- |
| `ALL`     | All matching milestones in the group run       |
| `FIRST`   | Only the first matching milestone (file order) |
| `HIGHEST` | Only the “best” milestone runs                 |

**HIGHEST rules**

1. `At` milestones beat `Every`
2. Higher matched value wins
3. Earlier file order breaks ties

If a milestone has **no Group**, it automatically uses `Default`.

---

## VoteMilestone fields

Basic structure:

```yml
VoteMilestones:
  ExampleId:
    Enabled: true
    Total: ALLTIME_VOTES
    At: 100
    Group: Default
    Limit:
      Type: NONE
    Rewards:
      Commands:
        - "say %player% hit %amount%"
```

### Core keys

| Key       | Purpose                                |
| --------- | -------------------------------------- |
| `Enabled` | Enable/disable milestone               |
| `Total`   | What value is checked                  |
| `At`      | Exact totals (supports ranges & lists) |
| `Every`   | Repeating trigger                      |
| `Group`   | Group selection bucket                 |
| `Limit`   | Prevents re-triggering                 |
| `Rewards` | What runs when matched                 |

---

## Supported totals (`Total:`)

| Value            | Meaning                  |
| ---------------- | ------------------------ |
| `ALLTIME_VOTES`  | Lifetime votes           |
| `DAILY_VOTES`    | Votes today              |
| `WEEKLY_VOTES`   | Votes this week          |
| `MONTHLY_VOTES`  | Votes this month         |
| `POINTS`         | Vote points              |
| `ALLSITES_TODAY` | Unique sites voted today |

Friendly aliases like `AllTime`, `Daily`, `Weekly`, `Monthly`, and `Points` also work.

---

## Triggers: `At` vs `Every`

### `Every` (multiples)

```yml
Every: 25
```

Triggers when the total is divisible by 25 (25, 50, 75, …)

---

### `At` (exact totals)

#### Single value

```yml
At: 50
```

#### List

```yml
At:
  - 25
  - 50
  - 100
```

#### Ranges (with optional steps)

```yml
At:
  - "10..100 step 10"
  - "250..500 step 50"
```

Ranges are expanded safely and automatically.

---

## Limits

Limits control **how often** a milestone can trigger.

```yml
Limit:
  Type: COOLDOWN
  Duration: 12h
```

### Limit types

| Type           | Behavior          |
| -------------- | ----------------- |
| `NONE`         | No limit          |
| `WINDOW_DAY`   | Once per day      |
| `WINDOW_WEEK`  | Once per week     |
| `WINDOW_MONTH` | Once per month    |
| `COOLDOWN`     | Once per duration |

Duration supports:

```
30m, 12h, 1d, 2w, 1mo
```

---

## Examples

---

### Example: First-ever vote

```yml
VoteMilestones:
  FirstVote:
    Enabled: true
    Total: ALLTIME_VOTES
    At: 1
    Rewards:
      Messages:
        Player: "&aThanks for your first vote!"
      Commands:
        - "eco give %player% 100"
```

---

### Example: First vote of the day

```yml
VoteMilestones:
  FirstVoteToday:
    Enabled: true
    Total: DAILY_VOTES
    At: 1
    Rewards:
      Messages:
        Player: "&eThanks for voting today!"
```

---

### Example: Every 10 total votes

```yml
VoteMilestones:
  Every10Votes:
    Enabled: true
    Total: ALLTIME_VOTES
    Every: 10
    Rewards:
      Commands:
        - "crate give %player% vote 1"
```

---

### Example: Multiple exact milestones

```yml
VoteMilestones:
  BigMilestones:
    Enabled: true
    Total: ALLTIME_VOTES
    At:
      - 25
      - 50
      - 100
    Rewards:
      Broadcast:
        Message: "&6%player% reached %amount% total votes!"
```

---

### Example: Range + step milestones

```yml
VoteMilestones:
  SteppedMilestones:
    Enabled: true
    Total: ALLTIME_VOTES
    At:
      - "10..100 step 10"
      - "250..500 step 50"
    Rewards:
      Commands:
        - "eco give %player% %amount%"
```

---

### Example: Monthly milestone

```yml
VoteMilestones:
  Monthly50:
    Enabled: true
    Total: MONTHLY_VOTES
    At: 50
    Rewards:
      Commands:
        - "points give %player% 25"
```

---

### Example: Vote points rewards

```yml
VoteMilestones:
  PointRewards:
    Enabled: true
    Total: POINTS
    At:
      - 100
      - 500
      - 1000
    Rewards:
      Commands:
        - "lp user %player% parent add vip"
```

---

### Example: All vote sites today

```yml
VoteMilestones:
  AllSitesToday:
    Enabled: true
    Total: ALLSITES_TODAY
    At: 5
    Limit:
      Type: WINDOW_DAY
    Rewards:
      Messages:
        Player: "&aYou voted on all sites today!"
```

---

### Example: Cooldown-based milestone

```yml
VoteMilestones:
  VoteBonusCooldown:
    Enabled: true
    Total: ALLTIME_VOTES
    Every: 50
    Limit:
      Type: COOLDOWN
      Duration: 12h
    Rewards:
      Commands:
        - "eco give %player% 250"
```

---

### Example: Rank rewards (HIGHEST group)

```yml
VoteMilestonesOptions:
  Groups:
    RankRewards: HIGHEST

VoteMilestones:
  Rank50:
    Group: RankRewards
    Total: ALLTIME_VOTES
    At: 50
    Rewards:
      Commands:
        - "lp user %player% parent add bronze"

  Rank100:
    Group: RankRewards
    Total: ALLTIME_VOTES
    At: 100
    Rewards:
      Commands:
        - "lp user %player% parent add silver"
```

---

## Legacy migration

VotingPlugin 7.2 interprets the following legacy sections as runtime
milestones when `SpecialRewards.yml` loads:

```
FirstVote
FirstVoteToday
Cumulative
MileStones
AllSites
AlmostAllSites
```

This compatibility step does **not** rewrite or remove the legacy YAML. It is a
runtime mapping, not a file migration. A restart or reload therefore leaves the
old sections in `SpecialRewards.yml`.

The generated runtime mappings include:

| Legacy section | Runtime behavior |
|---|---|
| `AllSites` | `ALLSITES_TODAY` at the number of enabled vote sites, minimum 1, limited once per day |
| `AlmostAllSites` | `ALLSITES_TODAY` at one fewer than the number of enabled vote sites, minimum 1, limited once per day |

New configurations should use **VoteMilestones**. To convert an existing
configuration, back up `SpecialRewards.yml`, create an equivalent
`VoteMilestones` entry, test it, and then remove or empty the legacy reward
section. Leaving both versions configured can run both rewards when their
conditions match.

---

## Placeholders

| Placeholder       | Meaning                 |
| ----------------- | ----------------------- |
| `%player%`        | Player name             |
| `%amount%`        | Matched milestone value |
| `%total%`         | Same as amount          |
| `%votemilestone%` | Milestone ID            |
| `%total_type%`    | Total type enum         |

