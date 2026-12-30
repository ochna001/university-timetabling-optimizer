# University Timetabling Optimizer

A Python classroom scheduling optimizer comparing **OR-Tools CP-SAT**, **HiGHS**, and **PuLP CBC** across a real university IT/IS dataset (18 blocks, 50 courses), complete with a Tkinter GUI (`scheduler_gui_v3.py`), CSV/Excel schedule exports, and a conflict-verification script.

[Read the paper (PDF)](paper/optimizing-classroom-space-allocation-mazo-quierra.pdf) by Kenji U. Mazo and Janero Marco M. Quierra.

---

## Solver Benchmarks

![Solve Time Comparison across sequential and global solver configurations](docs/figures/fig_solver_time.png)

![Room Utilization Comparison vs Benchmarks](docs/figures/fig_utilization.png)

### Committed 1st-Semester Output Verification

| Solver Run (`results/`) | Scheduled Rows | Room Overlaps | Block Overlaps |
|---|---:|---:|---:|
| `Output_Sem1_full_OR_TOOLS_CP_SAT_CPSAT_600s_5pct_20251205_064954` | 239 | 0 | 0 |
| `Output_Sem1_full_HiGHS_CMD_SeqProg_600s_5pct_20251205_064639` | 329 | 0 | 0 |
| `Output_Sem1_full_PULP_CBC_CMD_SeqProg_600s_5pct_20251205_061400` | 329 | 0 | 0 |

*(Note: HiGHS/CBC sequential runs expand component sessions into per-day rows; CP-SAT merges day strings such as `MW`/`TTh` where applicable. All three pass zero overlap checks via `python verify_schedule.py`.)*

---

## Quick Start

Requires **Python 3.10+**.

```bash
pip install -r requirements.txt
```

### Launch the GUI
```bash
python scheduler_gui_v3.py
```

### Verify Generated Schedules (Zero Overlaps)
```bash
python verify_schedule.py
```

### Check Available Solvers
```bash
python check_solvers.py
```

---

## Project Structure

| Path | Description |
|---|---|
| `scheduler_gui_v3.py` | Main desktop GUI (data loading, solver selection, progress, export) |
| `scheduler.py` | Core MILP/scheduling formulation (PuLP CBC / HiGHS) |
| `scheduler_ortools.py` | Google OR-Tools CP-SAT implementation |
| `scheduler_pbp.py` | Program-based / phased scheduling variant |
| `scheduler_program_sequential.py` | Sequential program-by-program solver strategy |
| `scheduler_large_dataset.py` | Large-dataset runner helpers |
| `verify_schedule.py` | Standard-library checker for room & block-section time overlaps |
| `check_feasibility.py` / `check_solvers.py` | Dataset feasibility and solver availability checks |
| `generate_paper_figures.py` | Reproduces the benchmark charts |
| `results/` | Committed 1st-semester solver outputs (`_schedule_ALL.csv` + per-block CSVs) |
| `docs/` | Guides (`QUICKSTART.md`, `GUI_GUIDE.md`, `JSON_SUPPORT.md`, `ELECTIVES_GUIDE.md`) and benchmark figures |
| `paper/` | Project PDF and LaTeX draft sources |
| `debug tools/` | Helper diagnostics and dataset prep scripts |
| `inputsample/` | Sample CSV inputs |
| `legacy/` | Superseded GUI versions (`v1`, `v2`) kept for reference |
