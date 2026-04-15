# Notifications

> **Note**: The original brief was truncated before fully specifying this file. Expand when the full text is available.

## Stack

- **Backend**: FCM HTTP v1 API via `infrastructure/notifications/fcm.py`.
- **Client**: `expo-notifications` on a dev build (push does not work in Expo Go).
- **Config**: `FCM_SERVER_KEY` in `.env`. Empty key → FCM disabled (dev convenience).

## Scheduling

Phase 0:

- In-process APScheduler (`workers/scheduler.py`).
- Single UTC cron: `notification_send_hour_utc` = 22, `notification_send_minute_utc` = 0. That's 07:00 KST.
- Job: `workers/notification_dispatcher.py:run()` — iterates users, calls `GetDailyRecommendationUseCase` per user, dispatches FCM.

Phase 2:

- Per-user timezone scheduling. For each user's `notification_time` + `timezone`, compute the UTC cron and schedule independently.
- Extract the scheduler to a standalone worker process so the web server can restart without losing schedules.

## Deep links

Every notification includes a data payload with `outfit_id`. Tapping it opens `kstyle://outfit/{outfit_id}` which Expo Router maps to `app/outfit/[id].tsx`. The screen marks `recommendations.opened_at = now()` on mount.

## Persistence

Every send attempt writes a `notification_history` row:

- `sent_at` — always.
- `delivered_at` — if FCM confirms.
- `opened_at` — when the mobile client acks.
- `status` — `sent | delivered | opened | failed`.
- `fcm_token` — captured at send time (tokens rotate).
- `error_message` — populated on failure.

This is essential for debugging "why didn't my user get notified" without guessing.

## Rules

- Never send duplicate notifications for the same `(user_id, recommended_date)`.
- Respect `users.notification_enabled = false`.
- Log every failed send — don't silently swallow FCM errors.
