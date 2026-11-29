---
title: VotingPlugin 7.1.1 Command Tables
description: Automatically generated command and permission reference for server administrators
published: true
date: 2026-11-09T00:00:00.000Z
tags:
editor: markdown
dateCreated: 2026-11-09T00:00:00.000Z
---

# Commands & Permissions — VotingPlugin 7.1.1

These tables show representative Bukkit command forms registered by this release.
Where a command has several aliases, the tables show the first form.
Parentheses indicate values to supply, without the parentheses.
The permission column shows the first registered node for each form.
Effective access can also come from inherited permissions and server settings.
See [Commands & Permissions](/VotingPlugin/Commands-&-Permissions) for setup and permission guidance.

> **Availability:** Some commands depend on server settings, permissions, or
> optional features. Use `/av help`, `/av perms` and `/vote help` on your server
> to confirm what your installed version actually supports.
{.is-info}

## Administrator commands (`/av`)

| Command | Permission | Description |
|---|---|---|
| `/av` | `VotingPlugin.Commands.AdminVote` | Base command |
| `/av BackgroundUpdate` | `VotingPlugin.Commands.AdminVote.BackgroundUpdate` | Force a background update |
| `/av CheckVoteCoolDownRewards` | `VotingPlugin.Commands.AdminVote.VoteSite.CheckVoteCoolDownRewards` | Force check all vote cooldown rewards |
| `/av ClearDiscordMessageID (topvoter)` | `VotingPlugin.Commands.AdminVote.ClearDiscordMessageID` | Clear discord message ID for top voter |
| `/av ClearOfflineVoteRewards` | `VotingPlugin.Commands.AdminVote.ClearOfflineVoteRewards` | Reset offline votes/rewards |
| `/av ClearOfflineVotes` | `VotingPlugin.Commands.AdminVote.ClearOfflineVotes` | Clear all offline votes |
| `/av ClearTotal` | `VotingPlugin.Commands.AdminVote.ClearTotal.All` | Reset totals for all players |
| `/av Config TempDebug` | `VotingPlugin.Commands.AdminVote.Config.Edit` | Enable debug, effective until reload/restart |
| `/av Config TempExtraDebug` | `VotingPlugin.Commands.AdminVote.Config.Edit` | Enable extra debug, effective until reload/restart |
| `/av CorrectServiceSites` | `VotingPlugin.Commands.AdminVote.CorrectServiceSites` | Attempt to correct invalid services sites |
| `/av CurrentPluginTime` | `VotingPlugin.Commands.AdminVote.CurrentPluginTime` | Current plugin time |
| `/av Edit BungeeSettings` | `VotingPlugin.Commands.AdminVote.Edit.BungeeSettings` | Edit BungeeSettings.yml |
| `/av Edit VoteMilestones` | `VotingPlugin.Commands.AdminVote.Edit.VoteMilestones` | Edit VoteMilestones rewards |
| `/av Edit VoteParty` | `VotingPlugin.Commands.AdminVote.Edit.VoteParty` | Edit voteparty |
| `/av Edit VoteShop` | `VotingPlugin.Commands.AdminVote.Edit.VoteShop` | Edit VoteShop |
| `/av GUI` | `VotingPlugin.Commands.AdminVote.GUI` | Admin GUI |
| `/av Help` | `VotingPlugin.Commands.AdminVote.Help` | See this page |
| `/av Help (number)` | `VotingPlugin.Commands.AdminVote.Help` | See this page |
| `/av MergeDataFrom (UserStorage)` | `VotingPlugin.Commands.AdminVote.MergeDataFrom` | Merge player totals from other storage type |
| `/av MergeOfflineUUIDs (Boolean)` | `VotingPlugin.Commands.AdminVote.MergeOfflineUUIDs` | Server console only. Use false to preview the offline UUID repair and true to apply it. |
| `/av MigrateVoteStreaks` | `VotingPlugin.Commands.AdminVote.MigrateVoteStreaks` | Migrate legacy VoteStreak config to VoteStreaks |
| `/av PauseRewards` | `VotingPlugin.Commands.AdminVote.PauseRewards` | Pause rewards globally |
| `/av Perms` | `VotingPlugin.Commands.AdminVote.Perms` | List permissions |
| `/av Perms (Number)` | `VotingPlugin.Commands.AdminVote.Perms` | List permissions |
| `/av Perms (Number) (Player)` | `VotingPlugin.Commands.AdminVote.Perms.Other` | List permissions from the plugin the specificed player has |
| `/av PermsDebug` | `VotingPlugin.Commands.AdminVote.PermsDebug` | Dev permission list, generate this list, requires dev debug |
| `/av PermsPlayer (Player)` | `VotingPlugin.Commands.AdminVote.Perms.Other` | List permissions from the plugin the player has |
| `/av PermsPlayer (Player) (Number)` | `VotingPlugin.Commands.AdminVote.Perms.Other` | List permissions from the plugin the player has |
| `/av Placeholders` | `VotingPlugin.Commands.AdminVote.Placeholders` | See possible placeholderapi placeholders |
| `/av Placeholders (player)` | `VotingPlugin.Commands.AdminVote.Placeholders.Players` | See possible placeholderapi placeholders with player values |
| `/av PlayerName (uuid)` | `VotingPlugin.Commands.AdminVote.PlayerName` | View PlayerName of player |
| `/av PurgeNoData` | `VotingPlugin.PurgeNoData` | Purge players from database with no data and haven't been online for a number of days (Set in Config.yml) |
| `/av Reload` | `VotingPlugin.Commands.AdminVote.Reload` | Reload plugin, will not reload user storage |
| `/av ReloadAll` | `VotingPlugin.Commands.AdminVote.Reload` | Reload plugin, including user storage |
| `/av RemoveOfflineUUIDs` | `VotingPlugin.Commands.AdminVote.RemoveOfflineUUIDs` | Purges database of offline UUIDs, keeps online UUIDs |
| `/av RemoveOnlineUUIDs` | `VotingPlugin.Commands.AdminVote.RemoveOnlineUUIDs` | Purges database of online UUIDs, keeps proper offline UUIDs |
| `/av ResetPoints` | `VotingPlugin.Commands.AdminVote.ResetPoints` | Clears all points of all players |
| `/av ResetTotal (TopVoter)` | `VotingPlugin.Commands.AdminVote.ResetTotal.All` | Reset specific totals for all players (DAY/WEEK/MONTH) |
| `/av ResumeRewards` | `VotingPlugin.Commands.AdminVote.ResumeRewards` | Resume rewards globally |
| `/av ResyncMilestones` | `VotingPlugin.Commands.AdminVote.ResyncMilestones` | Resync Milestones to all time total |
| `/av ServiceSites` | `VotingPlugin.Commands.AdminVote.ServiceSites` | See a list of all service sites the server got |
| `/av Sites` | `VotingPlugin.Commands.AdminVote.Sites` | List VoteSites |
| `/av Sites (sitename)` | `VotingPlugin.Commands.AdminVote.Sites.Site` | View Site Info |
| `/av Test (Player) (sitename) (number)` | `VotingPlugin.Commands.AdminVote.Test` | Test voting speed, for debug |
| `/av TestReward (Player) (reward) (number)` | `VotingPlugin.Commands.AdminVote.TestReward` | Test reward speed, for debug |
| `/av TestSpam (Player) (sitename) (number)` | `VotingPlugin.Commands.AdminVote.TestSpam` | Test voting spam speed, for debug |
| `/av TopPoints` | `VotingPlugin.Commands.AdminVote.TopPoints` | Open the top points GUI |
| `/av UpdateCheck` | `VotingPlugin.Commands.AdminVote.UpdateCheck` | Check for update |
| `/av User (player) AddPoints (number)` | `VotingPlugin.Commands.AdminVote.AddPoints` | Add to players voting points |
| `/av User (player) ClearTotal` | `VotingPlugin.Commands.AdminVote.ClearTotal` | Clear Totals for player |
| `/av User (Player) ForceCoolDownEndRewards (Sitename)` | `VotingPlugin.Commands.AdminVote.ForceCoolDownEndRewards` | Trigger CoolDownEndRewards manually |
| `/av User (Player) ForceVote (Sitename)` | `VotingPlugin.Commands.AdminVote.Vote` | Trigger manual vote |
| `/av User (Player) ForceVote All` | `VotingPlugin.Commands.AdminVote.Vote` | Trigger manual vote |
| `/av User (player) ForceVoteMilestone (milestone)` | `VotingPlugin.Commands.AdminVote.User.ForceVoteMilestone` | Force execute a specific VoteMilestone (skips totals, respects limits) |
| `/av User (player) ForceVoteMilestoneNoLimits (milestone)` | `VotingPlugin.Commands.AdminVote.User.ForceVoteMilestoneNoLimits` | Force execute a specific VoteMilestone (skips totals, bypasses limits) |
| `/av User (player) ForceVoteShop (VoteShop)` | `VotingPlugin.Commands.AdminVote.ForceVoteShop` | Force a voteshop reward |
| `/av User (player) RemovePoints (number)` | `VotingPlugin.Commands.AdminVote.RemovePoints` | Remove voting points |
| `/av User (player) ResetAllVotedSites` | `VotingPlugin.Commands.AdminVote.ResetAllVotedSites` | Resets all voted |
| `/av User (player) ResetVotedSite (Sitename)` | `VotingPlugin.Commands.AdminVote.ResetVotedSite` | Resets last voted for specific site |
| `/av User (player) ResetVoteMilestoneLimits` | `VotingPlugin.Commands.AdminVote.User.ResetVoteMilestoneLimits` | Reset ALL VoteMilestone limits for a player |
| `/av User (player) ResetVoteMilestoneLimits (milestonegroup)` | `VotingPlugin.Commands.AdminVote.User.ResetVoteMilestoneLimits` | Reset VoteMilestone limits for a player (group) |
| `/av User (player) SetPoints (number)` | `VotingPlugin.Commands.AdminVote.SetPoints` | Set players voting points |
| `/av User (player) VoteStreaks AddAmount (votestreakstate) (number)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.AddAmount` | Add to a configured VoteStreak amount without giving rewards |
| `/av User (player) VoteStreaks Advance (votestreakstate)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.Advance` | Advance a configured VoteStreak by one and give crossed rewards |
| `/av User (player) VoteStreaks Advance (votestreakstate) (number)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.Advance` | Advance a configured VoteStreak and give crossed rewards |
| `/av User (player) VoteStreaks Force (votestreak)` | `VotingPlugin.Commands.AdminVote.ForceVoteStreak` | Force a configured VoteStreaks reward by id |
| `/av User (player) VoteStreaks Force (votestreak) (number)` | `VotingPlugin.Commands.AdminVote.ForceVoteStreak` | Force a configured VoteStreaks reward by id with a streak amount |
| `/av User (player) VoteStreaks Reset (votestreakreset)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.Reset` | Reset VoteStreak state by id, progress group, type, or ALL |
| `/av User (player) VoteStreaks SetAmount (votestreakstate) (number)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.SetAmount` | Set a configured VoteStreak amount without giving rewards |
| `/av User (player) VoteStreaks SetLastUpdate (votestreakstate) (text)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.SetLastUpdate` | Set the last update date for a configured VoteStreak using yyyy-MM-dd |
| `/av User (player) VoteStreaks SetLegacy DAY (number)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.SetLegacy` | Set the legacy daily vote streak amount |
| `/av User (player) VoteStreaks SetLegacy MONTH (number)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.SetLegacy` | Set the legacy monthly vote streak amount |
| `/av User (player) VoteStreaks SetLegacy WEEK (number)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.SetLegacy` | Set the legacy weekly vote streak amount |
| `/av User (player) VoteStreaks SetSatisfied (votestreakstate) (boolean)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.SetSatisfied` | Set whether the current VoteStreak period is satisfied |
| `/av User (player) VoteStreaks SetVotes (votestreakstate) (number)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.SetVotes` | Set votes recorded in the current VoteStreak period |
| `/av User (player) VoteStreaks Status (votestreakstate)` | `VotingPlugin.Commands.AdminVote.VoteStreaks.Status` | Show the stored state for a configured VoteStreak |
| `/av UUID (player)` | `VotingPlugin.Commands.AdminVote.UUID` | View UUID of player |
| `/av Version` | `VotingPlugin.Commands.AdminVote.Version` | List version info |
| `/av Vote` | `VotingPlugin.Commands.AdminVote.Vote` | Manual vote syntax |
| `/av Vote (player)` | `VotingPlugin.Commands.AdminVote.Vote` | Trigger manual vote via GUI |
| `/av Vote (player) (Sitename)` | `VotingPlugin.Commands.AdminVote.Vote` | Trigger manual vote |
| `/av Vote (player) All` | `VotingPlugin.Commands.AdminVote.Vote` | Trigger manual vote |
| `/av VoteExact (PlayerExact) (Sitename)` | `VotingPlugin.Commands.AdminVote.VoteExact` | Trigger manual vote with exact player name |
| `/av VoteLog` | `VotingPlugin.Commands.AdminVote.VoteLog` | See vote logs |
| `/av VoteLog (Number)` | `VotingPlugin.Commands.AdminVote.VoteLog` | See vote logs |
| `/av VoteMilestone Force (player) (milestone)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.Force` | Force execute a specific VoteMilestone (skips totals, respects limits) |
| `/av VoteMilestone ForceGroup (player) (milestonegroup)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.ForceGroup` | Force execute VoteMilestones for a group (skips totals, respects limits) |
| `/av VoteMilestone ForceGroupNoLimits (player) (milestonegroup)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.ForceGroupNoLimits` | Force execute VoteMilestones for a group (skips totals, bypasses limits) |
| `/av VoteMilestone ForceNoLimits (player) (milestone)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.ForceNoLimits` | Force execute a specific VoteMilestone (skips totals, bypasses limits) |
| `/av VoteMilestone List (milestonegroup)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.List` | List VoteMilestones in a group |
| `/av VoteMilestone Preview (player) (milestonegroup)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.Preview` | Preview VoteMilestones for a group (shows totals/matches; does not execute) |
| `/av VoteMilestone PreviewMilestone (player) (milestone)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.PreviewMilestone` | Preview a specific VoteMilestone (shows total/match/limit; does not execute) |
| `/av VoteMilestone Status (player) (milestonegroup)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.Status` | Show VoteMilestone status for a group (current total; does not execute) |
| `/av VoteMilestone StatusMilestone (player) (milestone)` | `VotingPlugin.Commands.AdminVote.VoteMilestone.StatusMilestone` | Show status for a specific VoteMilestone (given/missing/due/pending; does not execute) |
| `/av VoteParty AddVoteCount (Number)` | `VotingPlugin.Commands.AdminVote.VoteParty.SetVoteCount` | Add voteparty count |
| `/av VoteParty Force` | `VotingPlugin.Commands.AdminVote.VoteParty.Force` | Force a voteparty reward, resets vote count |
| `/av VoteParty SetExtraRequired (Number)` | `VotingPlugin.Commands.AdminVote.VoteParty.SetExtraRequired` | Set VotePartyExtraRequired value |
| `/av VoteParty SetVoteCount (Number)` | `VotingPlugin.Commands.AdminVote.VoteParty.SetVoteCount` | Set voteparty count |
| `/av VotePresets` | `VotingPlugin.Commands.AdminVote.VotePresets` | Open vote presets menu |
| `/av VotePresets (Text)` | `VotingPlugin.Commands.AdminVote.VotePresets` | Find vote preset from url |
| `/av VoteSite (sitename) Check` | `VotingPlugin.Commands.AdminVote.VoteSite.Check` | Check to see if VoteSite is valid |
| `/av VoteSite (sitename) Create` | `VotingPlugin.Commands.AdminVote.VoteSite.Edit` | Create VoteSite |
| `/av VoteSite (sitename) SetEnabled (boolean)` | `VotingPlugin.Commands.AdminVote.VoteSite.Edit` | Set VoteSite Enabled |
| `/av VoteSite (sitename) SetPriority (number)` | `VotingPlugin.Commands.AdminVote.VoteSite.Edit` | Set VoteSite Priority |
| `/av VoteSite (sitename) SetServiceSite (string)` | `VotingPlugin.Commands.AdminVote.VoteSite.Edit` | Set VoteSite SerivceSite |
| `/av VoteSite (sitename) SetVoteDelay (TEXT)` | `VotingPlugin.Commands.AdminVote.VoteSite.Edit` | Set VoteSite VoteDelay |
| `/av VoteSite (sitename) SetVoteURL (string)` | `VotingPlugin.Commands.AdminVote.VoteSite.Edit` | Set VoteSite VoteURL |

## Voting commands (`/vote`)

| Command | Permission | Description |
|---|---|---|
| `/vote` | `VotingPlugin.Commands.Vote` | See voting URLs |
| `/vote Best` | `VotingPlugin.Commands.Vote.Best` | View your best voting |
| `/vote Best (player)` | `VotingPlugin.Commands.Vote.Best.Other` | View someone's best voting |
| `/vote GivePoints (player) (number)` | `VotingPlugin.Commands.Vote.GivePoints` | Give someone points from your points |
| `/vote GUI` | `VotingPlugin.Commands.Vote.GUI` | Open VoteGUI |
| `/vote GUI (player)` | `VotingPlugin.Commands.Vote.GUI.Other` | Open VoteGUI |
| `/vote Help` | `VotingPlugin.Commands.Vote.Help` | View help page |
| `/vote Help (number)` | `VotingPlugin.Commands.Vote.Help` | View help page |
| `/vote Last` | `VotingPlugin.Commands.Vote.Last` | See your last votes |
| `/vote Last (player)` | `VotingPlugin.Commands.Vote.Last.Other` | See other players last votes |
| `/vote LastMonthTop` | `VotingPlugin.Commands.Vote.LastMonthTop` | Open list of Top Voters from last month |
| `/vote List` | `VotingPlugin.Commands.Vote.List` | See voting URLs |
| `/vote Next` | `VotingPlugin.Commands.Vote.Next` | See your next votes |
| `/vote Next (player)` | `VotingPlugin.Commands.Vote.Next.Other` | See other players next votes |
| `/vote Party` | `VotingPlugin.Commands.Vote.Party` | View current amount of votes and how many more needed |
| `/vote Points` | `VotingPlugin.Commands.Vote.Points` | View your points |
| `/vote Points (player)` | `VotingPlugin.Commands.Vote.Points.Other` | View pints of other player |
| `/vote PreviousMonthsTotals` | `VotingPlugin.Commands.Vote.PreviousMonthsTotals` | Open list of Top Voters from all known previous months |
| `/vote Shop` | `VotingPlugin.Commands.Vote.Shop` | Open VoteShop GUI |
| `/vote Shop (Text)` | `VotingPlugin.Commands.Vote.Shop` | Buy the identified shop item if eligible; a successful purchase spends vote points. |
| `/vote Streak` | `VotingPlugin.Commands.Vote.Streak` | View your voting streak |
| `/vote Streak (player)` | `VotingPlugin.Commands.Vote.Streak.Other` | View someone's voting streak |
| `/vote Today` | `VotingPlugin.Commands.Vote.Today` | View who list of who voted today |
| `/vote Today (number)` | `VotingPlugin.Commands.Vote.Today` | Open page of who Voted Today |
| `/vote ToggleBroadcast` | `VotingPlugin.Commands.Vote.ToggleBroadcast` | Toggle whether or not you will recieve vote broadcasts |
| `/vote Top` | `VotingPlugin.Commands.Vote.Top` | Open list of Top Voters |
| `/vote Top (number)` | `VotingPlugin.Commands.Vote.Top` | Open page of Top Voters |
| `/vote Total` | `VotingPlugin.Commands.Vote.Total` | View your total votes |
| `/vote Total (player)` | `VotingPlugin.Commands.Vote.Total.Other` | View other players total votes |
| `/vote Total All` | `VotingPlugin.Commands.Vote.Total.All` | View server total votes |
| `/vote URL` | `VotingPlugin.Commands.Vote.URL` | Open VoteURL GUI |
| `/vote URL (SiteName)` | `VotingPlugin.Commands.Vote.URL.VoteSite` | Open VoteURL GUI for VoteSite |

## Optional and dynamically configured commands

The tables show command names that can be determined directly. This generated
snapshot omits 7 dynamically constructed command templates
rather than displaying Java expressions as usable commands.
Commands registered through configuration, optional integrations, and
other command dispatchers can also differ from these tables.
Some administrator commands require the server console; a permission alone does not make them available in chat.

For proxy administration (`/votingpluginproxy`), see
[Proxy Setups](/VotingPlugin/Proxy-Setups).
For command access on a running server, use `/av perms` or
`/av permsplayer <player>`.
