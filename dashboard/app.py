"""GTA-2 Interactive Benchmark Explorer.

A Flask-based dashboard for exploring GTA-2 benchmark results,
covering both GTA-Atomic and GTA-Workflow evaluations.
"""

import json
from flask import Flask, render_template
from data import (
    GTA_ATOMIC,
    GTA_WORKFLOW,
    AGENT_FRAMEWORKS,
    BENCHMARK_STATS,
    WORKFLOW_CATEGORIES,
)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template(
        "index.html",
        atomic=json.dumps(GTA_ATOMIC),
        workflow=json.dumps(GTA_WORKFLOW),
        frameworks=json.dumps(AGENT_FRAMEWORKS),
        stats=json.dumps(BENCHMARK_STATS),
        categories=json.dumps(WORKFLOW_CATEGORIES),
    )


if __name__ == "__main__":
    app.run(debug=False, port=5001, host="127.0.0.1")
