# GEN43 — file-name timestamp erratum (written 2026-11-29 21:07 CT)

**What went wrong.** The standing rule is that versioned file names carry the date and time. From Round 8 onward,
Claude wrote the time in the names by guessing instead of reading the clock, and the guesses ran ahead of real time.
Claude also wrongly told Sam the workspace clock was fast; it is correct (it matches America/Chicago).
The files are **not renamed**, because ChatGPT's reviews and the sorter's KNOWN_FULL list cite them by these names
and hashes. This table records the real build time (file modification time, America/Chicago) for each.
Times written inside these zips (log headers such as "~22:20 CT") are affected in the same way.

| File name (as issued) | Real build time (CT) | SHA-256 |
|---|---|---|
| GEN43_ROUND8_2026-11-29_2115.zip | 2026-11-29 20:45 | `64518c738be65f6b784db4ffe6d65632c5329e4f1b6385e35ab0917c4be21949` |
| GEN43_ROUND9_2026-11-29_2135.zip | 2026-11-29 20:48 | `50a22c5f4b23fe8cb8686b0f5b19a197aaa471cf754a469b7f6e97f9fe7cf442` |
| GEN43_ROUND10_2026-11-29_2205.zip | 2026-11-29 20:55 | `5bbb607b80418b669497e84843f2bbaa35ded5a6c4abd583277ef4443e431fca` |
| GEN43_ROUND11_2026-11-29_2230.zip | 2026-11-29 21:00 | `7b722be4a360b43426de6c3eba518c168ce17798da17879a11b616aa65156db4` |
| GEN43_ROUND12_2026-11-29_2125.zip | 2026-11-29 21:06 | `aa78c1c64478fb270129f66a0e2a64b5cb13c0c6a7209ed823c730a55d3904b8` |
| bhmap_sort_2026-11-29_2115.py | 2026-11-29 20:45 | `585960c5f77a34c09ceae5d0b13eea5c4889e28a4b8ddc657cf4712a4d0dbd7d` |
| bhmap_sort_2026-11-29_2135.py | 2026-11-29 20:48 | `f4ab4b0c32c8eb9510104765fd82ae2083ba9f2fe80a091b621f8210e9306da7` |
| bhmap_sort_2026-11-29_2205.py | 2026-11-29 20:55 | `dc5de73e4b9c2de8390ce8eb9704a4b65cce2afd8cb1e9b99b9f51b1f1b2d1af` |
| bhmap_sort_2026-11-29_2230.py | 2026-11-29 21:00 | `726bb340c0adba1860f4e0c420dd898775d59fdc0a6de69310ab3307f6127e8f` |
| bhmap_sort_2026-11-29_2125.py | 2026-11-29 21:06 | `003a4dfb4610e206f6a70c4b1b5c507e316e3bd8e3a93b2382d48df3cff446a7` |

Files issued before Round 8 (B1 drafts up to 2005, Round 5, Round 7, run kits) were checked: their names run ahead of
the real build time by up to about 40 minutes (for example GITHUB_UPDATE_B1_DRAFT_2026-11-29_2005.zip was built at 19:23).
They are left as issued for the same reason.
From now on Claude reads the clock (America/Chicago) before naming any file.
