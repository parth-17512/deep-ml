import numpy as np

def gradient_boosting_step(X, y, current_predictions, learning_rate=0.1):

    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)
    current_predictions = np.array(current_predictions, dtype=float)

    # Step 1: Calculate residuals
    residuals = y - current_predictions

    # Step 2: Initialize default stump predictions
    best_predictions = np.full(len(y), np.mean(residuals))
    best_mse = float('inf')

    # Step 3: Iterate over every feature
    for feature in range(X.shape[1]):

        values = np.unique(X[:, feature])

        # Calculate possible thresholds
        thresholds = (values[:-1] + values[1:]) / 2

        for threshold in thresholds:

            left = X[:, feature] <= threshold
            right = X[:, feature] > threshold

            if not np.any(left) or not np.any(right):
                continue

            # Predict mean residual for each partition
            predictions = np.zeros(len(y))
            predictions[left] = np.mean(residuals[left])
            predictions[right] = np.mean(residuals[right])

            # Calculate MSE
            mse = np.mean((residuals - predictions) ** 2)

            # Store the best split
            if mse < best_mse:
                best_mse = mse
                best_predictions = predictions.copy()

    # Step 4: Update ensemble predictions
    updated_predictions = current_predictions + learning_rate * best_predictions

    return np.round(updated_predictions, 4).tolist()