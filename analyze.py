"""Launchpad survival analysis — cohort stats from pool snapshots.

A pool "survives day N" if it was launched >= N days ago and still holds
at least SURVIVE_RESERVE_USD of liquidity in the latest snapshot.

Outputs public/data.json for the dashboard:
  - per launchpad: cohorts (launch week), launched count, survivors D7/D30, rates
  - overall timeline, median liquidity retention, notable survivors
Usage: python analyze.py [--db data.db] [--out public/data.json]
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import statistics
from datetime import datetime, timedelta, timezone

SURVIVE_RESERVE_USD = 10_000  # "real liquidity" threshold
MIN_LAUNCH_RESERVE_USD = 1_000  # ignore dust pools that never meant anything
TOP_N = 10


def iso(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def load_pools(con: sqlite3.Connection):
    """First + latest snapshot per pool: (pool_id, dex, name, created_at,
    reserve_now, vol, fdv, txns, price, launch_reserve, age_at_first_obs_days)."""
    rows = con.execute("""
        WITH first AS (
            SELECT pool_id, snapshot_at, reserve_usd, created_at,
                   ROW_NUMBER() OVER (PARTITION BY pool_id ORDER BY snapshot_at ASC) rn
            FROM pools
        ), last AS (
            SELECT pool_id, snapshot_at,
                   ROW_NUMBER() OVER (PARTITION BY pool_id ORDER BY snapshot_at DESC) rn
            FROM pools
        )
        SELECT p.pool_id, p.dex, p.name, p.created_at, p.reserve_usd,
               p.volume_h24_usd, p.fdv_usd, p.txns_h24, p.price_usd,
               f.reserve_usd AS launch_reserve,
               (julianday(f.snapshot_at) - julianday(p.created_at)) AS age_at_first_obs
        FROM pools p
        JOIN first f ON f.pool_id = p.pool_id AND f.rn = 1
        JOIN last l ON l.pool_id = p.pool_id AND l.rn = 1 AND l.snapshot_at = p.snapshot_at
        ORDER BY p.created_at
    """).fetchall()
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="data.db")
    ap.add_argument("--out", default="public/data.json")
    args = ap.parse_args()

    con = sqlite3.connect(args.db)
    pools = load_pools(con)
    now = datetime.now(timezone.utc)

    stats = {}  # dex -> {week: {"launched": n, "d7": n, "d30": n, ...}}
    survivors_recent = []
    for pool_id, dex, name, created_at, reserve, vol, fdv, txns, price, launch_reserve, age_first in pools:
        if not created_at or not dex:
            continue
        try:
            created = datetime.fromisoformat(created_at.replace("Z", "+00:00")).astimezone(timezone.utc)
        except ValueError:
            continue
        age_days = (now - created).total_seconds() / 86400
        # Dust filter applies only when we truly observed the pool near launch
        # (first snapshot within 3 days of creation). Older pools entered the
        # dataset already aged, so their "launch" liquidity is unknown — count them.
        if age_first is not None and age_first <= 3 and (launch_reserve or 0) < MIN_LAUNCH_RESERVE_USD:
            continue
        week = iso(created - timedelta(days=created.weekday()))[:10]  # ISO week start
        s = stats.setdefault(dex, {}).setdefault(week, {"launched": 0, "d7": 0, "d30": 0, "alive_reserves": []})
        s["launched"] += 1
        alive = (reserve or 0) >= SURVIVE_RESERVE_USD
        if age_days >= 7:
            if alive:
                s["d7"] += 1
                if 7 <= age_days <= 14 and reserve:
                    survivors_recent.append({
                        "name": name, "dex": dex, "pool_id": pool_id,
                        "created": created_at, "reserve_usd": round(reserve),
                        "volume_h24_usd": round(vol or 0),
                        "multiplier_from_launch": round((reserve / launch_reserve), 1) if launch_reserve else None,
                    })
        if age_days >= 30 and alive:
            s["d30"] += 1
        if reserve:
            s["alive_reserves"].append(reserve)

    # assemble output
    out_dexes = []
    for dex, weeks in sorted(stats.items(), key=lambda kv: -sum(w["launched"] for w in kv[1].values())):
        tot_l = sum(w["launched"] for w in weeks.values())
        tot_7 = sum(w["d7"] for w in weeks.values())
        tot_30 = sum(w["d30"] for w in weeks.values())
        cohorts_eligible7 = sum(w["launched"] for w in weeks.values())
        out_weeks = []
        for wk in sorted(weeks):
            w = weeks[wk]
            out_weeks.append({
                "week": wk, "launched": w["launched"],
                "survived_d7": w["d7"], "survived_d30": w["d30"],
                "d7_rate": round(w["d7"] / w["launched"], 4) if w["launched"] else None,
                "d30_rate": round(w["d30"] / w["launched"], 4) if w["launched"] else None,
                "median_alive_reserve": round(statistics.median(w["alive_reserves"])) if w["alive_reserves"] else None,
            })
        out_dexes.append({
            "dex": dex, "launched_total": tot_l,
            "survived_d7_total": tot_7, "survived_d30_total": tot_30,
            "d7_rate": round(tot_7 / cohorts_eligible7, 4) if cohorts_eligible7 else None,
            "d30_rate": round(tot_30 / cohorts_eligible7, 4) if cohorts_eligible7 else None,
            "weeks": out_weeks,
        })

    data = {
        "generated_at": iso(now),
        "thresholds": {"survive_reserve_usd": SURVIVE_RESERVE_USD,
                       "min_launch_reserve_usd": MIN_LAUNCH_RESERVE_USD},
        "sources": "CoinGecko API — onchain pools megafilter (Solana)",
        "launchpads": out_dexes,
        "notable_survivors": sorted(survivors_recent, key=lambda x: -(x["reserve_usd"] or 0))[:TOP_N],
    }
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    alive_total = sum(1 for r in pools if (r[4] or 0) >= SURVIVE_RESERVE_USD)
    print(f"pools analyzed: {len(pools)}; alive>=${SURVIVE_RESERVE_USD:,}: {alive_total}; "
          f"launchpads: {len(out_dexes)}; wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
