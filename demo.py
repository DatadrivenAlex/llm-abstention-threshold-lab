'Compare coverage and error rates when an LLM abstains below a confidence threshold.'

import math


def probability(x):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or not 0 <= x <= 1:
        raise ValueError("expected a probability in [0,1]")
    return x


def analyze(data):
    samples = data["samples"]
    if not samples:
        raise ValueError("at least one sample is required")
    for score, correct in samples:
        probability(score)
        if type(correct) is not bool:
            raise ValueError("correct must be a boolean")
    result = []
    for threshold in sorted({probability(t) for t in data["thresholds"]}):
        accepted = [correct for score, correct in samples if score >= threshold]
        errors = sum(not x for x in accepted)
        result.append({"threshold": threshold, "answered": len(accepted), "errors": errors,
                       "coverage": len(accepted) / len(samples),
                       "answered_error_rate": errors / len(accepted) if accepted else None})
    return result


import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input file")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(analyze(payload), indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
