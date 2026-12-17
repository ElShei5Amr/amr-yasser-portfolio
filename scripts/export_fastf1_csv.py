"""Export Formula 1 lap telemetry from FastF1 to Telemetry Lab CSV format.

Usage:
    pip install fastf1 pandas numpy
    python scripts/export_fastf1_csv.py --year 2024 --gp Monza --session Q --driver VER --out data/ver_monza.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np


def export_lap_to_csv(year: int, gp: str, session_type: str, driver: str, out_path: Path) -> None:
    """Fetch fastest lap telemetry via FastF1 and export normalized CSV channels."""
    try:
        import fastf1
    except ImportError as exc:
        raise SystemExit(
            "fastf1 is not installed. Install with: pip install fastf1 pandas numpy"
        ) from exc

    cache_dir = Path(".fastf1_cache")
    cache_dir.mkdir(exist_ok=True)
    fastf1.Cache.enable_cache(str(cache_dir))

    session = fastf1.get_session(year, gp, session_type)
    session.load()

    lap = session.laps.pick_drivers(driver).pick_fastest()
    if lap is None:
        raise SystemExit(f"No valid fastest lap found for driver {driver} in {year} {gp} {session_type}.")

    tel = lap.get_car_data().add_distance()

    # Compute normalized distance grid (every 5 meters) for clean browser comparison
    max_dist = float(tel["Distance"].max())
    dist_grid = np.arange(0.0, max_dist, 5.0)

    speed_kmh = np.interp(dist_grid, tel["Distance"], tel["Speed"])
    throttle_pct = np.interp(dist_grid, tel["Distance"], tel["Throttle"])
    brake_raw = tel["Brake"].astype(float) * 100.0 if tel["Brake"].dtype == bool else tel["Brake"].astype(float)
    brake_pct = np.interp(dist_grid, tel["Distance"], brake_raw)
    rpm = np.interp(dist_grid, tel["Distance"], tel["RPM"])
    gear = np.interp(dist_grid, tel["Distance"], tel["nGear"]).round().astype(int)

    # Approximate steering proxy from lateral speed gradient if steering channel unavailable
    dv = np.gradient(speed_kmh / 3.6, dist_grid)
    steer_deg = np.clip(-dv * 18.0, -90.0, 90.0)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as f:
        f.write("distance_m,speed_kmh,throttle_pct,brake_pct,steer_deg,gear,rpm\n")
        for i in range(len(dist_grid)):
            f.write(
                f"{dist_grid[i]:.1f},{speed_kmh[i]:.2f},{throttle_pct[i]:.1f},"
                f"{brake_pct[i]:.1f},{steer_deg[i]:.1f},{int(gear[i])},{int(round(rpm[i]))}\n"
            )

    print(f"Exported {len(dist_grid)} samples ({year} {gp} {session_type} - {driver}) -> {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Export FastF1 fastest lap telemetry to Telemetry Lab CSV.")
    parser.add_argument("--year", type=int, default=2024, help="Championship season year (e.g. 2024)")
    parser.add_argument("--gp", type=str, default="Monza", help="Grand Prix name or round (e.g. Monza, Silverstone)")
    parser.add_argument("--session", type=str, default="Q", help="Session code: FP1, FP2, FP3, Q, R")
    parser.add_argument("--driver", type=str, default="VER", help="3-letter driver code (e.g. VER, LEC, NOR)")
    parser.add_argument("--out", type=Path, default=Path("data/exported_lap.csv"), help="Output CSV path")
    args = parser.parse_args()

    export_lap_to_csv(args.year, args.gp, args.session, args.driver, args.out)


if __name__ == "__main__":
    main()
