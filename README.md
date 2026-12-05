# Solana Launchpad Survival Dashboard

**Which Solana launchpads' tokens still have real liquidity a week and a month after launch?**

Built for the [CoinGecko × Superteam "Long Tail" hackathon](https://superteam.fun/earn) — track **Analytics, Data & Media**. 100% of market data comes from the **CoinGecko API onchain endpoints** (pools megafilter, Solana network). Submitted 06–15 Dec 2026.

## What it shows

- Every Solana DEX pool created in the last 45 days, grouped by launchpad (pump-fun, pumpswap, Raydium Launchlab, Meteora variants, …) and launch week.
- **Survival**: a pool "survives day N" if it was launched ≥ N days ago and *still* holds ≥ $10,000 of liquidity in the latest snapshot.
- Weekly cohorts per launchpad, notable survivors, and median liquidity of still-alive pools.

## Why it matters

Roughly **1 in 40 launchpad pools still has ≥$10k a week later** (≈2.3% overall in the current snapshot) — but the spread between launchpads is dramatic (memecoin bonding curves vs curated/CLMM launches differ by orders of magnitude). The dashboard also surfaces the **graduation mechanic**: successful pump.fun bonding curves migrate to pumpswap, so platform-level survival must be read through that lens (noted on the page).

## Run it

```bash
# 1. Python 3.10+ and the single dependency
pip install requests

# 2. CoinGecko API key (free Analyst access for hackathon builders works)
export CG_API_KEY="CG-..."        # macOS/Linux
set CG_API_KEY=CG-...             # Windows cmd

# 3. Crawl pools (age bands, ~3 min with the Analyst key)
python fetcher.py --hours 1080 --pages 40 --db data.db

# 4. Build the dataset for the dashboard
python analyze.py --db data.db --out public/data.json

# 5. Serve the dashboard
python -m http.server 8765 --directory public
# open http://127.0.0.1:8765
```

Re-running `fetcher.py` daily adds snapshots; survival is recomputed from the latest state each time.

## Files

| file | purpose |
|---|---|
| `fetcher.py` | Crawl the CoinGecko onchain megafilter (Solana, age bands) into SQLite |
| `analyze.py` | Cohort survival stats → `public/data.json` |
| `public/index.html` | Single-file dashboard (vanilla JS + CSS, no build step) |
| `public/data.json` | Latest computed dataset (regenerable; not hand-edited) |

## How CoinGecko API is used

The CoinGecko Pro API is the **only** data source. `fetcher.py` calls `/onchain/pools/megafilter` with `networks=solana`, age-band filters (`pool_created_hour_min`/`_max`), `sort=pool_created_at_desc` and `include=dex`, storing `pool_created_at`, `reserve_in_usd`, `volume_usd.h24`, `fdv_usd`, transaction counts and the DEX relationship for every pool. `analyze.py` turns those raw snapshots into cohort survival statistics — the entire dashboard is derived from these fields. Market data shown is attributed to the CoinGecko API per their [attribution guide](https://brand.coingecko.com/resources/attribution-guide).

## How Solana is used

The dataset **is** Solana onchain state: every row is a Solana DEX pool (program account) with its liquidity and volume as reported through the CoinGecko onchain indexer. The product's entire subject matter is the Solana launchpad ecosystem — pump.fun bonding-curve graduation into pumpswap, Raydium Launchlab/CLMM, Meteora variants — and each notable survivor links to its [Solscan](https://solscan.io) account page for onchain verification.

## Screenshots

![Dashboard — survival by launchpad](screenshots/dashboard.png)

## Data & methodology notes

- Source: CoinGecko Pro API `/onchain/pools/megafilter` (`networks=solana`, age-band filters, `sort=pool_created_at_desc`, `include=dex`), pool attributes (`reserve_in_usd`, `volume_usd.h24`, `pool_created_at`, …). Data © CoinGecko API.
- Thresholds are explicit on the page and in the data: survival = liquidity ≥ $10,000; pools first observed <3 days after creation with <$1,000 are excluded as dust.
- The API key is read from the `CG_API_KEY` environment variable only (see `.env.example`) and never stored in the repo.

## Solana integration

The dataset is Solana onchain DEX pool state (thousands of Solana program accounts per pool). Each notable survivor links to Solscan for onchain verification; the story the dashboard tells is specifically about the Solana launchpad ecosystem (pump.fun graduation mechanics included).
