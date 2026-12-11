# DailyTrack V8.0 — Personal Life OS

DailyTrack Samurai Edition runs as a static, offline-first web app. The original timetable supplies seven weekly schedules, six courses, nine recurring class blocks, the meal rhythm, and the six DevPath phases.

## Run locally

Open [index.html](index.html) for a direct-file preview. For installation and the offline app cache, serve the folder from localhost or HTTPS. From PowerShell in this folder, run:

```powershell
py -m http.server 8000 --bind 127.0.0.1
```

Open [DailyTrack on localhost](http://127.0.0.1:8000/index.html). After the first online load, compatible browsers can install DailyTrack from their app or address-bar menu. To deploy, publish `index.html`, `manifest.webmanifest`, `sw.js`, and the complete `assets` folder together. Keep backups and SQL files in your private workspace.

## Move data from V7

1. If you use V7 from another address or opened its HTML directly, export JSON from V7 first. In V8, open **Settings → Cloud and backup → Import backup** and choose **Merge backup**.
2. When the two versions use the same site origin, V8 reads supported local keys on first launch. Original browser keys stay available and the legacy archive keeps a copy of the source.
3. Open **Settings → Legacy archive → Assign dates** to place weekday-indexed progress, task notes, energy and journal entries on matching calendar dates. Dated imports retain their dates.
4. Export a V8 backup from Settings before moving to another browser profile. The app downloads a copy of the current workspace before a merge or replacement. The original HTML is in [index1.original.html](index1.original.html).

Local data uses IndexedDB with small local checkpoints. Dated tasks keep their own titles and times. Changing or deleting a template affects future, unsnapshotted dates. Calendar records, journal entries and wellness logs use the selected time zone, which defaults to Asia/Dhaka.

## Configure optional cloud sync

1. In your Supabase project, run [supabase-v8.sql](supabase-v8.sql) in the SQL Editor. The V8 table uses owner-specific Row Level Security and version-checked writes. The migration preserves the legacy table and its records when present.
2. In **Settings → Cloud sync**, enter the project's HTTPS URL and a publishable key or legacy anon key. Sign in with your existing Supabase Auth account, or enable the email provider and create an account. The Supabase Auth redirect allowlist must include the deployed app URL if you use email confirmation.
3. After signing in, the app opens that account’s workspace. Sync retrieves existing V7 cloud records into the dated collections and legacy archive. To bring device-only data into the account, export from the device workspace, sign in, then merge that backup.
4. Use **Sync now** for an immediate check. Simultaneous changes to different fields merge. When the same field differs, Settings shows both values under **Sync conflicts**. [Supabase API keys](https://supabase.com/docs/guides/getting-started/api-keys) · [Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security)

## Daily behavior

- Use the calendar or date picker to open past and future dates. Planner supports daily, weekly and monthly views, one-time and recurring tasks, rescheduling, overlap prompts, template revisions, and date-specific modes.
- Focus tracks elapsed time from timestamps even when a tab pauses or reloads. Active intervals resume on the initiating browser. Finished intervals sync with workspace records. A session belongs to the date it starts, and time-of-day analytics use its active segments.
- A manual daily study total includes focus already logged for that date. Use **Add a separate study block** for additional work. The report counts the larger of the daily total and individual study records, and project time has its own total.
- A grade, attendance percentage, exam, or project appears after you enter actual data. Wellness has separate records and optional habit scoring. Your weights and the scoring formula live under **Settings → Goals and productivity**.
- Reminders are checked while the app is open. System alerts depend on browser permission and device settings. Notifications also appear in the app’s history.
- Use **Analytics → Print** for reports and **Planner → Week → Print** for a weekly schedule. Export a full JSON backup separately from analytics and journal reports.

See [TESTING.md](TESTING.md) for the executed checks and remaining verification limits.

## Artwork

The visual reference was supplied as a PNG in Downloads. The six runtime WebP files are separate illustrations generated with the built-in ImageGen tool, then resized and compressed locally. Dashboard elements use live HTML, CSS and SVG. The PWA icons are in `assets/icon-192.png` and `assets/icon-512.png`.

### ImageGen prompt set

- `assets/hero-sunset.webp` — Generate a wide background-only game environment illustration, landscape 3:2, for a premium dark Japanese autumn productivity dashboard. Cinema-grade polished realistic digital painting with delicate anime background craftsmanship. Snowcap Mount Fuji under a coral orange sunset centered at 60% x, low glowing round sun at 72% x, three-tier glowing Japanese pagoda at 88% x, branches of vivid crimson maple leaves framing top. LEFT THIRD remains almost without detail in very dark navy misty forest for light text overlay. Fuji peak, sun and pagoda all visible inside the middle horizontal 50% of image height so they survive wide cropping. Palette deep midnight #080C12, charcoal, muted violet mountain, molten orange, scarlet. High atmosphere. No text, no UI, no panels.
- `assets/samurai-moon.webp` — Portrait 2:3 background art only, premium cinematic Japanese landscape in a meticulously painted semi-real game background style. Lone dark samurai silhouette standing on a rocky ridge, seen from behind, against a giant glowing orange full moon. Crimson maple branches in lower corners, midnight soft haze above, tall grasses and rocky texture below. Warm rim lighting, restrained palette of deep midnight blue, red orange and charcoal. Person and moon centered in lower two-thirds. No lettering, no UI.
- `assets/focus-lantern.webp` — Wide background-only landscape illustration for a small dark interval timer card, premium cinematic Japanese interior at sunset, exquisitely detailed game environment painting. Antique square glowing shoji lantern low at far left edge, a few scarlet maple leaves entering at upper left edge, Japanese shoji window with distant twilight at far right edge, dim near-black charcoal center as text negative space. Warm amber highlights, reddish brown and muted navy. No text, objects centered at edges, no UI.
- `assets/autumn-leaves.webp` — A sparse decorative branch of vivid crimson Japanese maple leaves, foliage diagonally placed along the outer right and lower edges, art for layering over the edge of a dark Japanese cinematic productivity dashboard. Delicate detail, glowing warm rim light. Real alpha background, clean cutout, no shadows outside the foliage, no text, no UI.
- `assets/mountain-footer.webp` — Wide atmospheric Japanese late autumn mountain landscape background illustration, premium realistic game environment painting. Foreground jagged rocks and vivid red maple branch concentrated at the far right and bottom edge with a few drifting leaves, large dark navy negative space center and left, distant dark mountain silhouettes and wisps of rust tinted dusk mist. No text or UI.
- `assets/avatar.webp` — Square icon portrait for a Japanese autumn themed personal productivity dashboard. Painted backlit portrait of anonymous samurai in dark clothing and a modest traditional travel hat, waist up, sunset orange and muted cherry red behind, deep charcoal silhouette. Strong graphic clarity at tiny sizes, no lettering, no UI.

