---
title: VotingPlugin 7.1.1 PlaceholderAPI Reference
description: Generated inventory of VotingPlugin PlaceholderAPI registrations
published: true
date: 2026-11-29T00:00:00.000Z
tags:
editor: markdown
dateCreated: 2026-11-29T00:00:00.000Z
---

# PlaceholderAPI Reference — VotingPlugin 7.1.1

This generated inventory complements the [PlaceholderAPI guide](/VotingPlugin/PlaceHolderAPI-placeholders).
Use that guide for cache modifiers, examples, and the difference between chat and other output paths.

## Registered identifiers

| Identifier or pattern | Registration type | Description |
|---|---|---|
| `%votingplugin_alltimetotal%` | Exact identifier | Alltime total |
| `%votingplugin_bestdailytotal%` | Exact identifier | Best daily total |
| `%votingplugin_bestdailyvotestreak%` | Exact identifier | Best daily votestreak |
| `%votingplugin_bestmonthlytotal%` | Exact identifier | Best monthly total |
| `%votingplugin_bestmonthvotestreak%` | Exact identifier | Best month votestreak |
| `%votingplugin_bestweeklytotal%` | Exact identifier | Best weekly total |
| `%votingplugin_bestweeklyvotestreak%` | Exact identifier | Best weekly votestreak |
| `%votingplugin_bungeevotepartyvotescurrent%` | Exact identifier | Current amount of bungee voteparty votes |
| `%votingplugin_bungeevotepartyvotesneeded%` | Exact identifier | Voteparty bungee votes needed |
| `%votingplugin_bungeevotepartyvotesrequired%` | Exact identifier | Amount of votes needed for bungee  voteparty |
| `%votingplugin_canlike_namemc%` | Exact identifier | Return Complete/Incomplete depending on whether the player has liked the server on NameMC |
| `%votingplugin_canvote%` | Exact identifier | Return true/false if player can vote on all sites |
| `%votingplugin_canvote_<site>%` | Configured family |  |
| `%votingplugin_canvotesites%` | Exact identifier | Return number of votesites available |
| `%votingplugin_dailyvotestreak%` | Exact identifier | Current daily votestreak |
| `%votingplugin_disablebroadcast%` | Exact identifier | Returns true/false if user has broadcast disabled |
| `votingplugin_enoughpoints_` | Prefix; see notes below | Return true/false if player has said points |
| `%votingplugin_globalalltimetotal%` | Exact identifier | Global alltime total |
| `%votingplugin_globaldailytotal%` | Exact identifier | Global daily total |
| `%votingplugin_globalmonthtotal%` | Exact identifier | Global month total |
| `%votingplugin_globalweeklytotal%` | Exact identifier | Global weekly total |
| `%votingplugin_last_<site>%` | Configured family |  |
| `%votingplugin_lastmonthtotal%` | Exact identifier | Last month total |
| `%votingplugin_monthvotestreak%` | Exact identifier | Current month votestreak |
| `%votingplugin_next_<site>%` | Configured family |  |
| `%votingplugin_next_anysite%` | Exact identifier | How long until user can vote on anysite |
| `%votingplugin_points%` | Exact identifier | User points |
| `%votingplugin_points_format%` | Exact identifier | User points |
| `%votingplugin_sitesavailable%` | Exact identifier | Get number of sites available to be voted on |
| `%votingplugin_sitesavailabletotal%` | Exact identifier | Get total number of sites available to be voted on |
| `%votingplugin_timeuntildayreset%` | Exact identifier | Time until plugin time day changes |
| `%votingplugin_timeuntilmonthreset%` | Exact identifier | Time until plugin time month changes |
| `%votingplugin_timeuntilweekreset%` | Exact identifier | Time until plugin time week changes |
| `votingplugin_top_all_` | Prefix; see notes below | Get username at postion in top voter |
| `%votingplugin_top_all_position%` | Exact identifier | Get user top voter position |
| `votingplugin_top_allvotes_` | Prefix; see notes below | Get user votes at position in top voter |
| `votingplugin_top_daily_` | Prefix; see notes below | Get username at postion in top voter |
| `%votingplugin_top_daily_position%` | Exact identifier | Get user top voter position |
| `votingplugin_top_dailyvotes_` | Prefix; see notes below | Get user votes at position in top voter |
| `votingplugin_top_lastmonth_` | Prefix; see notes below | Get user at position in last month top voter |
| `%votingplugin_top_lastmonth_position%` | Exact identifier | Get user top voter position for lastmonth |
| `votingplugin_top_lastmonthvotes_` | Prefix; see notes below | Get user votes at position in last month top voter |
| `votingplugin_top_month_` | Prefix; see notes below | Get username at position in top voter |
| `%votingplugin_top_month_position%` | Exact identifier | Get user's current top voter position |
| `votingplugin_top_monthvotes_` | Prefix; see notes below | Get user votes at position in top voter |
| `votingplugin_top_week_` | Prefix; see notes below | Get username at postion in top voter |
| `%votingplugin_top_week_position%` | Exact identifier | Get user top voter position |
| `votingplugin_top_weekvotes_` | Prefix; see notes below | Get user votes at position in top voter |
| `%votingplugin_total%` | Exact identifier | Month total |
| `%votingplugin_total_<period>%` | Period family |  |
| `%votingplugin_votemilestonelast%` | Exact identifier | Last achieved VoteMilestone value for default group |
| `%votingplugin_votemilestonelast_<group>%` | Configured family |  |
| `%votingplugin_votemilestonenext%` | Exact identifier | Next VoteMilestone value for default group |
| `%votingplugin_votemilestonenext_<group>%` | Configured family |  |
| `%votingplugin_votemilestonevotesuntilnext%` | Exact identifier | Votes until next VoteMilestone for default group |
| `%votingplugin_votemilestonevotesuntilnext_<group>%` | Configured family |  |
| `votingplugin_votepartycontributedvotes` | Prefix; see notes below | See vote party placeholders contributed |
| `%votingplugin_votepartyvotescurrent%` | Exact identifier | Current amount of voteparty votes |
| `%votingplugin_votepartyvotesneeded%` | Exact identifier | Voteparty votes needed |
| `%votingplugin_votepartyvotesrequired%` | Exact identifier | Amount of votes needed for voteparty |
| `%votingplugin_voteshoplimit_<item>%` | Configured family |  |
| `%votingplugin_weeklyvotestreak%` | Exact identifier | Current weekly votestreak |

## How to read the table

Replace angle-bracket fields with the appropriate values. For period families, see the main guide for the supported period names.
Prefix rows show the part the plugin matches. Some require a suffix; see the main guide for complete examples.
Some registrations depend on your configuration or server platform.
The parser omitted 0 registration(s) whose identifier could not be determined statically.
