"""Summarize measurements and review scores from the recorded FinanceBench run."""

from decimal import Decimal
import json
from pathlib import Path
from statistics import mean


def main():
    source = Path(__file__).with_name("recorded_metrics.json")
    run = json.loads(source.read_text(encoding="utf-8"))
    cases = run["cases"]
    print(f"Offline summary of recorded run {run['run_id']}")
    print(f"{'Question':22} {'Baseline':11} {'Verified':11} Verifier result")
    for case in cases:
        result = case["verifier_decision"]
        if case["verifier_error"]:
            result = f"{case['verifier_error']} (HTTP {case['verifier_http_status']})"
        baseline = case["baseline_score"]["outcome"]
        verified = case["verified_score"]["outcome"]
        print(f"{case['question_id']:22} {baseline:11} {verified:11} {result}")

    for label, score_key in (("Baseline", "baseline_score"), ("Verified", "verified_score")):
        scores = [case[score_key] for case in cases]
        correct = sum(score["correctness"] == 1 for score in scores)
        answers = [score for score in scores if score["outcome"] == "answer"]
        supported = sum(score["evidence_support"] == 2 for score in answers)
        print(f"{label:8}  {correct}/{len(cases)} correct, "
              f"{supported}/{len(answers)} substantive answers fully supported")

    baseline_api = mean(case["baseline"]["api_latency_seconds"] for case in cases)
    verifier_api = mean(case["verification"]["api_latency_seconds"] for case in cases)
    baseline_workflow = mean(case["retrieval_seconds"] + case["baseline"]["latency_seconds"]
                             for case in cases)
    verified_workflow = mean(case["retrieval_seconds"] + case["baseline"]["latency_seconds"]
                             + case["verification"]["latency_seconds"] for case in cases)
    print(f"Mean API latency       {baseline_api:.2f} s baseline, {verifier_api:.2f} s additional verifier")
    print(f"Mean workflow time     {baseline_workflow:.2f} s baseline, {verified_workflow:.2f} s verified")

    input_total = output_total = 0
    for label, key in (("Baseline", "baseline"), ("Additional verifier", "verification")):
        input_tokens = sum(case[key]["input_tokens"] for case in cases)
        output_tokens = sum(case[key]["output_tokens"] for case in cases)
        input_total += input_tokens
        output_total += output_tokens
        print(f"{label + ' tokens':27} {input_tokens + output_tokens:,}")
    pricing = run["pricing_usd_per_million"]
    cost = (input_total * Decimal(pricing["input"])
            + output_total * Decimal(pricing["output"])) / 1_000_000
    print(f"Combined tokens             {input_total + output_total:,}")
    print(f"Estimated six-request cost  ${cost:.7f}")


if __name__ == "__main__":
    main()
