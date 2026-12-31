## 2026-12-31T00:44:39.357409+00:00

First version.

Sources consulted: Getting Started With the Sefaria API, Tutorial: The Dvar Torah Outliner, 🕍 Sefaria API Intro. 🚀 What Is Sefaria?, Sefaria API - PublicAPI, GitHub - Sefaria/developer-docs: Repo automatically syncs with the markdown docs on developers.sefaria.org. · GitHub, Texts (v3), API Documentation · Sefaria/Sefaria-Project Wiki · GitHub (GPL-3.0), Raycast Store: Sefaria, Sefaria, @apiverve/fortunecookie - npm, Fortune Cookie Generator API — APIVerve, Fortune Cookie - Free Online Fun Tool & API, Fortune Cookie Generator API Documentation - APIVerve Developer Guide, The Wisdom of Confucius - Now Available in an API - Larry Price, GitHub - larryprice/fortune-cookie-api · GitHub (MIT), Fortune Cookie API, GitHub - apiverve/fortunecookie-api: Fortune Cookie Generator creates authentic fortune cookie messages including wisdom, predictions, advice, humor, and motivational quotes. · GitHub (MIT), @apiverve/fortunecookie, Fortune Cookie

## 2026-12-31T00:45:49.558121+00:00

Added fortunes.py and the on-screen fortune and word names.

## 2026-12-31T00:47:38.892271+00:00

Added send_day setting; default is now weekly on Monday.

## 2026-12-31T01:06:12.849420+00:00

1.1.0: fortunes from the ViewBits API with built-in Chinese words; built-in fortunes are the backup.

## 2026-12-31T01:09:40.831776+00:00

Fortune line is now text (UOM 145) so the node shows the actual fortune.

## 2026-12-31T01:11:33.542144+00:00

Fortune line: UOM 25 with text=, since UOM 145 showed "201 Text" on screen.

## 2026-12-31T01:15:27.066977+00:00

Fortune words saved as the value label so the screen shows them.

## 2026-12-31T01:18:11.006506+00:00

Fix Crack a Cookie: waiting for the profile reply on the command thread blocked it; send now runs on its own thread, and a label failure no longer stops delivery.

