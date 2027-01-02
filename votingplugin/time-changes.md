---
title: Time Changes
description: ''
published: true
date: '2026-09-27T01:38:58.766Z'
tags: []
editor: markdown
dateCreated: '2025-08-30T22:18:26.884Z'
---

# ⏰ Time Change Handling

VotingPlugin uses **Java’s LocalDateTime** with **ZoneId.of()** to handle time-based features — like daily, weekly, and monthly resets.

---

## ⚙️ Configuration Options

### Automatic resets in 7.2+

Backend `Config.yml` and proxy `bungeeconfig.yml` each default to the following settings.

```yaml
AutomaticTimeChanges:
  Day: true
  Week: true
  Month: true
```

Each flag controls automatic changes detected locally for that period. For example, `Month: false` leaves daily and weekly processing enabled with the other defaults above. Manual force commands still work. A backend can still process a proxy-directed change through `GlobalData` even when local detection is disabled. Check the proxy's flags before relying on a paused reset.

In **7.2+**, shared MySQL backends with local schedules can coordinate the database rollover even without GlobalData. See [shared storage behavior](/votingplugin/global-data-handling). In **7.1.1**, the three independent automatic switches are unavailable.

### 🕐 Time Offset

You can shift the plugin’s internal time relative to your system clock:

    TimeHourOffSet: 0

Examples:
- `TimeHourOffSet: -6` → Runs 6 hours **behind** system time  
- `TimeHourOffSet: 2` → Runs 2 hours **ahead** of system time  

---
    
📅 Weekly Offset (6.19.1+)

You can shift the weekly reset by a number of days using:


    TimeWeekOffSet: 0

Examples:
- `TimeWeekOffSet: 1` → Moves the weekly reset 1 day later
- `TimeWeekOffSet: -2` → Moves the weekly reset 2 days earlier

---

### 🌍 Time Zone (6.13+)

You can define a specific time zone in `Config.yml` using standard Java zone IDs.  
VotingPlugin validates these using `ZoneId.of("YourZoneHere")`.

    TimeZone: 'UTC'
    


This is useful when you want weekly resets to start on a different weekday than the default (Monday).
The offset is applied after timezone and hour offset adjustments.

For example, if your server’s week normally resets Monday at midnight and TimeWeekOffSet: 2,
the weekly reset will now occur Wednesday at midnight instead.

#### ✅ Common Working Examples

| Example | Description |
|:--|:--|
| `'UTC'` | Universal Coordinated Time |
| `'America/Regina'` | Central Canada (no daylight savings) |
| `'America/New_York'` | Eastern Time (auto daylight savings) |
| `'America/Los_Angeles'` | Pacific Time |
| `'Europe/London'` | United Kingdom |
| `'Australia/Sydney'` | Eastern Australia |
| `'Asia/Tokyo'` | Japan |

> Use one of the above examples or check the [IANA timezone list](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) for your region.  
> If invalid, Java will throw an error when loading.

---

### 🧭 Checking Plugin Time

You can view the time VotingPlugin is currently using:

    /av CurrentPluginTime

---

### 🧨 Forcing Time Changes

VotingPlugin 7.2 provides two manual commands with different scopes.

On a standalone or backend server, run this command from the server console:

    /av ForceTimeChange <DAY|WEEK|MONTH>

This runs the selected time-change handling on that server. It does not replace proxy coordination for a network using GlobalData.

On BungeeCord or Velocity, set `GlobalData.Enabled: true` in the proxy's `bungeeconfig.yml` and every participating backend's `BungeeSettings.yml`, then use the proxy command:

    /votingpluginproxy forcetimechange <DAY|WEEK|MONTH>

Use the proxy console or `votingpluginproxy.admin`. The proxy coordinates participating servers only when GlobalData is enabled. Local automatic rollovers are separate.

Use either command only during controlled testing or maintenance, with current backups.

---

### 🚫 Skipping Time Changes on Startup

If you need to skip automatic time changes when the server starts,  
set this in `ServerData.yml`:

    IgnoreTime: true

---

## ✅ Summary

| Setting | Description |
|----------|-------------|
| `TimeHourOffSet` | Adjusts time by a set number of hours. |
| `TimeZone` | Uses a valid Java Zone ID to define your region. |
| `IgnoreTime` | Skips time-change events on startup. |
| `/av CurrentPluginTime` | Displays plugin time. |
| `/av ForceTimeChange <DAY\|WEEK\|MONTH>` | Forces the selected time change on one standalone or backend server. |
| `/votingpluginproxy forcetimechange <DAY\|WEEK\|MONTH>` | Requires `GlobalData.Enabled: true` in the proxy's `bungeeconfig.yml` and every participating backend's `BungeeSettings.yml`; coordinates the change across those backends. |

