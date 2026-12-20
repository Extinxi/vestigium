"""Evaluate versioned work using explicit gates and three independent reviews."""
import argparse
import json
import math
from pathlib import Path
from statistics import median


def evaluate(record):
    weights = record["criteria"]
    if not isinstance(weights, dict) or not weights:
        raise ValueError("Provide weighted criteria.")
    if any(isinstance(w, bool) or not isinstance(w, (int, float)) or
           not math.isfinite(w) or w <= 0 for w in weights.values()):
        raise ValueError("Criterion weights must be positive finite numbers.")
    gates = record["required_gates"]
    if not isinstance(gates, list) or len(set(gates)) != len(gates):
        raise ValueError("Required gates must be a list of unique names.")
    threshold = record.get("threshold", 8.5)
    if isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or not 0 <= threshold <= 10:
        raise ValueError("Threshold must be between zero and ten.")
    results, seen = [], set()
    for version in record["versions"]:
        name = version["id"]
        if not isinstance(name, str) or not name or name in seen:
            raise ValueError("Version IDs must be unique nonempty strings.")
        seen.add(name)
        checks = version.get("gates", {})
        if any(value not in ("pass", "fail", "not_run") for value in checks.values()):
            raise ValueError("Gate values must be pass, fail or not_run.")
        gate_evidence = version.get("gate_evidence", {})
        if any(not isinstance(gate_evidence.get(k), str) or not gate_evidence[k].strip()
               for k, value in checks.items() if value in ("pass", "fail")):
            raise ValueError("Executed gates need evidence statements.")
        reviews = version.get("reviews", [])
        if len(reviews) > 3:
            raise ValueError("A panel contains at most three reviews.")
        reviewers = set()
        for review in reviews:
            reviewer = review["reviewer"]
            if not isinstance(reviewer, str) or not reviewer or reviewer in reviewers:
                raise ValueError("Reviewer IDs must be unique.")
            reviewers.add(reviewer)
            grades, evidence = review["grades"], review["evidence"]
            if set(grades) != set(weights) or set(evidence) != set(weights):
                raise ValueError("Each review needs grades and evidence for every criterion.")
            if any(type(v) is not int or v not in (0, 1, 2) for v in grades.values()):
                raise ValueError("Grades must be 0, 1 or 2.")
            if any(not isinstance(v, str) or not v.strip() for v in evidence.values()):
                raise ValueError("Each criterion needs an evidence statement.")
        score = None
        medians = {}
        if len(reviews) == 3:
            medians = {key: median(r["grades"][key] for r in reviews) for key in weights}
            score = 10 * sum(weights[k] * medians[k] / 2 for k in weights) / sum(weights.values())
        if any(checks.get(g) == "fail" for g in gates):
            status = "blocked"
        elif any(checks.get(g) != "pass" for g in gates) or score is None:
            status = "pending"
        else:
            status = "pass" if score >= threshold else "revise"
        results.append({"id": name, "status": status, "score": score, "medians": medians})
    passed = [r for r in results if r["status"] == "pass"]
    best = max(passed, key=lambda r: r["score"])["id"] if passed else None
    return {"versions": results, "best_passing_version": best}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    print(json.dumps(evaluate(json.loads(args.record.read_text(encoding="utf-8-sig"))), indent=2))
