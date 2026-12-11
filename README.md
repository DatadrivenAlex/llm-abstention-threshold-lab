# LLM Abstention Threshold Lab

Compare coverage and error rates when an LLM abstains below a confidence threshold.

Input: `samples` of `[confidence, correct]` and a list of `thresholds`, all scores in [0,1]. An answer is kept at or above the threshold. `answered_error_rate` is null when coverage is zero; a threshold with zero coverage is not a zero-error system. The example illustrates the trade-off rather than choosing a deployment threshold. Scores are supplied offline: this tool neither invokes a model nor calibrates its confidence.

## Run locally

Python 3.11+; no third-party dependencies.

```sh
python demo.py example.json
python -m unittest discover -v
```

`example.json` contains synthetic input for the demo.
