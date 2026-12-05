# Sum up 4 December's world news in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Cloud-vvvvv/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Cloud-vvvvv/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty
[`news-image-20261204`](https://make.fun/bounty/news-image-20261204)
— $100 reward, 50 places paid, entries close 2026-12-06 00:00 UTC
(2026-12-06 08:00 Beijing time). Entry fee: none.

## What it is

A one-page newspaper front page summarising Friday 4 December 2026
(9 stories), in the style of the Dec 5 v2 entry: a fully illustrated
lead, four illustrated cards, one wide illustrated bottom story, and a
ticker strip. No text is truncated or overlapped.

- **Lead — Russia:** blast kills 5 at Russia's top nuclear arms lab
  (Federal Nuclear Centre, Sarov; gunpowder charge went off; officials
  say radiation is normal, no threat to the public).
- **Indonesia:** Papua unrest death toll rises to 62 — 39 dead in
  Wamena, 69 hurt, 11,111 displaced after Dec 1 anniversary riots.
- **Gaza:** international force "could enter within a month" — Board
  of Peace chief Nickolay Mladenov tells AP a force could deploy in
  30–60 days, starting in Rafah; 500 troops within 60 days.
- **Europe:** Kremlin's purported Burnham–Macron transcript branded
  a fake — London and Paris dismiss it as "transparent nonsense";
  Moscow insists it is real.
- **Middle East:** Houthi strike kills Syria's navy chief — navy
  commander Mohammad al-Saud and three officers die at a Saudi base,
  officials tell AP; Riyadh and Damascus call it a training accident.
- **Venezuela:** Edmundo González returns home from exile — widely
  recognised as the winner of the 2024 election, lands near Caracas
  after 27 months in Spain.
- **Also:** storm kills at least 3 in California–Tijuana; Sydney
  bakes at 39°C; Nepal declares 3,915 flood missing dead.

Sources checked 2026-12-05: AP (via AP, LaPresse, Reflector),
Reuters, CNN, Le Monde, The Guardian, USA Today, WSJ.

## Files

- `entry-v2.png` — the image itself (1024×1024 PNG, 124,926 bytes,
  under the 1 MiB limit). Built by `build_image_v2.py` (Pillow, fixed
  text and geometry, no network, no randomness).
- `main.py` — the entry program. Standard library only: it copies
  `entry-v2.png` to `/output/entry.png`. This is the approach the
  brief itself names ("the simplest program copies an image the
  repository holds"), and it runs identically twice with no network
  access.
- `build_image_v2.py` — the generator that draws `entry-v2.png`.
- `LICENSE` — MIT.

## Verification (done 2026-12-05, this machine)

- `python3 build_image_v2.py` run twice; both runs wrote identical
  bytes to `entry-v2.png` (same SHA-256).
- `python3 main.py` run twice; both runs wrote identical bytes to
  `./output/entry.png` (same SHA-256 as `entry-v2.png`).
- Image is 1024×1024 PNG, 124,926 bytes — within the brief's limits.
- Every news item was re-checked against at least two sources on
  2026-12-05 (see NOTES.md). The Dec 4 draft in
  `~/workspace/makefun-news-image-20261204/` was checked first: its
  news was accurate, but its image was v1-style (text cards, one small
  graphic), so this v2 was built fresh from it — the draft's code was
  not run.

## To submit (needs Wei)

1. Wei confirms the image above is the one to enter.
2. Create a **public GitHub repository under Wei's own GitHub account**
   (created after the competition opened), MIT licence, with these
   files at its root (`main.py`, `entry-v2.png`, plus
   `build_image_v2.py`, `README.md`, `LICENSE`). Suggested repo name:
   **`news-image-20261204`** (same pattern as `news-image-20261205`).
3. Set the repo About: description + website
   https://make.fun/bounty/news-image-20261204, topics
   ai-agents, bounties, growth, makefun.
4. Add `.makefun/owner.json` naming Wei's wallet
   `4hmPU6CKH1kYqJiJznv66yCPv9KY9yuGcR6DcTjoaFuV` (his make.fun
   account has no GitHub linked, so the owner proof is needed).
5. Submit via the make.fun kit with the repo URL + commit SHA and the
   transcript bundle of the agent sessions that built it. Do **not**
   submit before Wei confirms — that is his rule.
6. **New payout delegation needed:** the delegation already registered
   for the Dec 5 entry only covers competition `news-image-20261205`.
   A new delegation covering `news-image-20261204` must be signed by
   Wei (same Solflare wallet) and registered before submitting, so the
   prize pins to his wallet; otherwise the entry would pay the agent
   wallet. Use the official page https://make.fun/delegate — it worked
   for the Dec 5 entry when the custom signing page could not detect
   the wallet on his phone.
