"""Render paper figures for FinanceBench run 20261129T234510795704Z.

Latency uses the saved api_latency_seconds for each request. Tokens are the
provider-reported input and output tokens for that request. The Q3 verifier
returned HTTP 200, then its Markdown-fenced JSON failed application parsing.
The figures include the time and tokens consumed by that request.

Install the optional dependency with
    python -m pip install -r course_project/scripts/requirements-figures.txt
Run from the repository root with
    python -B course_project/scripts/generate_graphs.py

If the private JSONL is absent, the public results table supplies the same
measurements with API times published to three decimal places.
"""

import argparse
from dataclasses import dataclass
import json
from math import isfinite
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator


RUN_ID = "20261129T234510795704Z"
COURSE_DIR = Path(__file__).resolve().parents[1]
RUN_FILE = COURSE_DIR / "results" / f"experiment-{RUN_ID}.jsonl"
QUESTION_TOPICS = {
    "financebench_id_00222": "Quick ratio",
    "financebench_id_00563": "Segment growth",
    "financebench_id_00757": "Customer concentration",
}
EXPECTED_TOKEN_TOTALS = (5_496, 6_429, 11_925)
BASELINE_COLOR = "#245479"
VERIFICATION_COLOR = "#E9B35F"
INK = "#192B3A"


@dataclass(frozen=True)
class Measurement:
    question_id: str
    baseline_api: float
    verifier_api: float
    baseline_usage: tuple[int, int]
    verifier_usage: tuple[int, int]
    verifier_parse_failed: bool


def read_summary(path):
    """Read the paired-outcomes table, leaving the workflow column unused."""
    measurements = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| `financebench_id_"):
            continue
        question, _, outcome, baseline, verification, _, a_usage, b_usage = (
            cell.strip() for cell in line.strip("|").split("|")
        )
        a_input, a_output = (int(count.replace(",", "")) for count in a_usage.split("/"))
        b_input, b_output = (int(count.replace(",", "")) for count in b_usage.split("/"))
        measurements.append(
            Measurement(
                question.strip("`"), float(baseline), float(verification),
                (a_input, a_output), (b_input, b_output), outcome == "JSON-format failure",
            )
        )
    return measurements


def request_measurement(stage):
    """Read API-only latency and check usage and transport metadata."""
    latency = stage["api_latency_seconds"]
    usage = (stage["input_tokens"], stage["output_tokens"])
    if (
        stage["attempted"] is not True
        or stage["http_status"] != 200
        or stage["finish_reason"] != "stop"
        or not isfinite(latency)
        or latency <= 0
        or any(type(count) is not int or count < 0 for count in usage)
        or sum(usage) != stage["provider_total_tokens"]
    ):
        raise ValueError("Unexpected transport status, API latency, or token usage in the saved run")
    return latency, usage


def read_run(path):
    """Read the three final pair records and retain API latency at full precision."""
    with path.open(encoding="utf-8") as stream:
        rows = [json.loads(line) for line in stream if line.strip()]
    if not rows or rows[0].get("run_id") != RUN_ID:
        raise ValueError(f"Expected run {RUN_ID}")

    pairs = []
    for row in rows:
        if "baseline" not in row or "verification" not in row:
            continue
        baseline, verifier = row["baseline"], row["verification"]
        a_latency, a_usage = request_measurement(baseline)
        b_latency, b_usage = request_measurement(verifier)
        parse_failed = (
            verifier.get("error") == "JSONDecodeError"
            and verifier.get("error_phase") == "verification_output"
            and verifier["text"].lstrip().startswith("```json")
            and "decision" not in row
            and "final_answer" not in row
        )
        accepted = (
            not verifier.get("error")
            and row.get("decision") == "ACCEPT"
            and row.get("final_answer") == baseline["text"]
        )
        if baseline.get("error") or not (accepted or parse_failed):
            raise ValueError(f"Unexpected recorded outcome for {row['question']['question_id']}")
        pairs.append(Measurement(
            row["question"]["question_id"], a_latency, b_latency, a_usage, b_usage, parse_failed,
        ))
    return pairs


def verify_measurements(measurements, published):
    if tuple(row.question_id for row in measurements) != tuple(QUESTION_TOPICS):
        raise ValueError("Measurements do not match the frozen question IDs and order")
    for measured, listed in zip(measurements, published, strict=True):
        if (
            measured.question_id != listed.question_id
            or f"{measured.baseline_api:.3f}" != f"{listed.baseline_api:.3f}"
            or f"{measured.verifier_api:.3f}" != f"{listed.verifier_api:.3f}"
            or measured.baseline_usage != listed.baseline_usage
            or measured.verifier_usage != listed.verifier_usage
            or measured.verifier_parse_failed != listed.verifier_parse_failed
        ):
            raise ValueError(f"Results summary differs from saved measurements for {measured.question_id}")

    failure_ids = [row.question_id for row in measurements if row.verifier_parse_failed]
    if failure_ids != ["financebench_id_00757"]:
        raise ValueError("Expected the verifier parsing failure on Question 3")
    baseline = sum(sum(row.baseline_usage) for row in measurements)
    verifier = sum(sum(row.verifier_usage) for row in measurements)
    totals = (baseline, verifier, baseline + verifier)
    if totals != EXPECTED_TOKEN_TOTALS:
        raise ValueError(f"Unexpected token totals: {totals}")


def render_chart(measurements, output_dir, *, output_name, title, unit,
                 baseline, verification, tick_interval, label_format):
    fig, ax = plt.subplots(figsize=(7.4, 4.05))
    fig.subplots_adjust(left=0.125, right=0.965, bottom=0.285, top=0.778)
    fig.text(0.125, 0.935, title, fontsize=15, weight="bold", color=INK, va="top")

    x = range(len(measurements))
    a_bars = ax.bar(x, baseline, width=0.53, color=BASELINE_COLOR, label="Baseline")
    b_bars = ax.bar(x, verification, width=0.53, bottom=baseline, color=VERIFICATION_COLOR,
                    label="Additional verification")
    for bar, row in zip(b_bars, measurements, strict=True):
        if row.verifier_parse_failed:
            bar.set_hatch("////")
            bar.set_edgecolor(INK)
            bar.set_linewidth(0.65)

    fig.legend(loc="upper left", bbox_to_anchor=(0.125, 0.855), borderaxespad=0, ncols=2,
               frameon=False, fontsize=10, columnspacing=1.6)
    ax.bar_label(a_bars, labels=[format(v, label_format) for v in baseline],
                 label_type="center", color="white", fontsize=10, fontweight="bold")
    ax.bar_label(b_bars, labels=[format(v, label_format) for v in verification],
                 label_type="center", color=INK, fontsize=10, fontweight="bold",
                 bbox={"facecolor": VERIFICATION_COLOR, "edgecolor": "none", "pad": 2})

    labels = [
        f"Q{index}{'†' if row.verifier_parse_failed else ''} · {row.question_id[-5:]}\n"
        f"{QUESTION_TOPICS[row.question_id]}"
        for index, row in enumerate(measurements, start=1)
    ]
    ax.set_xticks(x, labels)
    ax.set_xlabel("FinanceBench question and ID suffix", labelpad=7)
    ax.set_ylabel(unit, labelpad=9)
    ax.set_xlim(-0.55, len(measurements) - 0.45)
    ax.set_ylim(0, max(a + b for a, b in zip(baseline, verification, strict=True)) * 1.14)
    ax.yaxis.set_major_locator(MultipleLocator(tick_interval))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}"))
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#D7DFE5", linewidth=0.7)
    ax.tick_params(axis="both", length=0, pad=7, labelsize=10, colors=INK)
    for side in ("left", "right", "top"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#728391")
    ax.spines["bottom"].set_linewidth(0.7)

    note = "† Q3 verifier returned HTTP 200. Its Markdown-fenced JSON failed to parse."
    fig.text(0.125, 0.047, note, fontsize=9, color=INK)
    description = f"{title} for FinanceBench run {RUN_ID}. {note}"
    fig.savefig(output_dir / f"{output_name}.png", dpi=450, metadata={"Description": description})
    fig.savefig(output_dir / f"{output_name}.svg", metadata={"Description": description, "Date": None})
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--run-file", type=Path, help="Path to the private JSONL for this exact run")
    parser.add_argument("--output-dir", type=Path, default=COURSE_DIR / "figures")
    args = parser.parse_args()

    published = read_summary(COURSE_DIR / "results_summary.md")
    if args.run_file is not None or RUN_FILE.is_file():
        measurements = read_run(args.run_file if args.run_file is not None else RUN_FILE)
        source = "saved run JSONL, cross-checked against results_summary.md"
    else:
        measurements = published
        source = "results_summary.md (private JSONL absent, API times published to 3 decimals)"
    verify_measurements(measurements, published)
    args.output_dir.mkdir(parents=True, exist_ok=True)

    with plt.rc_context({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelcolor": INK,
        "text.color": INK,
        "svg.fonttype": "none",
        "svg.hashsalt": RUN_ID,
    }):
        render_chart(
            measurements, args.output_dir, output_name="api_latency", title="API latency by question",
            unit="API latency (seconds)", baseline=[row.baseline_api for row in measurements],
            verification=[row.verifier_api for row in measurements],
            tick_interval=2, label_format=".3f",
        )
        render_chart(
            measurements, args.output_dir, output_name="token_usage", title="Token usage by question",
            unit="Tokens (input + output)", baseline=[sum(row.baseline_usage) for row in measurements],
            verification=[sum(row.verifier_usage) for row in measurements],
            tick_interval=1000, label_format=",d",
        )
    print(f"Run {RUN_ID}: {source}")
    print("Verified tokens: 5,496 baseline + 6,429 verification = 11,925 combined")
    print(f"Saved PNG and SVG figures to {args.output_dir}")


if __name__ == "__main__":
    main()
