# Frontend Rules — Expo / React Native / TypeScript

> **Note**: The original brief was truncated before fully specifying this file. Expand when the full text is available.

## Stack

- Expo SDK 51+, Expo Router v3 (file-based routing under `mobile/app/`).
- TypeScript strict mode.
- State: React built-in hooks for MVP. No Redux, no Zustand yet.
- API client: axios with typed wrapper in `mobile/services/api.ts`.
- Push: `expo-notifications` + Firebase Cloud Messaging. **Requires a dev build** — push does not work in Expo Go.

## Routing

File-based via Expo Router. Structure:

```
mobile/app/
├── _layout.tsx              root stack layout
├── index.tsx                entry redirect
├── (tabs)/
│   ├── _layout.tsx          tab bar
│   ├── index.tsx            daily recommendation screen
│   └── saved.tsx            saved outfits
└── outfit/
    └── [id].tsx             outfit detail (deep-link target)
```

Deep link scheme: `kstyle://outfit/{id}` (see `app.json` `scheme`).

## API client conventions

- One `api` object exported from `mobile/services/api.ts`.
- Grouped by resource: `api.recommendations`, `api.users`, `api.outfits`, `api.health`.
- Request interceptor attaches device id in Phase 1.
- Response interceptor surfaces 503 (cold start) as a user-friendly error.
- Base URL from `EXPO_PUBLIC_API_URL`, fallback `http://localhost:8000`.

## TypeScript types

- All backend-shaped types live in `mobile/types/index.ts`.
- Never inline response shapes inside components.
- Prefer discriminated unions over optional fields for enums.

## Components

- Dumb, stateless components in `mobile/components/`.
- Hooks in `mobile/hooks/` own data-fetching + cache.
- Screens in `mobile/app/...` compose hooks + components. No fetch calls in screens directly.

## Styling

- `mobile/constants/theme.ts` — colors, spacing, typography.
- Keep it flat. No styled-components / NativeWind in MVP.

## Push notifications

- Register for push token on first app open after permission grant.
- Send token to backend via `POST /api/v1/users` or update endpoint.
- Deep link handler routes tapped notifications to `outfit/[id]`.
- Dev build required — document this in onboarding for any new contributor.
