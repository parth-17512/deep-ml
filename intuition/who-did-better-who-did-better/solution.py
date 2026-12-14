def standout(score, class_scores):
    mean = sum(class_scores) / len(class_scores)

    variance = sum((x - mean)**2 for x in class_scores) / len(class_scores)

    std = variance**0.5

    return (score - mean) / std if std != 0 else 0