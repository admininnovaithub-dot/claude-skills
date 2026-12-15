# Target checklists (use only the matching section)

Generic starting points. The project's own CLAUDE.md and scripts win over anything here.

## Android app / Play Store
- Version name and version code increased.
- Release build (not debug) from the signing config the project uses. Keystore stays out of git.
- App points to the production API, not a test server.
- Install the built APK/AAB on a real device or emulator: login, main flow, offline or error case.
- Permissions list matches what the app really needs.
- Store listing: changelog text, screenshots current, privacy and data-safety answers unchanged or updated.
- Staged rollout if the store supports it.

## Laravel / PHP (shared hosting, Hostinger)
- `.env` on server has production values; `APP_DEBUG=false`; `.env` not in git.
- Migrations reviewed; database backup taken before running them.
- Caches rebuilt after deploy (config, route, view) and storage links intact.
- File permissions on storage and cache folders.
- Cron and queue workers still configured.
- Smoke test: home page, login, one write action, one email or job if used.

## Next.js / Node
- Production build passes locally with production env values.
- Env vars set on the host; build-time vars need a rebuild after change.
- No secrets in client-side code (`NEXT_PUBLIC_*` is public).
- Health check or main page returns 200 after deploy; check server logs for errors.
- Previous deploy can be restored.

## Static site / landing page
- Links, forms and analytics work. Title, description, social image present.
- Mobile layout checked. Sitemap and robots unchanged unless intended.
