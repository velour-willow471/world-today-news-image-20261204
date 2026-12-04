[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/velour-willow471/world-today-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/velour-willow471/world-today-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# THE WORLD TODAY — front page for 4 December 2026

A one-page newspaper front page summing up the world's news of
Friday 4 December 2026, built for the make.fun bounty
[`news-image-20261204`](https://make.fun/bounty/news-image-20261204).

![THE WORLD TODAY — 4 December 2026](entry.png)

## The day's stories

1. **Kim heads home from China** — North Korea's Kim Jong Un crossed
   back into his country at dawn on Friday aboard his private train,
   leaving Tianjin after talks with Xi Jinping in Beijing. KCNA said
   the first state visit advanced relations to a "new higher stage".
   *(Reuters; KCNA via Korea JoongAng Daily)*
2. **Senators grill Nvidia's Huang** — Nvidia chief Jensen Huang faced
   hours of Senate questions on China chip ties, a $25m ballroom gift
   and an affair with a woman US intelligence suspects is a spy.
   Senators will subpoena Commerce chief Lutnick if he skips a
   Dec 17 hearing. *(Reuters; The Hindu BusinessLine)*
3. **Flipkart chief steps down today** — Kalyan Krishnamurthy leaves
   after 11 years at the helm. Ex-BlackRock Asia-Pacific chair Rohit
   Bhagat takes over as CEO in late February; Balaji Thiagarajan leads
   in the interim. *(Walmart; The Hindu BusinessLine)*
4. **Sindarov still two clear** — Gukesh and Sindarov drew game eight
   in 41 moves at the World Chess Championship in Geneva. Sindarov
   leads 5–3 with six games left; Gukesh must win to save his title.
   *(Chess.com; ChessBase)*
5. **Nikkei edges up; jobs due** — Tokyo's Nikkei opened 0.1% higher,
   led by chip stocks. Investors now await the US November jobs
   report, due later today. *(Dow Jones; WSJ)*

Ticker: Trump speaks at TSMC's Arizona groundbreaking today, then
keynotes the Reagan National Defense Forum.

Every story on the page happened, or was first reported, on
4 December 2026. Stories from earlier days (the UAE's exit from the
Sudan Quad on 2 Dec, the UN's $2.8bn Horn of Africa appeal on 2 Dec,
the Çorum earthquake and the WMO El Niño warning on 3 Dec, Bitcoin's
14% plunge on 3 Dec) were checked and deliberately left out.

## How it is built

- `draw.py` draws the whole front page with Pillow: masthead, the
  armoured-train illustration, the Capitol-and-chip, the Flipkart
  storefront, the chessboard and the market chart are all vector
  shapes drawn in code. No photo, no copied artwork.
  Run it with `python3 draw.py` (writes `out/entry.png`).
- `main.py` is the entrypoint: using only the Python standard library
  it copies the committed `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`), so
  both sandbox runs write byte-identical output.
- `entry.png` is 1024×1024, 162,103 bytes (under the 1 MiB cap).
  `draw.py` re-renders and `main.py` re-runs produce the identical
  SHA-256.

## License

MIT — see [LICENSE](LICENSE).
