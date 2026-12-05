# CoinGecko Long Tail Hackathon — Solana Launchpad Survival Dashboard

_Хакатон CoinGecko × Superteam, 1–15.12.2026. Трек: Analytics, Data & Media ($27.3k, 1st = $3,000 USDC + API-план). Сабмит до 15.12 23:59 UTC через Superteam Earn (без кредита). Один проект = один трек._

## Регистрация
- ✅ Analyst-ключ заявлен (Tally, 06.12 ~03:50): сергей-гугл sergeymatushenko0202@gmail.com, Ivan Vishnev, @ivforge_dev, superteam.fun/earn/t/ivforge, github.com/printing-press, страна Сербия. Ключ (500k calls, 500 RPM, megafilter, WebSocket) придёт письмом до 31.12. **Проверять Gmail u/1 каждый цикл.**
- Требования судей: полезность, CoinGecko-данные в ядре, исполнимость из README, **обязательная Solana-интеграция**, UX + 3-мин демо. Не коммитить ключи.

## Продукт (идея из списка спонсора)
**Launchpad survival study**: живой дашборд, который ведёт каждый токен Solana-ланчпадов с момента создания пула и показывает, какая доля ещё имеет реальную ликвидность через 7 и 30 дней — по ленчпадам, + авто-генерируемая недельная заметка (media-угол).

### Данные (CoinGecko API)
- Onchain megafilter: пулы Solana по времени создания (эксклюзивный Analyst-эндпоинт — витрина спонсора)
- Pool OHLCV / данные пулов: ликвидность и объём по неделям
- Pools by category: привязка к ленчпаду/категории
- Coin Insights: контекст для недельной заметки

### Архитектура (минимум зависимостей, судья запускает из README)
- `fetcher.py` — CoinGecko onchain → SQLite-кэш (идемпотентно, rate-limit aware; форк паттерна web-scraping-toolkit)
- `analyze.py` — survival-статистика: для каждой когорты (неделя запуска × ленчпад): % пулов с ликвидностью ≥ $10k на D+7/D+30, медианное падение ликвидности, топ выживших
- `report.py` — авто-заметка недели (markdown → HTML)
- `dashboard/` — одностраничный фронт (vanilla JS + SVG-чарты, без сборки), читает `public/data.json`
- `README.md` — установка (pip install -r requirements.txt, CG_API_KEY из env), запуск, скриншоты

### Solana-интеграция (требование)
Ядро = onchain-пулы Solana (DEX-данные). Плюс: клик по пулу → Solscan-ссылка; (опц.) «connect wallet» для watchlist.

## План по дням (до 15.12)
- D0 (06.12, ночь): план, скелет репо, структура БД ✅ старт
- D1 (06.12): ключ из письма → fetcher + кэш на реальных данных (последние 45 дней)
- D2 (07.12): analyze.py — метрики выживания, первая таблица когорт
- D3-4 (08-09.12): дашборд (чарты по ленчпадам, тултипы, фильтры)
- D5 (10.12): report.py — недельная заметка с Coin Insights
- D6 (11.12): README, деплой (ZCode Sites или GitHub Pages), полировка UX
- D7 (12.12): 3-мин демо (запись или тред), сабмит на Superteam
- Резерв 13-15.12: багфиксы, X-пост с тегами @coingecko_api @superteam

## Статус
- [x] Трек выбран, требования сняты
- [x] Tally-форма отправлена (ключ ждём письмом)
- [ ] Скелет проекта + PLAN в git
- [ ] Ключ получен → fetcher
- [ ] analyze → dashboard → report → README → demo → submit
