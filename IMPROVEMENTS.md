# GTA-2 Improvement: Interactive Benchmark Explorer Dashboard

## What was improved

**Category**: No usable demo / results explorer

## Problem

The GTA-2 benchmark repo provides results only as:
1. Static JPEG images of leaderboard tables (`figs/leaderboard_gta2.jpg`)
2. An outdated project page (`docs/index.html`) covering only the original GTA-1 benchmark
3. A single CSV file (`docs/static/csv/gta.csv`) with GTA-Atomic v1 data only

There is no interactive way to explore the new GTA-2 results, compare models across GTA-Atomic and GTA-Workflow, or visualize the dramatic "capability cliff" between atomic tool-use and end-to-end workflow completion.

Additionally, the installation requires CUDA/GPU hardware, multiple conda environments, and several API keys — making it inaccessible to most researchers who just want to understand the benchmark results.

## Solution

Built an **interactive GTA-2 Benchmark Explorer** dashboard using Flask + Plotly.js + Bootstrap 5 (dark theme, teal/coral palette).

### Features
- **Overview tab**: Key findings, benchmark comparison chart (Atomic vs Workflow), task category distribution, and a "capability cliff" visualization
- **GTA-Atomic tab**: Sortable leaderboard table, answer accuracy bar chart, and radar chart showing tool selection F1 across Perception/Operation/Logic/Creativity categories
- **GTA-Workflow tab**: Sortable leaderboard with all metrics (Tool SR, category-wise SR, Root Score, Leaf SR, Root SR), ranking chart, and category radar for top models
- **Agent Frameworks tab**: Comparison of execution harnesses (Lagent, OpenClaw, Manus, Kortix) with cost-effectiveness scatter plot and completion rate comparison

### Data
All benchmark data extracted from the paper (Tables V, VI, VII) and structured into Python data files for easy updates.

## Before / After

**Before**: GTA-2 results viewable only as a static JPEG image. No filtering, no sorting, no interactive comparison.

**After**: Fully interactive dashboard with:
- Sortable tables (click any column header)
- Interactive Plotly charts (hover for details, zoom, pan)
- Four organized tabs for different aspects of the benchmark
- Visual highlighting of best values
- Clear presentation of the "capability cliff" finding

## How to run

```bash
cd dashboard
pip install flask
python app.py
# Open http://127.0.0.1:5001
```

## Technical choices

- **Flask** (not Gradio/Streamlit): Lightweight, gives full control over the UI
- **Plotly.js via CDN**: Rich interactive charts without heavy Python dependencies
- **Bootstrap 5 dark theme**: Clean, modern look; teal/coral palette for visual distinction
- **Embedded data**: No database required; data in `dashboard/data.py` for easy updates
