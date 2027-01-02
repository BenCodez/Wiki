---
title: Commands & Permissions
description: VotingPlugin 7.2 player, administrator and proxy commands, permissions and aliases
published: true
date: '2026-10-28T01:53:12.786Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:03.502Z'
---

# Commands and Permissions

## Primary commands and optional aliases

> In **7.2+**, disabling optional aliases releases their command names at startup. In **7.1.1**, `LoadCommandAliases: false` skips wiring alias executors but leaves declarations registered.
{.is-warning}

### Player command settings in 7.2+

The examples use the default `/vote` root. If you rename it, use the configured name for player subcommands.

The backend defaults in `Config.yml` preserve the usual command name.

```yaml
VoteCommandEnabled: true
VoteCommandName: vote
```

To use `/voting` and `/voting gui`, set `VoteCommandName: voting` without a slash. Fully restart the server, check for conflicts with other plugins and update any menu commands or signs you maintain.

Setting `VoteCommandEnabled: false` unregisters the player root, standalone player commands and aliases such as `/votegui` and `/vgui`, and their namespaced forms. `LoadCommandAliases: true` does not keep them available. `/adminvote` and `/av` remain available. Restart the server for the change to take effect.

| Default command | Permission | Purpose |
| --- | --- | --- |
| `/vote streaks` | `VotingPlugin.Commands.Vote.Streaks` | Open the read-only [streak menu](/votingplugin/votestreak-system). |
| `/vote dateevents` | `VotingPlugin.Commands.Vote.DateEvents` | Browse event progress and thresholds. |
| `/av votemilestone check <player>` or `/av vm check <player>` | `VotingPlugin.Commands.AdminVote.VoteMilestone.Check` | Evaluate stored totals on standalone servers. Can **grant rewards**. |
| `/vote togglereminders` | `VotingPlugin.Commands.Vote.ToggleReminders` | Toggle personal [vote reminders](/votingplugin/votereminders). |
| `/av changebedrockprefix <old> <new>` | `VotingPlugin.Commands.AdminVote.ChangeBedrockPrefix` | [Update Floodgate names](/votingplugin/bedrock-player-support). |
| `av OfflineVoteRecovery list` or `av OfflineVoteRecovery <player> status` | `VotingPlugin.Commands.AdminVote.OfflineVoteRecovery` | Inspect interrupted offline batches from the console. |
| `av NameMCLikeRecovery <uuid> status` | `VotingPlugin.Commands.AdminVote.NameMCLikeRecovery` | Inspect an interrupted NameMC reward from the console. |

See [Offline Reward Recovery](/votingplugin/offline-reward-recovery) before resolving a batch. For date events, use `/av DateVoteMilestone` or `/av DVM` followed by an action below. Each action requires `VotingPlugin.Commands.AdminVote.DateVoteMilestone.<action>` or `VotingPlugin.Admin`.

| Action and arguments | Effect |
| --- | --- |
| `Status <player-id> <event>` or `Preview <player-id> <event>` | Inspect progress without submitting rewards. |
| `SetVotes <player-id> <event> <count>` | Set 0–4096 votes while preserving receipts and prior reward decisions. |
| `Force <player-id> <event> <milestone>` | Submit the selected reward while respecting prior submissions. |
| `ForceNoLimits <player-id> <event> <milestone>` | Can repeat submitted rewards. Uncertain reservations remain blocked. |

See [date event configuration](/votingplugin/votemilestones) before changing counts.

### Default commands and aliases

With the default settings, VotingPlugin registers these primary commands:

- `/vote`
- `/adminvote`
- `/av`

On Spigot or Paper, a server owner who needs another plugin to handle `/vote`
can redirect that label in the server-root `commands.yml`; this works in release
7.2 and does not require disabling VotingPlugin. Use the other plugin's
namespaced command so the target is unambiguous:

```yaml
aliases:
  vote:
    - 'otherplugin:vote $1-'
```

Replace `otherplugin:vote` with the target shown by `/help`. Fully restart the
server after editing `commands.yml`. This legacy alias mechanism does not
provide modern tab completion or permission handling; see the
[Paper `commands.yml` reference](https://docs.papermc.io/paper/reference/bukkit-commands-configuration/).

`Config.yml` controls the additional convenience commands and aliases declared
by VotingPlugin:

```yaml
# Load commands such as /votegui, /vgui, /adminvotereload, and /avreload
# Requires a full restart to take effect
LoadCommandAliases: true
```

In 7.2+, set `LoadCommandAliases: false` and
fully restart the server when those command names should be available to other
plugins. VotingPlugin unregisters its optional command declarations and their
short aliases. Use `/av reload` for administrator reloads. If the player root is enabled, use `/vote gui` or the equivalent under your configured root.

If startup logs `Unable to unregister disabled command aliases`, the server's
command-map implementation prevented VotingPlugin from releasing them. Check
the complete warning and any command conflicts before assuming another plugin
can claim those names.

## Generated command reference

This reference covers the built-in commands in **VotingPlugin 7.2**, including conditional registrations and commands supplied by AdvancedCore. Use `/av perms` or `/av permsplayer <player>` to check a running server. Append a page number to either command for more results.

### Reading the reference

- Replace arguments in parentheses with values. A slash within a word separates aliases. For example, use `/av vm check Alex` or `/av votemilestone check Alex`. Use `/adminvote` in place of `/av` if preferred.
- The first permission is the command node. After `|` comes the parent group wired by the loader. For example, `VotingPlugin.Commands.Vote.Points|VotingPlugin.Player` means you can grant the specific node for points or use the broader player group.
- With `MultiplePermissionsCheck: false`, ordinary handlers check the first node. Bukkit can supply it through the parent. Enabling multiple checks lets handlers test either listed node directly. Date-event administration and `/av edit bungeesettings` explicitly accept the administrator alternative.
- `DisabledDefaultPermissions` removes the player-group alternative for matching commands. `DisabledCommands` removes matching player handlers. Custom commands use the administrator's configured arguments and permissions. Check `Config.yml` if a command differs from this list.
- Console examples omit the leading slash. Commands marked **Player only** require a player. Other restrictions, such as having a configured vote site or a connected database, still apply.

**In 7.2+**, `/vote streaks` opens the configured progression menu and `/vote streak` shows legacy counters. Use [date events](/votingplugin/votemilestones) for a limited voting period. Keep [recovery commands](/votingplugin/offline-reward-recovery) separate from commands that issue new rewards.

### Player commands

```text
/vote
  VotingPlugin.Commands.Vote|VotingPlugin.Player
  Open the configured vote GUI or show voting URLs

/vote Best
  VotingPlugin.Commands.Vote.Best|VotingPlugin.Player
  Player only. View your best voting

/vote Best (player)
  VotingPlugin.Commands.Vote.Best.Other|VotingPlugin.Mod
  View someone's best voting

/vote Choices
  VotingPlugin.Choices|VotingPlugin.Player
  Player only. Open the choice reward menu

/vote Choices SetPreference (ChoiceReward)
  VotingPlugin.ChoicesPreference|VotingPlugin.Player
  Player only. Choose a reward preference

/vote Choices SetPreference (ChoiceReward) (String)
  VotingPlugin.ChoicesPreference|VotingPlugin.Player
  Player only. Choose a reward preference

/vote DateEvents
  VotingPlugin.Commands.Vote.DateEvents|VotingPlugin.Player
  Player only. View date-window vote milestone progress

/vote GivePoints <player> <number>
  VotingPlugin.Commands.Vote.GivePoints
  Player only. Transfer your own points to another player.
  Set AllowVotePointTransfers: true in Config.yml
  and restart the server to register the command. The default is false.

/vote GUI
  VotingPlugin.Commands.Vote.GUI|VotingPlugin.Player
  Player only. Open VoteGUI

/vote GUI (player)
  VotingPlugin.Commands.Vote.GUI.Other|VotingPlugin.Mod
  Player only. Open VoteGUI

/vote Help/?
  VotingPlugin.Commands.Vote.Help|VotingPlugin.Player
  View help page

/vote Help/? (number)
  VotingPlugin.Commands.Vote.Help|VotingPlugin.Player
  View help page

/vote Last
  VotingPlugin.Commands.Vote.Last|VotingPlugin.Player
  Player only. See your last votes

/vote Last (player)
  VotingPlugin.Commands.Vote.Last.Other|VotingPlugin.Mod
  View another player's last votes

/vote LastMonthTop
  VotingPlugin.Commands.Vote.LastMonthTop|VotingPlugin.Player
  Player only. Show last month’s rankings when the last-month GUI or DEV debug mode is enabled

/vote List/All
  VotingPlugin.Commands.Vote.List|VotingPlugin.Player
  See voting URLs

/vote Next
  VotingPlugin.Commands.Vote.Next|VotingPlugin.Player
  Player only. See your next votes

/vote Next (player)
  VotingPlugin.Commands.Vote.Next.Other|VotingPlugin.Mod
  View another player's next votes

/vote Party
  VotingPlugin.Commands.Vote.Party|VotingPlugin.Player
  View current amount of votes and how many more needed

/vote Points
  VotingPlugin.Commands.Vote.Points|VotingPlugin.Player
  Player only. View your points

/vote Points (player)
  VotingPlugin.Commands.Vote.Points.Other|VotingPlugin.Mod
  View another player's points

/vote PreviousMonthsTotals
  VotingPlugin.Commands.Vote.PreviousMonthsTotals
  Player only. Show historical rankings with StoreMonthTotalsWithDate or DEV debug mode

/vote Shop
  VotingPlugin.Commands.Vote.Shop|VotingPlugin.Player
  Player only. Open VoteShop GUI

/vote Shop (item)
  VotingPlugin.Commands.Vote.Shop|VotingPlugin.Player
  Player only. Purchase the specified VoteShop item

/vote Streak
  VotingPlugin.Commands.Vote.Streak|VotingPlugin.Player
  Player only. View your voting streak

/vote Streak (player)
  VotingPlugin.Commands.Vote.Streak.Other|VotingPlugin.Mod
  View someone's voting streak

/vote Streaks
  VotingPlugin.Commands.Vote.Streaks|VotingPlugin.Player
  Player only. View your vote streak progression

/vote Today
  VotingPlugin.Commands.Vote.Today|VotingPlugin.Player
  View players who voted today

/vote Today (number)
  VotingPlugin.Commands.Vote.Today|VotingPlugin.Player
  Open page of who Voted Today

/vote ToggleBroadcast
  VotingPlugin.Commands.Vote.ToggleBroadcast|VotingPlugin.Player
  Player only. Toggle whether or not you will receive vote broadcasts

/vote ToggleReminders
  VotingPlugin.Commands.Vote.ToggleReminders|VotingPlugin.Player
  Player only. Enable/disable vote reminders

/vote Top
  VotingPlugin.Commands.Vote.Top|VotingPlugin.Player
  Open list of Top Voters

/vote Top (number)
  VotingPlugin.Commands.Vote.Top|VotingPlugin.Player
  Open page of Top Voters

/vote Top All
  VotingPlugin.Commands.Vote.Top.All|VotingPlugin.Player
  Open page of Top Voters

/vote Top All (number)
  VotingPlugin.Commands.Vote.Top.All|VotingPlugin.Player
  Open page of Top Voters

/vote Top Daily
  VotingPlugin.Commands.Vote.Top.Daily|VotingPlugin.Player
  Open page of Top Voters

/vote Top Daily (number)
  VotingPlugin.Commands.Vote.Top.Daily|VotingPlugin.Player
  Open page of Top Voters

/vote Top Monthly
  VotingPlugin.Commands.Vote.Top.Monthly|VotingPlugin.Player
  Open page of Top Voters

/vote Top Monthly (number)
  VotingPlugin.Commands.Vote.Top.Monthly|VotingPlugin.Player
  Open page of Top Voters

/vote Top Weekly
  VotingPlugin.Commands.Vote.Top.Weekly|VotingPlugin.Player
  Open page of Top Voters

/vote Top Weekly (number)
  VotingPlugin.Commands.Vote.Top.Weekly|VotingPlugin.Player
  Open page of Top Voters

/vote Total
  VotingPlugin.Commands.Vote.Total|VotingPlugin.Player
  Player only. View your total votes

/vote Total (player)
  VotingPlugin.Commands.Vote.Total.Other|VotingPlugin.Mod
  View another player's vote totals

/vote Total All
  VotingPlugin.Commands.Vote.Total.All|VotingPlugin.Player
  View server total votes

/vote URL
  VotingPlugin.Commands.Vote.URL|VotingPlugin.Player
  Player only. Open VoteURL GUI

/vote URL (SiteName)
  VotingPlugin.Commands.Vote.URL.VoteSite
  Player only. Open VoteURL GUI for VoteSite
```

### Administration and setup

```text
/av
  VotingPlugin.Commands.AdminVote|VotingPlugin.Admin
  Show the hint for /adminvote help

/av BackgroundUpdate
  VotingPlugin.Commands.AdminVote.BackgroundUpdate|VotingPlugin.Admin
  Force a background update

/av ChangeBedrockPrefix (old-prefix) (new-prefix)
  VotingPlugin.Commands.AdminVote.ChangeBedrockPrefix|VotingPlugin.Admin
  Update stored Floodgate names from the old prefix to the new one

/av Config TempDebug
  VotingPlugin.Commands.AdminVote.Config.Edit|VotingPlugin.Admin
  Enable debug, effective until reload/restart

/av Config TempExtraDebug
  VotingPlugin.Commands.AdminVote.Config.Edit|VotingPlugin.Admin
  Enable extra debug, effective until reload/restart

/av CurrentPluginTime
  VotingPlugin.Commands.AdminVote.CurrentPluginTime|VotingPlugin.Admin
  Current plugin time

/av Edit BungeeSettings
  VotingPlugin.Commands.AdminVote.Edit.BungeeSettings|VotingPlugin.Admin
  Player only. Edit BungeeSettings.yml

/av Edit VoteMilestones
  VotingPlugin.Commands.AdminVote.Edit.VoteMilestones
  Player only. Edit VoteMilestones rewards

/av Edit VoteParty
  VotingPlugin.Commands.AdminVote.Edit.VoteParty
  Player only. Edit voteparty

/av Edit VoteShop
  VotingPlugin.Commands.AdminVote.Edit.VoteShop
  Player only. Edit VoteShop

/av GUI
  VotingPlugin.Commands.AdminVote.GUI|VotingPlugin.Admin
  Player only. Admin GUI

/av Help/?
  VotingPlugin.Commands.AdminVote.Help|VotingPlugin.Admin
  See this page

/av Help/? (number)
  VotingPlugin.Commands.AdminVote.Help|VotingPlugin.Admin
  See this page

/av PauseRewards
  VotingPlugin.Commands.AdminVote.PauseRewards|VotingPlugin.Admin
  Pause rewards globally

/av Perms
  VotingPlugin.Commands.AdminVote.Perms|VotingPlugin.Admin
  List permissions

/av Perms (Number)
  VotingPlugin.Commands.AdminVote.Perms|VotingPlugin.Admin
  List permissions

/av Perms (Number) (Player)
  VotingPlugin.Commands.AdminVote.Perms.Other|VotingPlugin.Admin
  List permissions from the plugin the specified player has

/av PermsDebug
  VotingPlugin.Commands.AdminVote.PermsDebug
  Generate the permission list in DEV debug mode only

/av PermsPlayer (Player)
  VotingPlugin.Commands.AdminVote.Perms.Other|VotingPlugin.Admin
  List permissions from the plugin the player has

/av PermsPlayer (Player) (Number)
  VotingPlugin.Commands.AdminVote.Perms.Other|VotingPlugin.Admin
  List permissions from the plugin the player has

/av Placeholders
  VotingPlugin.Commands.AdminVote.Placeholders|VotingPlugin.Admin
  See possible placeholderapi placeholders

/av Placeholders (player)
  VotingPlugin.Commands.AdminVote.Placeholders.Players|VotingPlugin.Admin
  See possible placeholderapi placeholders with player values

/av PlayerName (uuid)
  VotingPlugin.Commands.AdminVote.PlayerName|VotingPlugin.Admin
  View PlayerName of player

/av Reload
  VotingPlugin.Commands.AdminVote.Reload|VotingPlugin.Admin
  Reload plugin, will not reload user storage

/av ReloadAll
  VotingPlugin.Commands.AdminVote.Reload|VotingPlugin.Admin
  Reload plugin, including user storage

/av ResumeRewards
  VotingPlugin.Commands.AdminVote.ResumeRewards|VotingPlugin.Admin
  Resume rewards globally

/av Test (Player) (sitename) (number)
  VotingPlugin.Commands.AdminVote.Test|VotingPlugin.Admin
  Test voting speed, for debug

/av TestReward (Player) (reward) (number)
  VotingPlugin.Commands.AdminVote.TestReward|VotingPlugin.Admin
  Test reward speed, for debug

/av TestSpam (Player) (sitename) (number)
  VotingPlugin.Commands.AdminVote.TestSpam|VotingPlugin.Admin
  Test voting spam speed, for debug

/av UpdateCheck
  VotingPlugin.Commands.AdminVote.UpdateCheck|VotingPlugin.Admin
  Check for update

/av UUID (player)
  VotingPlugin.Commands.AdminVote.UUID|VotingPlugin.Admin
  View UUID of player

/av Version
  VotingPlugin.Commands.AdminVote.Version|VotingPlugin.Admin
  List version info
```

### Voting and vote sites

```text
/av CheckVoteCoolDownRewards
  VotingPlugin.Commands.AdminVote.VoteSite.CheckVoteCoolDownRewards|VotingPlugin.Admin
  Force check all vote cooldown rewards

/av CorrectServiceSites
  VotingPlugin.Commands.AdminVote.CorrectServiceSites|VotingPlugin.Admin
  Attempt to correct invalid service sites

/av ServiceSites/Status
  VotingPlugin.Commands.AdminVote.ServiceSites|VotingPlugin.Admin
  See a list of all service sites the server got

/av Sites
  VotingPlugin.Commands.AdminVote.Sites|VotingPlugin.Admin
  Player only. List VoteSites

/av Sites (sitename)
  VotingPlugin.Commands.AdminVote.Sites.Site|VotingPlugin.Admin
  Player only. View Site Info

/av User (Player) ForceCoolDownEndRewards (Sitename)
  VotingPlugin.Commands.AdminVote.ForceCoolDownEndRewards|VotingPlugin.Admin
  Trigger CoolDownEndRewards manually

/av User (Player) ForceVote (Sitename)
  VotingPlugin.Commands.AdminVote.Vote|VotingPlugin.Admin
  Trigger manual vote

/av User (Player) ForceVote All
  VotingPlugin.Commands.AdminVote.Vote|VotingPlugin.Admin
  Trigger manual vote

/av User (player) ResetAllVotedSites
  VotingPlugin.Commands.AdminVote.ResetAllVotedSites|VotingPlugin.Admin
  Reset the last vote for every site

/av User (player) ResetVotedSite (Sitename)
  VotingPlugin.Commands.AdminVote.ResetVotedSite|VotingPlugin.Admin
  Resets last voted for specific site

/av Vote
  VotingPlugin.Commands.AdminVote.Vote|VotingPlugin.Admin
  Manual vote syntax

/av Vote (player)
  VotingPlugin.Commands.AdminVote.Vote|VotingPlugin.Admin
  Player only. Trigger manual vote via GUI

/av Vote (player) (Sitename)
  VotingPlugin.Commands.AdminVote.Vote|VotingPlugin.Admin
  Trigger manual vote

/av Vote (player) All
  VotingPlugin.Commands.AdminVote.Vote|VotingPlugin.Admin
  Trigger manual vote

/av VoteExact (PlayerExact) (Sitename)
  VotingPlugin.Commands.AdminVote.VoteExact|VotingPlugin.Admin
  Trigger manual vote with exact player name

/av VoteLog
  VotingPlugin.Commands.AdminVote.VoteLog|VotingPlugin.Admin
  See vote logs

/av VoteLog (Number)
  VotingPlugin.Commands.AdminVote.VoteLog|VotingPlugin.Admin
  See vote logs

/av VotePresets
  VotingPlugin.Commands.AdminVote.VotePresets|VotingPlugin.Admin
  Player only. Open vote presets menu

/av VotePresets (Text)
  VotingPlugin.Commands.AdminVote.VotePresets|VotingPlugin.Admin
  Player only. Find vote preset from url

/av VoteSite (sitename) Check
  VotingPlugin.Commands.AdminVote.VoteSite.Check|VotingPlugin.Admin
  Check to see if VoteSite is valid

/av VoteSite (sitename) Create
  VotingPlugin.Commands.AdminVote.VoteSite.Edit|VotingPlugin.Admin
  Create VoteSite

/av VoteSite (sitename) SetEnabled (boolean)
  VotingPlugin.Commands.AdminVote.VoteSite.Edit|VotingPlugin.Admin
  Set VoteSite Enabled

/av VoteSite (sitename) SetPriority (number)
  VotingPlugin.Commands.AdminVote.VoteSite.Edit|VotingPlugin.Admin
  Set VoteSite Priority

/av VoteSite (sitename) SetServiceSite (string)
  VotingPlugin.Commands.AdminVote.VoteSite.Edit|VotingPlugin.Admin
  Set VoteSite ServiceSite

/av VoteSite (sitename) SetVoteDelay (TEXT)
  VotingPlugin.Commands.AdminVote.VoteSite.Edit|VotingPlugin.Admin
  Set VoteSite VoteDelay

/av VoteSite (sitename) SetVoteURL (string)
  VotingPlugin.Commands.AdminVote.VoteSite.Edit|VotingPlugin.Admin
  Set VoteSite VoteURL
```

### User totals and points

```text
av ClearTotal
  VotingPlugin.Commands.AdminVote.ClearTotal.All|VotingPlugin.Admin
  Console only. Reset vote totals for all players

/av ResetPoints
  VotingPlugin.Commands.AdminVote.ResetPoints|VotingPlugin.Admin
  Clears all points of all players

av ResetTotal (TopVoter)
  VotingPlugin.Commands.AdminVote.ResetTotal.All|VotingPlugin.Admin
  Console only. Reset daily, weekly or monthly totals for all players

/av TopPoints
  VotingPlugin.Commands.AdminVote.TopPoints|VotingPlugin.Admin
  Player only. Open the top points GUI

/av User (player) AddPoints (number)
  VotingPlugin.Commands.AdminVote.AddPoints|VotingPlugin.Admin
  Add voting points

/av User (player) AddTotal AllTime (number)
  VotingPlugin.Commands.AdminVote.AddTotal.AllTime|VotingPlugin.Admin
  Add AllTime totals for player

/av User (player) AddTotal Daily (number)
  VotingPlugin.Commands.AdminVote.AddTotal.Daily|VotingPlugin.Admin
  Add Daily totals for player

/av User (player) AddTotal Monthly (number)
  VotingPlugin.Commands.AdminVote.AddTotal.Monthly|VotingPlugin.Admin
  Add Monthly totals for player

/av User (player) AddTotal Weekly (number)
  VotingPlugin.Commands.AdminVote.AddTotal.Weekly|VotingPlugin.Admin
  Add Weekly totals for player

/av User (player) ClearTotal
  VotingPlugin.Commands.AdminVote.ClearTotal|VotingPlugin.Admin
  Clear Totals for player

/av User (player) RemovePoints (number)
  VotingPlugin.Commands.AdminVote.RemovePoints|VotingPlugin.Admin
  Remove voting points

/av User (player) SetPoints (number)
  VotingPlugin.Commands.AdminVote.SetPoints|VotingPlugin.Admin
  Set voting points

/av User (player) SetTotal AllTime (number)
  VotingPlugin.Commands.AdminVote.SetTotal.AllTime|VotingPlugin.Admin
  Set AllTime totals for player

/av User (player) SetTotal Daily (number)
  VotingPlugin.Commands.AdminVote.SetTotal.Daily|VotingPlugin.Admin
  Set Daily totals for player

/av User (player) SetTotal Monthly (number)
  VotingPlugin.Commands.AdminVote.SetTotal.Monthly|VotingPlugin.Admin
  Set Monthly totals for player

/av User (player) SetTotal Weekly (number)
  VotingPlugin.Commands.AdminVote.SetTotal.Weekly|VotingPlugin.Admin
  Set Weekly totals for player
```

### Streak administration

```text
/av MigrateVoteStreaks
  VotingPlugin.Commands.AdminVote.MigrateVoteStreaks|VotingPlugin.Admin
  Migrate legacy VoteStreak config to VoteStreaks

/av User (player) VoteStreaks AddAmount (votestreakstate) (number)
  VotingPlugin.Commands.AdminVote.VoteStreaks.AddAmount|VotingPlugin.Admin
  Add to a configured VoteStreak amount without giving rewards

/av User (player) VoteStreaks Advance (votestreakstate)
  VotingPlugin.Commands.AdminVote.VoteStreaks.Advance|VotingPlugin.Admin
  Advance a configured VoteStreak by one and give crossed rewards

/av User (player) VoteStreaks Advance (votestreakstate) (number)
  VotingPlugin.Commands.AdminVote.VoteStreaks.Advance|VotingPlugin.Admin
  Advance a configured VoteStreak and give crossed rewards

/av User (player) VoteStreaks Force (votestreak)
  VotingPlugin.Commands.AdminVote.ForceVoteStreak|VotingPlugin.Admin
  Force a configured VoteStreaks reward by id

/av User (player) VoteStreaks Force (votestreak) (number)
  VotingPlugin.Commands.AdminVote.ForceVoteStreak|VotingPlugin.Admin
  Force a configured VoteStreaks reward by id with a streak amount

/av User (player) VoteStreaks ForceLegacy Day (Text)
  VotingPlugin.Commands.AdminVote.ForceVoteStreak|VotingPlugin.Admin
  Force a votestreak reward for Day

/av User (player) VoteStreaks ForceLegacy Month (Text)
  VotingPlugin.Commands.AdminVote.ForceVoteStreak|VotingPlugin.Admin
  Force a votestreak reward for Month

/av User (player) VoteStreaks ForceLegacy Week (Text)
  VotingPlugin.Commands.AdminVote.ForceVoteStreak|VotingPlugin.Admin
  Force a votestreak reward for Week

/av User (player) VoteStreaks Reset (votestreakreset)
  VotingPlugin.Commands.AdminVote.VoteStreaks.Reset|VotingPlugin.Admin
  Reset VoteStreak state by id, progress group, type, or ALL

/av User (player) VoteStreaks SetAmount (votestreakstate) (number)
  VotingPlugin.Commands.AdminVote.VoteStreaks.SetAmount|VotingPlugin.Admin
  Set a configured VoteStreak amount without giving rewards

/av User (player) VoteStreaks SetLastUpdate (votestreakstate) (text)
  VotingPlugin.Commands.AdminVote.VoteStreaks.SetLastUpdate|VotingPlugin.Admin
  Set the last update date for a configured VoteStreak using yyyy-MM-dd

/av User (player) VoteStreaks SetLegacy DAY (number)
  VotingPlugin.Commands.AdminVote.VoteStreaks.SetLegacy|VotingPlugin.Admin
  Set the legacy daily vote streak amount

/av User (player) VoteStreaks SetLegacy MONTH (number)
  VotingPlugin.Commands.AdminVote.VoteStreaks.SetLegacy|VotingPlugin.Admin
  Set the legacy monthly vote streak amount

/av User (player) VoteStreaks SetLegacy WEEK (number)
  VotingPlugin.Commands.AdminVote.VoteStreaks.SetLegacy|VotingPlugin.Admin
  Set the legacy weekly vote streak amount

/av User (player) VoteStreaks SetSatisfied (votestreakstate) (boolean)
  VotingPlugin.Commands.AdminVote.VoteStreaks.SetSatisfied|VotingPlugin.Admin
  Set whether the current VoteStreak period is satisfied

/av User (player) VoteStreaks SetVotes (votestreakstate) (number)
  VotingPlugin.Commands.AdminVote.VoteStreaks.SetVotes|VotingPlugin.Admin
  Set votes recorded in the current VoteStreak period

/av User (player) VoteStreaks Status (votestreakstate)
  VotingPlugin.Commands.AdminVote.VoteStreaks.Status|VotingPlugin.Admin
  Show the stored state for a configured VoteStreak
```

### Milestones and date events

```text
/av DateVoteMilestone/DVM Force (player-id) (date-event) (date-milestone)
  VotingPlugin.Commands.AdminVote.DateVoteMilestone.Force|VotingPlugin.Admin
  Submit a reward while respecting prior submissions

/av DateVoteMilestone/DVM ForceNoLimits (player-id) (date-event) (date-milestone)
  VotingPlugin.Commands.AdminVote.DateVoteMilestone.ForceNoLimits|VotingPlugin.Admin
  Can repeat a submitted reward. Uncertain reservations remain blocked

/av DateVoteMilestone/DVM Preview (player-id) (date-event)
  VotingPlugin.Commands.AdminVote.DateVoteMilestone.Preview|VotingPlugin.Admin
  Preview rewards without submitting them

/av DateVoteMilestone/DVM SetVotes (player-id) (date-event) (vote-count)
  VotingPlugin.Commands.AdminVote.DateVoteMilestone.SetVotes|VotingPlugin.Admin
  Set the count from 0 to 4096, preserving receipts

/av DateVoteMilestone/DVM Status (player-id) (date-event)
  VotingPlugin.Commands.AdminVote.DateVoteMilestone.Status|VotingPlugin.Admin
  Inspect event progress

/av ResyncMilestones
  VotingPlugin.Commands.AdminVote.ResyncMilestones|VotingPlugin.Admin
  Resync Milestones to all time total

/av User (player) ForceVoteMilestone (milestone)
  VotingPlugin.Commands.AdminVote.User.ForceVoteMilestone|VotingPlugin.Admin
  Force execute a specific VoteMilestone (skips totals, respects limits)

/av User (player) ForceVoteMilestoneNoLimits (milestone)
  VotingPlugin.Commands.AdminVote.User.ForceVoteMilestoneNoLimits|VotingPlugin.Admin
  Force execute a specific VoteMilestone (skips totals, bypasses limits)

/av User (player) ResetVoteMilestoneLimits
  VotingPlugin.Commands.AdminVote.User.ResetVoteMilestoneLimits|VotingPlugin.Admin
  Reset ALL VoteMilestone limits for a player

/av User (player) ResetVoteMilestoneLimits (milestonegroup)
  VotingPlugin.Commands.AdminVote.User.ResetVoteMilestoneLimits|VotingPlugin.Admin
  Reset VoteMilestone limits for a player (group)

/av VoteMilestone/VM Check (player)
  VotingPlugin.Commands.AdminVote.VoteMilestone.Check|VotingPlugin.Admin
  Check edited totals on a standalone server. Can grant rewards

/av VoteMilestone/VM Force (player) (milestone)
  VotingPlugin.Commands.AdminVote.VoteMilestone.Force|VotingPlugin.Admin
  Force execute a specific VoteMilestone (skips totals, respects limits)

/av VoteMilestone/VM ForceGroup (player) (milestonegroup)
  VotingPlugin.Commands.AdminVote.VoteMilestone.ForceGroup|VotingPlugin.Admin
  Force execute VoteMilestones for a group (skips totals, respects limits)

/av VoteMilestone/VM ForceGroupNoLimits (player) (milestonegroup)
  VotingPlugin.Commands.AdminVote.VoteMilestone.ForceGroupNoLimits|VotingPlugin.Admin
  Force execute VoteMilestones for a group (skips totals, bypasses limits)

/av VoteMilestone/VM ForceNoLimits (player) (milestone)
  VotingPlugin.Commands.AdminVote.VoteMilestone.ForceNoLimits|VotingPlugin.Admin
  Force execute a specific VoteMilestone (skips totals, bypasses limits)

/av VoteMilestone/VM List (milestonegroup)
  VotingPlugin.Commands.AdminVote.VoteMilestone.List|VotingPlugin.Admin
  List VoteMilestones in a group

/av VoteMilestone/VM Preview (player) (milestonegroup)
  VotingPlugin.Commands.AdminVote.VoteMilestone.Preview|VotingPlugin.Admin
  Preview VoteMilestones for a group (shows totals/matches; does not execute)

/av VoteMilestone/VM PreviewMilestone (player) (milestone)
  VotingPlugin.Commands.AdminVote.VoteMilestone.PreviewMilestone|VotingPlugin.Admin
  Preview a specific VoteMilestone (shows total/match/limit; does not execute)

/av VoteMilestone/VM Status (player) (milestonegroup)
  VotingPlugin.Commands.AdminVote.VoteMilestone.Status|VotingPlugin.Admin
  Show VoteMilestone status for a group (current total; does not execute)

/av VoteMilestone/VM StatusMilestone (player) (milestone)
  VotingPlugin.Commands.AdminVote.VoteMilestone.StatusMilestone|VotingPlugin.Admin
  Show status for a specific VoteMilestone (given/missing/due/pending; does not execute)
```

### VoteParty, shop and awards

```text
/av User (player) ForceTopVoter Daily (Number)
  VotingPlugin.Commands.AdminVote.ForceTopVoter.Daily|VotingPlugin.Admin
  Force a top voter reward

/av User (player) ForceTopVoter Monthly (Number)
  VotingPlugin.Commands.AdminVote.ForceTopVoter.Monthly|VotingPlugin.Admin
  Force a top voter reward

/av User (player) ForceTopVoter Weekly (Number)
  VotingPlugin.Commands.AdminVote.ForceTopVoter.Weekly|VotingPlugin.Admin
  Force a top voter reward

/av User (player) ForceVoteShop (VoteShop)
  VotingPlugin.Commands.AdminVote.ForceVoteShop|VotingPlugin.Admin
  Force a voteshop reward

/av VoteParty AddVoteCount (Number)
  VotingPlugin.Commands.AdminVote.VoteParty.SetVoteCount|VotingPlugin.Admin
  Add voteparty count

/av VoteParty Force
  VotingPlugin.Commands.AdminVote.VoteParty.Force|VotingPlugin.Admin
  Force a voteparty reward, resets vote count

/av VoteParty SetExtraRequired (Number)
  VotingPlugin.Commands.AdminVote.VoteParty.SetExtraRequired|VotingPlugin.Admin
  Set VotePartyExtraRequired value

/av VoteParty SetVoteCount (Number)
  VotingPlugin.Commands.AdminVote.VoteParty.SetVoteCount|VotingPlugin.Admin
  Set voteparty count
```

### Recovery and maintenance

**Back up before changing stored data.** A pending marker does not prove that a reward failed. Read the [recovery procedure](/votingplugin/offline-reward-recovery) before selecting an action. Retry only after independently verifying that no effect ran.

```text
av ClearDiscordMessageID (topvoter)
  VotingPlugin.Commands.AdminVote.ClearDiscordMessageID
  Console only. Clear Discord message ID for top voter

av ClearOfflineVoteRewards
  VotingPlugin.Commands.AdminVote.ClearOfflineVoteRewards|VotingPlugin.Admin
  Console only. Clear all offline votes and generic offline rewards

/av ClearOfflineVotes
  VotingPlugin.Commands.AdminVote.ClearOfflineVotes|VotingPlugin.Admin
  Clear queued votes. Use the console for shared MySQL maintenance

av MergeDataFrom (UserStorage)
  VotingPlugin.Commands.AdminVote.MergeDataFrom|VotingPlugin.Admin
  Console only. Merge player totals from other storage type

av MergeOfflineUUIDs (Boolean)
  VotingPlugin.Commands.AdminVote.MergeOfflineUUIDs|VotingPlugin.Admin
  Console only. Offline-mode data repair: fixes incorrect UUIDs for names, merges duplicates, and normalizes PlayerName casing. Use av MergeOfflineUUIDs true to apply.

av NameMCLikeRecovery (uuid) status
av NameMCLikeRecovery (uuid) delivered (token)
av NameMCLikeRecovery (uuid) retry (token)
  VotingPlugin.Commands.AdminVote.NameMCLikeRecovery|VotingPlugin.Admin
  Console only. Review status before choosing a resolution. A token is required for changes

av OfflineVoteRecovery list
av OfflineVoteRecovery (uuid-or-name) status
av OfflineVoteRecovery (uuid-or-name) (action) [token]
  VotingPlugin.Commands.AdminVote.OfflineVoteRecovery|VotingPlugin.Admin
  Console only. Actions: partial, unknown, delivered, retry, already-cleared. Inspect status first

/av PurgeNoData
  VotingPlugin.PurgeNoData
  Purge players from database with no data and haven't been online for a number of days (Set in Config.yml)

av RemoveOfflineUUIDs
  VotingPlugin.Commands.AdminVote.RemoveOfflineUUIDs|VotingPlugin.Admin
  Console only. Purges database of offline UUIDs, keeps online UUIDs

av RemoveOnlineUUIDs
  VotingPlugin.Commands.AdminVote.RemoveOnlineUUIDs|VotingPlugin.Admin
  Console only. Purges database of online UUIDs, keeps proper offline UUIDs
```

### AdvancedCore administration

VotingPlugin handles `/av GUI` first using `VotingPlugin.Commands.AdminVote.GUI`. The later AdvancedCore registration with `VotingPlugin.AdminGUI` does not replace it. Both AdvancedCore report registrations use `VotingPlugin.Report` and are listed once.

```text
/av Choices SetPreference (ChoiceReward) (String) (Player)
  VotingPlugin.ChoicesSetPreferenceOther|VotingPlugin.Admin
  Player only. Set the target player’s reward preference

/av ClearCache
  VotingPlugin.ClearCache|VotingPlugin.Admin
  Clear MySQL Cache

av ClearOfflineRewards
  VotingPlugin.ClearOfflineRewards|VotingPlugin.Admin
  Console only. Clear offline rewards

av ConvertFromData (UserStorage)
  VotingPlugin.Commands.AdminVote.ConvertFromData|VotingPlugin.Admin
  Console only. Import user data from the specified storage type when user data is loaded

av ConvertToData (UserStorage)
  VotingPlugin.Commands.AdminVote.ConvertToData|VotingPlugin.Admin
  Console only. Export current user data to the specified storage type when user data is loaded

av ForceRunOfflineRewards
  VotingPlugin.ForceRunOfflineRewards|VotingPlugin.Admin
  Console only. Force run all offline rewards as if they were online for all players

av ForceRunOfflineRewards (player)
  VotingPlugin.ForceRunOfflineRewards|VotingPlugin.Admin
  Console only. Force run all offline rewards as if they were online for a specific player

av ForceTimeChange (TimeType)
  VotingPlugin.ForceTimeChange|VotingPlugin.Admin
  Console only. Force time change, use at your own risk!

/av GiveAll (reward)
  VotingPlugin.GiveAll|VotingPlugin.Admin
  Give all users a reward

/av GiveAllOnline (reward)
  VotingPlugin.GiveAllOnline|VotingPlugin.Admin
  Give all online players a reward

/av GiveReward (Player) (Reward)
  VotingPlugin.GiveReward|VotingPlugin.Admin
  Give a player a reward file

/av GiveReward (Player) (Reward) (Text) (Text)
  VotingPlugin.GiveReward|VotingPlugin.Admin
  Give a player a reward file and set a placeholder

/av InputMethod
  VotingPlugin.InputMethod|VotingPlugin.Admin
  Player only. Choose how to enter values

/av Javascript (List)
  VotingPlugin.Javascript|VotingPlugin.Admin
  Operator only. The sender must also pass the command permission check.
  Registration requires both JavascriptEngine.Enabled and JavascriptEngine.CommandEnabled.

/av Purge
  VotingPlugin.Purge|VotingPlugin.Admin
  Purge Data

/av Report
  VotingPlugin.Report|VotingPlugin.Admin
  Create a diagnostic report archive

/av Rewards
  VotingPlugin.RewardEdit|VotingPlugin.Admin
  Player only. Open RewardGUI

/av RunCMD All (List)
  VotingPlugin.RunCMD.All|VotingPlugin.Admin
  Run command for every user, use %player% for player

av RunSQLQuery (List)
  VotingPlugin.RunSQLQuery|VotingPlugin.Admin
  Console only. Execute sql query

/av SetInputMethod (InputMethod)
  VotingPlugin.InputMethod|VotingPlugin.Admin
  Player only. Set your value request input method

/av TotalNumberOfUsers
  VotingPlugin.TotalNumberOfUsers|VotingPlugin.Admin
  Gets current number of users in VotingPlugin database

av UpdateMySQLColumnSizes
  VotingPlugin.UpdateMySQLColumn|VotingPlugin.Admin
  Console only. Update current mysql column sizes

/av User
  VotingPlugin.UserEdit|VotingPlugin.Admin
  Player only. Open UserGUI

/av User (Player)
  VotingPlugin.UserEdit|VotingPlugin.Admin
  Player only. Open UserGUI

/av User (Player) AddTempPermissions (Text)
  VotingPlugin.AddTempPermission|VotingPlugin.Admin
  Add temp permission

/av User (Player) AddTempPermissions (Text) (Number)
  VotingPlugin.AddTempPermission|VotingPlugin.Admin
  Add temp permission for number of seconds

/av User (Player) ForceCache
  VotingPlugin.ForceCache|VotingPlugin.Admin
  Force a player cache refresh

/av User (Player) ForceReward (Reward)
  VotingPlugin.GiveReward|VotingPlugin.Admin
  Force a named reward for a player

/av User (Player) HasPermission (Text)
  VotingPlugin.HasPermission|VotingPlugin.Admin
  Check whether the target player has the named permission

/av User (Player) RemoveTempPermissions
  VotingPlugin.RemoveTempPermission|VotingPlugin.Admin
  Remove temp permissions

/av User (player) SetData (text) (text)
  VotingPlugin.SetData|VotingPlugin.Admin
  Set a user data key and value

/av User (Player) ViewCache
  VotingPlugin.ViewCache|VotingPlugin.Admin
  View cached player data

/av User (Player) ViewData
  VotingPlugin.ViewData|VotingPlugin.Admin
  View playerdata

/av UserRemove (player)
  VotingPlugin.UserRemove|VotingPlugin.Admin
  Remove User

/av UserUUIDRemove (uuid)
  VotingPlugin.UserRemove|VotingPlugin.Admin
  Remove User
```

### Targeting all players

For these five `/av User` commands, replacing the player with `all` changes the scope to a bulk operation. With the default permission checks, grant **both** the base node and its matching bulk node. Test individual access before granting bulk access.

| Action | Base permission | Extra permission for all |
| --- | --- | --- |
| `SetPoints` | `VotingPlugin.Commands.AdminVote.SetPoints` | `VotingPlugin.Commands.AdminVote.SetPoints.All` |
| `AddPoints` | `VotingPlugin.Commands.AdminVote.AddPoints` | `VotingPlugin.Commands.AdminVote.AddPoints.All` |
| `RemovePoints` | `VotingPlugin.Commands.AdminVote.RemovePoints` | `VotingPlugin.Commands.AdminVote.RemovePoints.All` |
| `ForceReward` | `VotingPlugin.GiveReward` | `VotingPlugin.GiveReward.All` |
| `SetData` | `VotingPlugin.SetData` | `VotingPlugin.SetData.All` |

A negative bulk `AddPoints` also requires `VotingPlugin.Commands.AdminVote.RemovePoints.All`. When multiple permission checks are enabled, `VotingPlugin.Admin` is an explicit bulk override for these handlers. For example, `/av User all SetData (text) (text)` requires `VotingPlugin.SetData` plus `VotingPlugin.SetData.All` under the default checks. The legacy `VotingPlugin.SetAllData` permission still authorizes the bulk `SetData` operation alone. A literal `All` in `/av Vote (player) All` means all sites for one player.

### Declared permissions

These are the permissions declared in `plugin.yml`. The default column shows the explicit value in that file, before inherited permissions and server overrides.

| Permission | Default | Purpose |
| --- | --- | --- |
| `VotingPlugin.Player` | unspecified | Allows access to basic player commands |
| `VotingPlugin.Mod` | unspecified | Allows mod commands |
| `VotingPlugin.Admin` | unspecified | Allows administrator commands |
| `VotingPlugin.TopVoter.Ignore` | unspecified | Allows you to be exempt from top voter |
| `VotingPlugin.NoRemind` | false | Ignore vote reminding |
| `VotingPlugin.BypassWaitUntilVoteDelay` | false | Bypass WaitUntilVoteDelay |
| `VotingPlugin.Sign.Create` | unspecified | Permission to create sign |
| `VotingPlugin.Admin.GenerateServiceSite` | unspecified | Permission for generating votesite message |
| `VotingPlugin.Commands.AdminVote.Edit.BungeeSettings` | unspecified | Permission to edit BungeeSettings.yml from the admin GUI |
| `VotingPlugin.Commands.AdminVote.Edit.Config` | unspecified | Permission to edit Config.yml from the admin GUI |
| `VotingPlugin.Commands.AdminVote.Edit.GUI` | unspecified | Permission to edit GUI.yml from the admin GUI |
| `VotingPlugin.Commands.AdminVote.Edit.SpecialRewards` | unspecified | Permission to edit SpecialRewards.yml from the admin GUI |
| `VotingPlugin.Login.RemindVotes` | unspecified | Permission to allow timed reminders |
| `VotingPlugin.Login.RemindVotes.All` | false | Remind if player can vote on all votesites, rather than any |
| `VotingPlugin.Commands.Vote.DateEvents` | false | View owner-configured date event progress |
| `VotingPlugin.Commands.Vote.Streaks` | op | View your read-only vote streak progression |

### Optional shortcut commands

With `LoadCommandAliases` enabled, these are the standalone labels declared by 7.2. The shortcut checks its base permission before dispatching the matching subcommand. Arguments can require a different node, such as the permission for viewing another player's data. If you grant only a specific subcommand, use the full root command above.

| Shortcut | Alias | Base permission |
| --- | --- | --- |
| `/votehelp` | `/vhelp` | `VotingPlugin.Commands.Vote.Help` |
| `/votetotal` | `/vtotal` | `VotingPlugin.Commands.Vote.Total` |
| `/votelast` | `/vlast` | `VotingPlugin.Commands.Vote.Last` |
| `/votenext` | `/vnext` | `VotingPlugin.Commands.Vote.Next` |
| `/votetop` | `/vtop` | `VotingPlugin.Commands.Vote.Top` |
| `/votetoday` | `/vtoday` | `VotingPlugin.Commands.Vote.Today` |
| `/votegui` | `/vgui` | `VotingPlugin.Commands.Vote.GUI` |
| `/voteurl` | `/vurl` | `VotingPlugin.Commands.Vote.URL` |
| `/voteparty` | `/vparty` | `VotingPlugin.Commands.Vote.Party` |
| `/voteshop` | `/vshop` | `VotingPlugin.Commands.Vote.Shop` |
| `/votebest` | `/vbest` | `VotingPlugin.Commands.Vote.Best` |
| `/votestreak` | `/vstreak` | `VotingPlugin.Commands.Vote.Streak` |
| `/votetogglebroadcast` | `/vtogglebroadcast` | `VotingPlugin.Commands.Vote.ToggleBroadcast` |
| `/votepoints` | `/vpoints` | `VotingPlugin.Commands.Vote.Points` |
| `/votelist` | `/vlist` | `VotingPlugin.Commands.Vote.List` |
| `/voteall` | `/vall` | `VotingPlugin.Commands.Vote.List` |
| `/adminvotehelp` | `/avhelp` | `VotingPlugin.Commands.AdminVote.Help` |
| `/adminvotereport` | `/avreport` | `VotingPlugin.Report` |
| `/adminvoteperms` | `/avperms` | `VotingPlugin.Commands.AdminVote.Perms` |
| `/adminvotereload` | `/avreload` | `VotingPlugin.Commands.AdminVote.Reload` |
| `/adminvotetestreward` | `/avtestreward` | `VotingPlugin.Commands.AdminVote.TestReward` |
| `/adminvoteversion` | `/avversion` | `VotingPlugin.Commands.AdminVote.Version` |
| `/adminvotesites` | `/avsites` | `VotingPlugin.Commands.AdminVote.Sites` |
| `/adminvoterewards` | `/avrewards` | `VotingPlugin.RewardEdit` |
| `/adminvoteuuid` | `/avuuid` | `VotingPlugin.Commands.AdminVote.UUID` |
| `/adminvotevotesite` | `/avvotesite` | `VotingPlugin.Commands.AdminVote.VoteSite.Edit` |
| `/adminvoteconfig` | `/avconfig` | `VotingPlugin.Commands.AdminVote.Config.Edit` |
| `/adminvotevote` | `/avvote`, `/fakevote` | `VotingPlugin.Commands.AdminVote.Vote` |
| `/adminvotegui` | `/avgui` | `VotingPlugin.AdminGUI` |
| `/adminvotegivereward` | `/avgivereward` | `VotingPlugin.GiveReward` |
| `/adminvotecleartotal` | — | `VotingPlugin.Commands.AdminVote.ClearTotal.All` |
| `/adminvotebackgroundupdate` | `/avbackgroundupdate` | `VotingPlugin.Commands.AdminVote.BackgroundUpdate` |
| `/adminvoteservicesites` | `/avservicesites` | `VotingPlugin.Commands.AdminVote.ServiceSites` |
| `/adminvotevoteparty` | `/avvoteparty` | `VotingPlugin.Commands.AdminVote.VoteParty.Force` |
| `/adminvotereloadall` | `/avreloadall` | `VotingPlugin.Commands.AdminVote.Reload` |
| `/adminvotepermsplayer` | `/avpermsplayer` | `VotingPlugin.Commands.AdminVote.Perms.Other` |
| `/adminvoteclearofflinevotes` | `/avclearofflinevotes` | `VotingPlugin.Commands.AdminVote.ClearOfflineVotes` |
| `/adminvotegiveall` | `/avgiveall` | `VotingPlugin.GiveAll` |
| `/adminvotegiveallonline` | `/avgiveallonline` | `VotingPlugin.GiveAllOnline` |
| `/adminvoteplayername` | `/avplayername` | `VotingPlugin.Commands.AdminVote.PlayerName` |
| `/adminvotestatus` | `/avstatus` | `VotingPlugin.Commands.AdminVote.ServiceSites` |
| `/adminvotetest` | `/avtest` | `VotingPlugin.Commands.AdminVote.Test` |
| `/adminvoteplaceholders` | `/avplaceholders` | `VotingPlugin.Commands.AdminVote.Placeholders` |
| `/adminvoteuser` | `/avuser` | `VotingPlugin.SetData` |

For example, `/adminvotegui` checks `VotingPlugin.AdminGUI` at the shortcut and then dispatches to the VotingPlugin GUI handler. To grant just the VotingPlugin GUI, use `/av GUI` with `VotingPlugin.Commands.AdminVote.GUI`.

## BungeeCord/Velocity:

Both proxy platforms check `votingpluginproxy.admin` for the entire `/votingpluginproxy` command. Velocity also registers the short form `/vpp`. On BungeeCord, use `/votingpluginproxy`. Omit the leading slash in its console.

| Command | Purpose |
| --- | --- |
| `/votingpluginproxy help` | Display proxy help. |
| `/votingpluginproxy status` | Check the current transport and request server status. |
| `/votingpluginproxy multiproxystatus` | Request status across proxies. |
| `/votingpluginproxy reload` | Reload basic proxy settings. |
| `/votingpluginproxy reloadall` | Reload the proxy including MySQL and GlobalData. |
| `/votingpluginproxy vote <player> <site>` | Start a new manual vote. |
| `/votingpluginproxy retryvote <player> <site> <id>` | In 7.2+, [finish an interrupted manual vote](/votingplugin/proxy-vote-recovery) with the original ID. |
| `/votingpluginproxy forcetimechange <period>` | Request a [coordinated time change](/votingplugin/time-changes) for `DAY`, `WEEK` or `MONTH`. |
| `/votingpluginproxy voteparty force` | Trigger the proxy VoteParty threshold check. |
| `/votingpluginproxy voteparty setvotecount <number>` | Set the current VoteParty count. |
| `/votingpluginproxy httpcode <server>` | In 7.2+, issue a one-use [HTTP enrollment code](/votingplugin/proxy-method-http) valid for 15 minutes. |
| `/votingpluginproxy httprevoke <server>` | In 7.2+, revoke the backend identity before re-enrollment. |

### Release sources

- [VotingPlugin 7.2 command loader](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/java/com/bencodez/votingplugin/commands/CommandLoader.java), [date-event actions](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/java/com/bencodez/votingplugin/commands/DateVoteMilestoneCommands.java), [streak menu command](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/java/com/bencodez/votingplugin/streaks/VoteStreaksCommand.java) and [plugin.yml](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/resources/plugin.yml)
- [AdvancedCore 3.8.5 commands](https://github.com/BenCodez/AdvancedCore/blob/3.8.5/AdvancedCore/src/main/java/com/bencodez/advancedcore/command/CommandLoader.java) and [bulk permission checks](https://github.com/BenCodez/AdvancedCore/blob/3.8.5/AdvancedCore/src/main/java/com/bencodez/advancedcore/api/command/PlayerCommandHandler.java)
- [VotingPlugin 7.2 proxy commands](https://github.com/BenCodez/VotingPlugin/blob/7.2/VotingPlugin/src/main/java/com/bencodez/votingplugin/proxy/VotingPluginProxyCommand.java)
