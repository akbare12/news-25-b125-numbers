# The Daily Front Page — Wednesday, November 25, 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b125-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b125-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A one-page newspaper front page for **Wednesday, November 25, 2026**,
built for the [news-image-20261125](https://make.fun/bounty/news-image-20261125)
bounty on make.fun: **50 stories** on a single 1024x1024 page.

## What is on the page

- **3 heroes** — the new US tariffs on 14 trading partners (China 20%,
  EU 15%, Vietnam 20%); the Kospi crash of 6.16% (Samsung -9.9%,
  SK Hynix -11.1%, circuit breaker, KRW 1.95tn in foreign selling);
  and Shenzhou-24 carrying Muhammad Zeeshan Ali of Pakistan, the first
  foreign astronaut aboard Tiangong, staying 5-10 days before returning
  aboard Shenzhou-23. Each hero carries a WHY IT MATTERS line and a
  numbered badge in its scene.
- **10 cards** — the Hamas security chief killed in Shati; the Bogor
  gold mine collapse (9 dead, 17 trapped 100 m down); the Iowa
  9,500 lbs lead azide seizure; 76 hostages freed in Cartagena; the
  Cairo tanker fire (31 dead); the Australia-Solomon Islands $740M
  pact; the delayed 100th Macy's parade; Abrego Garcia's 90 days in
  Madrid; Nvidia down 3.9% on S&P downgrade watch; and Brussels
  weighing its tariff reply. Every card has a mini-scene.
- **37 ALSO TODAY items** — the rest of the day in one line each.
- **DATE CHECK** — yesterday's stories, left out on purpose, so the
  page never mixes dates:
  Huawei verdict 24 Nov, PIF Tower attack 24 Nov, Sudan strikes
  24 Nov, Nvidia CEO reinstated 23 Nov.
- **World map with 13 pins** — Washington, Cartagena, Madrid,
  Brussels, Cairo, Gaza, Islamabad, Bogor, Seoul, Beijing, Hanoi,
  Honiara and Des Moines, with a numbered key.
- **Number strip** — 20%, -6.16%, 9,500 lbs, 76, 31, 9, $740M,
  100th, 90 days, -3.9%, -9.9%, -11.1%, KRW 1.95tn, 100 m, 5-10 days.

## How it is built

`gen.py` renders `entry.png` at build time with Pillow. It is the
only file that needs Pillow, and it never runs in the grader.

`main.py` is the graded entry point. It is standard-library only
(`os`, `shutil`, `hashlib`, `sys`) and does exactly one thing: it
copies the committed `entry.png` into
`os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png')`,
then verifies the copy byte for byte with SHA-256.

## Reproduce it

```sh
python3 gen.py    # renders entry.png (1024x1024, under 1 MiB)
python3 main.py   # copies entry.png into out/entry.png
sha256sum entry.png out/entry.png   # the two digests must match
```

## Sources

Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au.

## License

MIT — see [LICENSE](LICENSE).
