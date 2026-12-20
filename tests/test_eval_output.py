"""Tests for the evaluation CLI output formats."""

from eval.run_eval import format_markdown


def test_format_markdown_renders_metrics_table() -> None:
    metrics = {
        "total_cases": 12.0,
        "retrieval_hit_rate": 0.8333,
        "answer_faithfulness": 0.75,
        "refusal_accuracy": 1.0,
    }
    table = format_markdown(metrics)
    assert table.splitlines() == [
        "| Metric | Value |",
        "| --- | --- |",
        "| Retrieval Hit Rate | 83.33% |",
        "| Answer Faithfulness | 75.00% |",
        "| Refusal Accuracy | 100.00% |",
        "| Total Cases | 12 |",
    ]
