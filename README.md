# Daily Life V8 — Personal Life OS

Daily Life Watercolor Edition runs as a static, offline-first web app. The original timetable supplies seven weekly schedules, six courses, nine recurring class blocks, the meal rhythm, and the six DevPath phases.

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

## Artwork and appearance

Three supported themes: **Original Watercolor** (default), **Morning Garden** and **Monsoon Notebook**. Change them from the top-bar sun icon or Settings. Previous appearance settings map to a corresponding new theme; routine, profile, history, sync scope, categories, and backup format remain V8-compatible.

Original vector landscape art, paper grain, botanical ornament and app icons are shipped locally in assets. Playfair Display and Caveat are bundled as subsets under their included SIL Open Font Licenses. The Dashboard uses real stored schedule, study, course, roadmap and wellness records, never mock statistics. Weekly calendar uses horizontally scrollable day columns on small screens, with existing drag/reorder and edit controls. Current study blocks link directly to the existing focus timer, without discarding an active interval.

The updated service worker precaches every shipped asset so the previously missing images no longer block PWA installation. Original backup HTML and SQL remain unchanged.

### Reference artwork edition

The three theme palettes now include separately generated original watercolor illustrations in `assets/art-original.webp` (sage hills, warm ochre and sun), `assets/art-morning.webp` (garden flowers, tea and a potted plant), and `assets/art-monsoon.webp` (rainy Bangladesh river and rural home). Their transparent edges blend into real UI cards and sidebar; not a static screenshot. The three locally compressed WebP files and Nunito font subset are available offline. Nunito's SIL OFL is included.

The Original Watercolor desktop prioritizes the three reference panels (timeline, focus, priorities); its mobile flow prioritizes a large illustrated progress card followed by routine rows. Morning Garden / Monsoon Notebook retain a prominent contextual current routine. All remaining study/analytics cards are still present. The compact mobile timeline previews up to six actual blocks; use **View full day** for the complete plan and existing editing/reorder features. The wellness rings display real water, movement, sleep, meals and mood data; sleep compares to the actual planned overnight sleep task and movement indicates whether activity was logged, not an invented time goal.
