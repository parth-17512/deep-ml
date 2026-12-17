def wrongness(forecast, actual):
    return sum((f - a)**2 for f, a in zip(forecast, actual)) / len(actual)