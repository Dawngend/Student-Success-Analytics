import pytest

from src.evaluation import evaluation_report


def test_mixed_predictions():
    report = evaluation_report([1, 1, 1, 0], [1, 1, 1, 0, 0], [1, 1, 1, 1, 0])
    assert report["accuracy"] == pytest.approx(0.8)
    assert report["baseline_accuracy"] == pytest.approx(0.6)
    assert report["at_risk_recall"] == pytest.approx(0.5)


def test_majority_at_risk_in_train():
    report = evaluation_report([0, 0, 1], [1, 1, 0, 0], [1, 1, 0, 0])
    assert report["accuracy"] == pytest.approx(1.0)
    assert report["baseline_accuracy"] == pytest.approx(0.5)
    assert report["at_risk_recall"] == pytest.approx(1.0)


def test_no_at_risk_rows_in_test():
    report = evaluation_report([1], [1, 1], [1, 1])
    assert report["accuracy"] == pytest.approx(1.0)
    assert report["baseline_accuracy"] == pytest.approx(1.0)
    assert report["at_risk_recall"] is None
