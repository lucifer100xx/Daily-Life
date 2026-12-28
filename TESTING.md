# DailyTrack V8 verification

The checks below ran against the delivered static app on Windows in Chromium, using isolated browser profiles and test data. The original HTML backup was verified byte for byte against the input.

| Area | Executed result |
| --- | --- |
| Original schedule and legacy data | Preserved seven timetable days, six courses, and nine class blocks. Migrated dated study, wellness, task completion, and assignment records. Archived an undated journal and task notes, then assigned them to a verified matching weekday. |
| Planner and rollover | Created and edited a task, detected an overnight overlap, toggled a subtask, undid completion, rescheduled a task, and changed the routine mode for one date. Verified that an existing task title survived a template revision and template deletion. Crossed the Saturday-to-Sunday boundary in Asia/Dhaka and verified creation of the new checklist and continued display of the prior night’s sleep. |
| Focus | Tested start, pause, resume, break skip, blank-duration validation, refresh recovery, and closing and reopening the tab after an interval elapsed. Checked exact-once recording, active-time segments across a long pause, and an in-app completion alert with snooze and replay. |
| Academic, Projects, Roadmap | Added an exam, completed a syllabus item, logged attendance, calculated a credit-weighted GPA, created a project, dragged it between Kanban columns, and checked off a roadmap topic. |
| Journal and Wellness | Recorded an 8.5-hour overnight sleep period from bedtime and wake time. Verified journal autosave after reload, historical entries, and safe rendering of user-entered markup. |
| Analytics and backups | Verified a selected date range against fixture totals. Opened exported CSV and JSON and checked actual study minutes. Validated backup preview and replace restore. Rejected corrupted JSON, impossible dates, and a backup containing duplicate task IDs. |
| Storage and offline | Saved and reloaded 430 dated journal and routine records through IndexedDB. Reloaded the app shell and those records without a connection. Opened the HTML directly and loaded all six WebP images. |
| Layout and accessibility | Checked 360, 390, 768, 1024, 1366, and 1920 px widths. The page stayed within the viewport and the calendar remained available. Checked mobile More navigation, the monthly planner, date shortcuts, keyboard focus and dialog dismissal. An axe-core WCAG A/AA scan found no violations on the ten default pages. |
| Browser and PWA | Walked all ten pages without browser console or page errors. Chrome’s persistent-profile check reported a valid manifest, an active service worker, and zero installability errors. |
| Cloud sync | Two isolated Chromium sessions against mocked Supabase Auth and REST verified legacy cloud import, account isolation, independent field merges, same-field conflict retention, a rejected stale write, retry, and recovery after a simulated server error. |
| Database permissions | Applied the SQL migration twice in PGlite. Verified private rows across two authenticated users, anonymous access rejection, legacy-row ownership, and rejection of competing stale writes. |

A hosted Supabase project was unavailable, so live sign-in, signup confirmation email, and live PostgREST behavior remain unverified. Physical Android and iOS installation and operating-system alert delivery remain unverified. The PWA requires a successful first load on localhost or HTTPS. Scheduled reminders depend on the app being open.

The V7 HTML backup SHA-256 is `0DA4EE33188A42AF4726465C2CD6B7354062D705C0B929AF7B9CE1F9A7BA1F31`.


## Watercolor edition — December 28, 2026

- New browser regression: `tests/browser-themes.py`; use a local static server and Chromium with an isolated synthetic workspace, blocking the external stats/cloud endpoints.
- Exactly three supported themes, visual snapshots at 1440×1000 and 390×844; 18 theme/viewport combinations (320, 390, 768, 1024, 1440, 1920) with no horizontal viewport overflow.
- All ten existing pages rendered; current routine, actual study minutes, actual course/DevPath data and weekly planner; no lost historical synthetic journal or preference after reload.
- Legacy V8 theme values map without deleting other fields; unsupported backup theme rejected.
- Existing timer starts/pauses; mobile navigation and seven scrollable weekly columns verified.
- Service worker installs (all local assets present); offline refresh preserves journal and selected theme. No local HTTP errors or app JS exceptions. Production Supabase and native-device installation were not tested in this run.

## Reference artwork refinement — December 28, 2026

Actual Chromium screenshots captured with isolated synthetic data for all three themes in desktop 1440×1080 and phone 390×844, including below-fold mobile content. This is a rendered app, not an image of a fabricated interface. Artwork is alpha WebP and its computed background is checked for each theme; mobile progress artwork has a nonzero visible width and appears above the fold. The revised mobile timeline shows six blocks and links to the full day. All three themes × six viewport sizes passed without horizontal page overflow, real dashboard data, ten page routes, seven weekly columns, focus link start/pause, legacy backup validation, theme persistence and offline journal reload. No local HTTP errors or application JS exceptions. Production account/cloud data were not accessed; native device install and sync remain outside this regression.
