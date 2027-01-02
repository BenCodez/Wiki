---
title: Special Rewards
description: >-
  Configure milestones, streaks, vote parties, NameMC rewards, and top voter
  awards
published: true
date: '2026-09-17T02:00:48.577Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:26.142Z'
---

# Special Rewards

> In **7.2+**, configure optional [date events](/votingplugin/votemilestones) separately from regular milestones. Use `%votes%` for the number of votes in an [AnySite batch](/votingplugin/where-to-set-rewards).
{.is-info}

`SpecialRewards.yml` contains rewards that are not tied to one individual vote site. The current systems are:

| Section | Purpose |
|---|---|
| `VoteMilestones` | Reward exact totals, ranges, or repeating vote/point totals |
| `VoteMilestonesOptions` | Control how matched milestones are selected within groups |
| `VoteParty` | Run global and per-player rewards after a network/server vote target |
| `VoteStreaks` | Reward consecutive daily, weekly, or monthly voting progress |
| `NameMCLikeReward` | Reward players after VotingPlugin confirms a NameMC server like |
| `MonthlyAwards`, `WeeklyAwards`, `DailyAwards` | Reward the matching top voter positions |

See the [VotingPlugin 7.2 `SpecialRewards.yml`](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/resources/SpecialRewards.yml) for release defaults and examples.

## VoteMilestones

`VoteMilestones` is the recommended replacement for the old first-vote, all-sites, cumulative, and milestone sections.

```yaml
VoteMilestones:
  FirstVote:
    Enabled: true
    Total: AllTime
    At: 1
    Rewards:
      Messages:
        Player: "&aThanks for your first vote!"

  Every25Votes:
    Enabled: true
    Total: ALLTIME_VOTES
    Every: 25
    Rewards:
      Commands:
      - "give %player% diamond 1"
```

Milestones can use exact values, lists, ranges, repeating `Every` values, limits, and selection groups. See [VoteMilestones](/VotingPlugin/VoteMilestones) for the complete system.

To reward voting on every configured site in a day, use the `ALLSITES_TODAY` total and set `At` to the number of enabled vote sites.

## VoteStreaks

`VoteStreaks` is the current streak system. Each definition has a stable ID, period type, vote requirement, missed-period rules, recurrence behavior, and rewards.

```yaml
VoteStreaks:
  DailyVote:
    Type: DAILY
    Enabled: true
    Requirements:
      Amount: 3
      VotesRequired: 1
    AllowMissedAmount: 0
    AllowMissedPeriod: 3
    Recurring: true
    Rewards:
      Messages:
        Player: "&aYou completed a three-day voting streak!"
```

Changing a streak ID disconnects it from progress stored under the previous ID. On proxy networks, use the same ID for shared progress or different IDs for independent server progress.

Progress groups can share one progress definition across multiple reward milestones and can run `LostRewards` when established progress is lost. See [VoteStreak System](/VotingPlugin/VoteStreak-System) for the full reference and migration guidance.

## VoteParty

`VoteParty` counts votes toward a shared target. It supports:

- fixed or increasing vote requirements
- all-player or voters-only rewards
- online-only delivery
- daily, weekly, or monthly resets
- reminders as the target approaches
- global commands that run once
- normal per-player rewards

Review reward-forwarding settings before enabling a vote party on a proxy network so the same party is not executed more than intended.

## NameMCLikeReward

```yaml
NameMCLikeReward:
  Enabled: false
  Url: "play.example.com"
  CheckIntervalMinutes: 10
  Rewards:
    Messages:
      Player: "&aThanks for liking the server on NameMC!"
```

Set `Url` to the server address used on NameMC. VotingPlugin checks eligible players at the configured interval and runs the standard reward section after confirmation.

## Top voter awards

Enable the period you use and define rewards by placement:

```yaml
EnableMonthlyAwards: true
MonthlyAwards:
  1:
    Rewards:
      Messages:
        Player: "&aYou came in first place in %TopVoter%!"
```

In VotingPlugin 7.2, daily and weekly awards use the corresponding loaded rankings. If you set `EnableDailyRewards: true` or `EnableWeeklyAwards: true` in `SpecialRewards.yml`, also set `LoadTopVoter.Daily` or `LoadTopVoter.Weekly`, respectively, to `true` in `Config.yml`.

Monthly awards normally need `LoadTopVoter.Monthly: true`. If you already use `UseMonthDateTotalsAsPrimaryTotal: true` with `StoreMonthTotalsWithDate: true`, monthly awards instead calculate the rankings from the completed month's stored totals. See [Month Date Totals](/votingplugin/month-date-totals) before changing how monthly totals are stored. Test award eligibility separately when using date-based totals; the live leaderboard is not a preview of those awards.

## Legacy sections

These sections are deprecated and retained only for compatibility/reference:

- `FirstVote`
- `FirstVoteToday`
- `AllSites`
- `AlmostAllSites`
- `Cumulative`
- `MileStones`
- `VoteStreak`

Existing `AlmostAllSites` configurations are compiled at load time as an `ALLSITES_TODAY` milestone at one fewer than the number of **enabled** vote sites (minimum 1), with a once-per-day limit. This is an in-memory compatibility mapping; VotingPlugin does not rewrite `SpecialRewards.yml`.

Use `VoteMilestones` for new count-based rewards and `VoteStreaks` for current streak behavior. Do not add new configurations using the legacy sections, and remove or empty a legacy section after manually replacing and testing it so the old and new rewards do not both run.

To disable a reward section, set it to `{}` or remove it. Example:

```yaml
FirstVote: {}
```

