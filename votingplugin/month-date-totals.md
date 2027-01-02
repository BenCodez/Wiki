---
title: Month Date Totals
description: ''
published: true
date: '2025-11-07T02:19:26.226Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:14.680Z'
---

# 📅 Month Date Totals

## 🧪 Feature Overview

In VotingPlugin **7.2**, storing dated monthly totals and using them as the primary monthly total are separate options. Both default to `false`. The primary mode is experimental.

By default, **VotingPlugin** stores monthly totals under the key `MonthTotal`, which resets automatically each month.  
The default rollover keeps the previous month's total separately but does not build the dated history used by the command below.

The **Month Date Totals** system introduces a new format:  
**`MonthTotal-MONTH-YEAR`**, for example:  
`MonthTotal-DECEMBER-2024`

With `StoreMonthTotalsWithDate` enabled, regular vote updates also record the dated value. Enabling the setting does not backfill dated records for previous months.

---

## 📘 Example Behavior

| Setting | Behavior |
|----------|-----------|
| Both options disabled (default) | Monthly totals use `MonthTotal`, which resets each month. |
| Only `StoreMonthTotalsWithDate: true` | Records dated monthly totals. The backend still reads `MonthTotal` as its primary monthly counter. |
| Both options enabled | The backend reads the date-keyed value as its primary monthly counter. Daily, weekly, and all-time totals keep their own keys. |

---

## 🧾 Command

After enabling `StoreMonthTotalsWithDate` on the backend and restarting, run `/vote PreviousMonthsTotals` in game. The command requires `VotingPlugin.Commands.Vote.PreviousMonthsTotals` and opens rankings for previous months with stored dated totals. If no prior month is available, there is no history to display yet.

In **7.2+**, check the stored dated totals and loaded historical rankings after a month change. If a month is missing, confirm collection was enabled for that period before attempting a reset. In **7.1.1**, restart the backend to load the newly finished month.

---

## ⚙️ Configuration Example

```yaml
    ###########################################
    # Month Date Totals
    # Experimental feature
    # Same options apply for proxy servers
    ###########################################

    # Also record monthly totals from votes under MonthTotal-MONTH-YEAR
    StoreMonthTotalsWithDate: false

    # Uses MonthTotal-MONTH-YEAR as the active total tracker
    # Requires StoreMonthTotalsWithDate enabled
    # Early-stage feature; may still have minor bugs
    UseMonthDateTotalsAsPrimaryTotal: false
```

---

## 🔍 Notes

- For history without changing the primary counter, enable only `StoreMonthTotalsWithDate`. Before switching to primary mode on an existing server, back up user storage and verify the current month's dated totals. The backend reads a missing dated value as zero in primary mode.
- If the proxy manages totals, configure the matching options in the proxy's `bungeeconfig.yml` and on each participating backend's `Config.yml`. See [Proxy Setups](/votingplugin/proxy-setups) for shared storage and routing.

