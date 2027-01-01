from collections import Counter


def evaluation_report(y_train, y_test, predictions):
    train = list(y_train)
    test = list(y_test)
    preds = list(predictions)

    majority = Counter(train).most_common(1)[0][0]
    accuracy = sum(1 for a, p in zip(test, preds) if a == p) / len(test)
    baseline_accuracy = sum(1 for a in test if a == majority) / len(test)

    at_risk_total = sum(1 for a in test if a == 0)
    at_risk_caught = sum(1 for a, p in zip(test, preds) if a == 0 and p == 0)
    at_risk_recall = at_risk_caught / at_risk_total if at_risk_total else None

    return {
        "accuracy": accuracy,
        "baseline_accuracy": baseline_accuracy,
        "at_risk_recall": at_risk_recall,
    }
