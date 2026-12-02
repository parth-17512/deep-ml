
import numpy as np

def calculate_auc(y_true, y_scores):
    y_true = np.array(y_true)
    y_scores = np.array(y_scores)

    positives = np.sum(y_true == 1)
    negatives = np.sum(y_true == 0)

    if positives == 0 or negatives == 0:
        return 0.0

    indices = np.argsort(-y_scores)
    y_true = y_true[indices]
    y_scores = y_scores[indices]

    tp = 0
    fp = 0

    tpr = [0.0]
    fpr = [0.0]

    i = 0
    n = len(y_scores)

    while i < n:
        score = y_scores[i]

        while i < n and y_scores[i] == score:
            if y_true[i] == 1:
                tp += 1
            else:
                fp += 1
            i += 1

        tpr.append(tp / positives)
        fpr.append(fp / negatives)

    auc = 0.0

    for i in range(len(fpr) - 1):
        auc += (
            (fpr[i + 1] - fpr[i]) *
            (tpr[i + 1] + tpr[i]) / 2
        )

    return float(auc)
