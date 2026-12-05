# Чеклист сабмита CoinGecko Long Tail (трек Analytics) — до 15.12 23:59 UTC

_Форма: superteam.fun/earn/listing/long-tail-analytics-data-and-media-with-coingecko-data → Submit Now. Призы: 1st $3000 USDC + Lite-план ($5988) и т.д. до 5 места (Analyst-планы). 23 сабмита у трека пока._

## Требования жюри → статус
- [x] Live app: https://printing-press.github.io/solana-launchpad-survival/ (данные свежие, CDN ок)
- [x] Public GitHub repo: printing-press/solana-launchpad-survival (main вычищен: fetcher/analyze/README/PLAN/public; gh-pages плоский — ОБНОВЛЯТЬ ТОЛЬКО git-пламбингом: hash-object+mktree+commit-tree+update-ref, НЕ checkout!)
- [ ] **Демо-видео ≤3 мин** — Plan B (рекордер IAB СЛОМАН: «MediaRecorder did not start», tab.recording.start бесполезен):
  1. Открыть live-дашборд в IAB; цикл в node_repl: scrollBy(0,120) → tab.screenshot() → сохранить кадр PNG в products/coingecko-longtail/frames/frame_%03d.png (30-40 кадров, между кадрами waitForTimeout 800мс) — covers hero→cards→чарт→когорты→survivors→футер.
  2. ffmpeg (imageio_ffmpeg бинарник уже стоит: C:\Users\User\AppData\Local\Programs\Python\Python312\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe): `-framerate 1.5 -i frames/frame_%03d.png -vf "scale=1280:720" -pix_fmt yuv420p -r 30 demo.mp4` (~20-25с ролик).
  3. Залить mp4 в X-пост @ivforge_dev (input[type=file] принимает video/mp4 — тот же DataTransfer-трюк; дождаться обработки видео) + текст-подпись «Demo: Solana Launchpad Survival — built for @coingecko_api × @superteam Long Tail hackathon» + ссылки.
  4. Ссылку на пост → в форму сабмита (demo video = X link — разрешено явно).
- [ ] README: добавить .env.example (CG_API_KEY=your_key_here), секции "How Coingecko API is used" (megafilter: networks=solana, age-bands, include=dex; поля reserve_in_usd/pool_created_at/volume) и "How Solana is used" (onchain пулы Solana, Solscan-линки, история про ланчпад-экосистему), 2–4 скриншота в repo (screenshots/), атрибуция «Data from CoinGecko API» по brand.coingecko.com/resources/attribution-guide (в футере дашборds УЖЕ есть ссылка; добавить в README)
- [ ] .env.example создать
- [x] Демо-видео ГОТОВО И ОПУБЛИКОВАНО: https://x.com/ivforge_dev/status/2129351588598960491 (mp4 18с, кадры+ffmpeg; рекордер IAB мёртв)
- [ ] ФОРМА (механика проверена на TokenPocket): ОДИН cua-клик Submit Now (с uncover pointer-events) → ждать → поля: "Add a link"=live URL (fill), "Add a tweet's link"=демо-пост (fill; там же X-verify), 2x"Add a link..."=репо+видео, tiptap-поля: описание проекта (JS focus + cua.type: трек Analytics, соло-билдер, данные CoinGecko megafilter 2.3k+ пулов, инсайты D7 2.3%/54% vs 0.5%/градация, daily refresh), чекбокс terms → реальный cua-клик Submit. Если диалог закрылся — НЕ кликать повторно вслепую, снять скриншот.
- [ ] Заполнить форму: live URL + repo + video link + описание (инсайты: ~2.3% D7, raydium-clmm 54% vs pump-fun 0.5%, градация pump.fun→pumpswap)
- [ ] Проверка: ключей в репо нет (CG_API_KEY только env) ✓; один проект = один трек ✓

## Данные
- data.db пересобран 06.12 (2352 пула, 14 ланчпадов — страницы 30; при желании до-краулить pages 40+ для полноты)
- Live data.json: generated_at 2026-12-05T22:05:45Z ✓

## После сабмита
- X-пост «submitted» с тегами @coingecko_api @superteam
- Записать в SEO_ORDER_STATE + WAKE_LOG
