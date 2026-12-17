# Amr Yasser — Automotive Mechatronics Portfolio & Motorsport Telemetry Lab

An interactive, self-contained engineering portfolio and **Motorsport Telemetry Lap Comparator** built to showcase powertrain/vehicle dynamics, embedded controls, CAD/FEA, and telemetry analysis software.

- **Portfolio Home:** `index.html`
- **Interactive Telemetry Lab:** `telemetry-lab.html`
- **CV PDF:** `Amr_Yasser_CV_2026.pdf`
- **Real F1 Data Exporter:** `scripts/export_fastf1_csv.py`
- **Sample Lap CSVs:** `data/monza_sample_lap_a.csv` & `data/monza_sample_lap_b.csv`

---

## Live Telemetry Lab Features (`telemetry-lab.html`)

Built with zero external dependencies (HTML5 Canvas + Vanilla JS) so it loads instantaneously offline or on GitHub Pages:

1. **Synchronized Multi-Channel Pitwall Plots:**
   - Speed trace (`km/h`) comparing Reference Lap A vs. Driver Lap B
   - Cumulative Time Delta ($\Delta t$, seconds) via trapezoidal integration of $\int (1/v_B - 1/v_A)\,ds$
   - Throttle (`%`) and Brake (`%`) traces with highlighted braking zones
   - Steering Angle (`deg`) and Gear selection trace
2. **Interactive 2D Track Map:** Colored by sector gain/loss with live synchronized car position indicator.
3. **Automated Corner Coaching Table:** Computes per-corner **Braking Point $\Delta$ (m)**, **Apex Speed $\Delta$ (km/h)**, **Throttle-On $\Delta$ (m)**, **Sector Time $\Delta$ (s)**, and concrete engineering/driver coaching recommendations.
4. **Custom CSV Upload & FastF1 Export:** Drop in any two CSV files matching `distance_m,speed_kmh,throttle_pct,brake_pct,steer_deg,gear,rpm`—either the included Monza samples or real F1 laps exported with `scripts/export_fastf1_csv.py`.

### Exporting Real Formula 1 Laps with FastF1

```bash
pip install fastf1 pandas numpy
python scripts/export_fastf1_csv.py --year 2024 --gp Monza --session Q --driver VER --out data/ver_2024_monza.csv
python scripts/export_fastf1_csv.py --year 2024 --gp Monza --session Q --driver LEC --out data/lec_2024_monza.csv
```

---

## Publish Live on GitHub Pages (3 Steps)

1. Create a new public GitHub repository (e.g., `amr-yasser-portfolio` or `<your-username>.github.io`).
2. Push this entire folder (`index.html`, `telemetry-lab.html`, `Amr_Yasser_CV_2026.pdf`, `data/`, `scripts/`, `README.md`) to the `main` branch.
3. In GitHub **Settings -> Pages**, set **Deploy from a branch** -> `main` -> `/ (root)` and save. Your live portfolio URL (`https://<your-username>.github.io/amr-yasser-portfolio/`) will be active within ~60 seconds.
