---
title: PlaceHolderAPI placeholders
description: ''
published: true
date: '2026-10-31T01:17:38.643Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:20.126Z'
---

# 🧩 PlaceholderAPI Support

VotingPlugin provides full **PlaceholderAPI** integration for use in other plugins (scoreboards, menus, holograms, etc.).  
Install **PlaceholderAPI** and then install the VotingPlugin expansion.

---

## ℹ️ Placeholder Behavior

| Output | Meaning |
|---|---|
| **No player** | Placeholder was used without a valid player context |
| **..** | Value not cached yet — should return once cache updates |
| **.** or **...** | Placeholder not cached for the specific player (rare) |

### Inside VotingPlugin reward outputs

PlaceholderAPI expansion is output-path specific in VotingPlugin 7.2:

- player `Messages` pass their final text through PlaceholderAPI;
- reward `ActionBar.Message` and `BossBar.Message` do not have a dedicated PlaceholderAPI pass;
- with the release default JavaScript engine disabled, `%votingplugin_*%` expansion placeholders normally remain literal in those action-bar and boss-bar messages;
- reward-local replacements such as `%player%` still work where the reward handler supplies them.

Enabling JavaScript can incidentally change that processing path, but do not enable the JavaScript engine solely as a PlaceholderAPI workaround.

---

## ⚙️ Placeholder Controls

You can modify placeholder behavior using suffixes:

| Suffix | Effect |
|---|---|
| `_process` | Processes the placeholder when no cached result is available; an existing cached result can still be returned. *(Use only asynchronously.)* |
| `_nocache` | Bypasses the placeholder-result cache and calls the matching placeholder directly. *(Use only asynchronously.)* |

These suffixes are available in VotingPlugin 7.2. Neither guarantees a fresh
storage query: the matching placeholder can still read cached user data or
precomputed totals and leaderboard data. Do not use a suffix as a substitute
for diagnosing stale underlying data.

---

## 🧩 Configuration Example (`Config.yml`)

```yaml
# ---------------------------------------
# PlaceholderAPI Placeholder Settings
# ---------------------------------------

# When enabled, the command /vote setprimaryaccount (playername)
# will appear after restart.
# The primary account is used instead of the player’s account
# to fetch placeholders and vote reminders (useful for alts).
UsePrimaryAccountForPlaceholders: false

# Cache levels:
# AUTO - Auto-select placeholders; online-player caching (recommended)
# AUTOALL - Auto-select placeholders; retain offline-player cache entries
# SPECIFIC - Cache listed placeholders for online players
# SPECIFICALL - Cache listed placeholders; retain offline-player cache entries
# NONE - Disable caching entirely
PlaceholderCacheLevel: AUTO

# Placeholders to always cache
# Use for placeholders that appear frequently (like on scoreboards)
# Remove "votingplugin_" prefix from listed placeholders
CachedPlaceholders: []
# - Total_AllTime
```

All five modes are accepted by VotingPlugin 7.2. The `ALL` variants retain
cached player entries after logout; they do not force live processing on every
request or mean a value is already cached. `AUTO` is the release default.

---

## 🔍 View Placeholders In-Game

- `/av placeholders` — shows all available placeholders  
- `/av placeholdersplayer (player)` — shows live values for a player

---

## 🧩 Tokens used below

Some placeholders take a dynamic segment:

- `VOTESITE` → the configured vote site name (example: `pmc`, `worldsite`, `guiadd`)
- `VOTEMILESTONE` → the VoteMilestone **group** name (example: `default`, `legacy_cumulative`)

---

## Date event placeholders in 7.2+

For the [winter_drive example](/votingplugin/votemilestones#date-events-in-72), use these snapshots. Handle `loading`, `remote`, `unavailable` and `invalid` separately from a numeric zero.

| Placeholder | Value |
| --- | --- |
| `%votingplugin_DateVoteMilestones_votes_winter_drive%` | Counted event votes |
| `%votingplugin_DateVoteMilestones_next_winter_drive%` | Next threshold |
| `%votingplugin_DateVoteMilestones_status_winter_drive%` | Event status |
| `%votingplugin_DateVoteMilestones_award_10_winter_drive%` | Award state at ten votes |

## 📜 Full Placeholder List

| Placeholder | Description |
|---|---|
| `%votingplugin_total%` | Month total |
| `%votingplugin_alltimetotal%` | All-time total |
| `%votingplugin_lastmonthtotal%` | Last month total |
| `%votingplugin_disablebroadcast%` | Returns true/false if user has broadcast disabled |
| `%votingplugin_canlike_namemc%` | Returns `Complete` if the player has claimed the NameMC like reward; otherwise returns `Incomplete` |
| `%votingplugin_total_alltime%` | User total for AllTime |
| `%votingplugin_total_monthly%` | User total for Monthly |
| `%votingplugin_total_weekly%` | User total for Weekly |
| `%votingplugin_total_daily%` | User total for Daily |
| `%votingplugin_bestdailytotal%` | Best daily total |
| `%votingplugin_bestweeklytotal%` | Best weekly total |
| `%votingplugin_bestmonthlytotal%` | Best monthly total |
| `%votingplugin_dailyvotestreak%` | Current legacy daily streak |
| `%votingplugin_weeklyvotestreak%` | Current legacy weekly streak |
| `%votingplugin_monthvotestreak%` | Current legacy monthly streak |
| `%votingplugin_bestdailyvotestreak%` | Best legacy daily streak |
| `%votingplugin_bestweeklyvotestreak%` | Best legacy weekly streak |
| `%votingplugin_bestmonthvotestreak%` | Best legacy monthly streak |
| `%votingplugin_votestreakamount_<id>%` | In 7.2+, current amount for a streak ID or progress group |
| `%votingplugin_votestreakbestamount_<id>%` | In 7.2+, best amount for that streak ID or group |
| `%votingplugin_points%` | User points |
| `%votingplugin_points_format%` | User points (formatted) |
| `%votingplugin_canvote%` | Return true/false if player can vote on all sites |
| `%votingplugin_canvotesites%` | Return number of votesites available |
| `%votingplugin_next_anysite%` | How long until user can vote on anysite |
| `%votingplugin_sitesavailable%` | Get number of sites available to be voted on |
| `%votingplugin_sitesavailabletotal%` | Get total number of sites available to be voted on |

For example, use `%votingplugin_votestreakamount_DailyVoting%` for the configured `DailyVoting` group. Legacy period placeholders still show separate counters. In **7.1.1**, inspect configured groups with the [streak status command](/votingplugin/votestreak-system).

### VoteSite placeholders (per-site)

| Placeholder | Description |
|---|---|
| `%votingplugin_next_VOTESITE%` | How long until user can vote on `VOTESITE` |
| `%votingplugin_last_VOTESITE%` | How long ago user voted on `VOTESITE` |
| `%votingplugin_canvote_VOTESITE%` | Whether or not player can vote on `VOTESITE` |

### Top voter placeholders

| Placeholder | Description |
|---|---|
| `%votingplugin_top_all_position%` | Get user top voter position |
| `%votingplugin_top_month_position%` | Get user's current top voter position |
| `%votingplugin_top_lastmonth_position%` | Get user top voter position for lastmonth |
| `%votingplugin_top_week_position%` | Get user top voter position |
| `%votingplugin_top_daily_position%` | Get user top voter position |
| `%votingplugin_top_allvotes_#%` | Get user votes at position `#` in top voter |
| `%votingplugin_top_all_#%` | Get username at position `#` in top voter |
| `%votingplugin_top_lastmonth_#%` | Get user at position `#` in last month top voter |
| `%votingplugin_top_lastmonthvotes_#%` | Get user votes at position `#` in last month top voter |
| `%votingplugin_top_month_#%` | Get username at position `#` in top voter |
| `%votingplugin_top_monthvotes_#%` | Get user votes at position `#` in top voter |
| `%votingplugin_top_week_#%` | Get username at position `#` in top voter |
| `%votingplugin_top_weekvotes_#%` | Get user votes at position `#` in top voter |
| `%votingplugin_top_daily_#%` | Get username at position `#` in top voter |
| `%votingplugin_top_dailyvotes_#%` | Get user votes at position `#` in top voter |

### Points placeholder with parameter

| Placeholder | Description |
|---|---|
| `%votingplugin_enoughpoints_#%` | Return true/false if player has said points |

### VoteMilestone placeholders

| Placeholder | Description |
|---|---|
| `%votingplugin_votemilestonenext%` | Next VoteMilestone value for default group |
| `%votingplugin_votemilestonelast%` | Last achieved VoteMilestone value for default group |
| `%votingplugin_votemilestonevotesuntilnext%` | Votes until next VoteMilestone for default group |
| `%votingplugin_votemilestonenext_VOTEMILESTONE%` | Next VoteMilestone value for group `VOTEMILESTONE` |
| `%votingplugin_votemilestonelast_VOTEMILESTONE%` | Last achieved VoteMilestone value for group `VOTEMILESTONE` |
| `%votingplugin_votemilestonevotesuntilnext_VOTEMILESTONE%` | Votes until next VoteMilestone for group `VOTEMILESTONE` |

### VoteParty placeholders

| Placeholder | Description |
|---|---|
| `%votingplugin_votepartycontributedvotes%` | See vote party placeholders contributed |
| `%votingplugin_votepartyvotescurrent%` | Current amount of voteparty votes |
| `%votingplugin_votepartyvotesneeded%` | Voteparty votes needed |
| `%votingplugin_votepartyvotesrequired%` | Amount of votes needed for voteparty |
| `%votingplugin_bungeevotepartyvotescurrent%` | Current amount of bungee voteparty votes |
| `%votingplugin_bungeevotepartyvotesneeded%` | Voteparty bungee votes needed |
| `%votingplugin_bungeevotepartyvotesrequired%` | Amount of votes needed for bungee voteparty |

### Global totals and resets

| Placeholder | Description |
|---|---|
| `%votingplugin_globalmonthtotal%` | Global month total |
| `%votingplugin_globalalltimetotal%` | Global alltime total |
| `%votingplugin_globalweeklytotal%` | Global weekly total |
| `%votingplugin_globaldailytotal%` | Global daily total |
| `%votingplugin_timeuntildayreset%` | Time until plugin time day changes |
| `%votingplugin_timeuntilweekreset%` | Time until plugin time week changes |
| `%votingplugin_timeuntilmonthreset%` | Time until plugin time month changes |

---

> 🧠 **Performance tip:**  
> Use caching (`AUTO` or `SPECIFIC`) for placeholders displayed frequently (like scoreboards).  
> The `_process` or `_nocache` suffixes should only be used on async operations.

