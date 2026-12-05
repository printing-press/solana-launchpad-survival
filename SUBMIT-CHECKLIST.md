# Чеклист сабмита CoinGecko Long Tail (трек Analytics) — до 15.12 23:59 UTC

_Форма: superteam.fun/earn/listing/long-tail-analytics-data-and-media-with-coingecko-data → Submit Now. Призы: 1st $3000 USDC + Lite-план ($5988) и т.д. до 5 места (Analyst-планы). 23 сабмита у трека пока._

## Требования жюри → статус
- [x] Live app: https://printing-press.github.io/solana-launchpad-survival/ (данные свежие, CDN ок)
- [x] Public GitHub repo: printing-press/solana-launchpad-survival (main вычищен: fetcher/analyze/README/PLAN/public; gh-pages плоский — ОБНОВЛЯТЬ ТОЛЬКО git-пламбингом: hash-object+mktree+commit-tree+update-ref, НЕ checkout!)
- [ ] **Демо-видео ≤3 мин** (YouTube/Loom/X, публичное): план — запись IAB-вкладки tab.recording.start (WebM) → конверт webm→mp4 (проверить ffmpeg; если нет — pip install imageio-ffmpeg или запись через browser + PIL-фреймы) → залить как ВИДЕО в X-пост @ivforge_dev (композер принимает mp4 через input.files-трюк) → ссылку на пост в сабмит. Сценарий 60-90с: хук-цифры → чарт ланчпадов → когорты → survivors → футер с атрибуцией.
- [ ] README: добавить .env.example (CG_API_KEY=your_key_here), секции "How Coingecko API is used" (megafilter: networks=solana, age-bands, include=dex; поля reserve_in_usd/pool_created_at/volume) и "How Solana is used" (onchain пулы Solana, Solscan-линки, история про ланчпад-экосистему), 2–4 скриншота в repo (screenshots/), атрибуция «Data from CoinGecko API» по brand.coingecko.com/resources/attribution-guide (в футере дашборds УЖЕ есть ссылка; добавить в README)
- [ ] .env.example создать
- [ ] Заполнить форму: live URL + repo + video link + описание (инсайты: ~2.3% D7, raydium-clmm 54% vs pump-fun 0.5%, градация pump.fun→pumpswap)
- [ ] Проверка: ключей в репо нет (CG_API_KEY только env) ✓; один проект = один трек ✓

## Данные
- data.db пересобран 06.12 (2352 пула, 14 ланчпадов — страницы 30; при желании до-краулить pages 40+ для полноты)
- Live data.json: generated_at 2026-12-05T22:05:45Z ✓

## После сабмита
- X-пост «submitted» с тегами @coingecko_api @superteam
- Записать в SEO_ORDER_STATE + WAKE_LOG
