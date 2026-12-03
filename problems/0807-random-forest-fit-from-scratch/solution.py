
import numpy as np


def random_forest_fit_predict(
    X_train, y_train, X_test,
    n_trees=5, max_depth=3, max_features=2, seed=0
):
    X_train = np.asarray(X_train)
    y_train = np.asarray(y_train)
    X_test = np.asarray(X_test)

    rng = np.random.RandomState(seed)

    N, D = X_train.shape

    def majority_class(y):
        classes, counts = np.unique(y, return_counts=True)
        return classes[np.argmax(counts)]

    def gini(y):
        if len(y) == 0:
            return 0

        _, counts = np.unique(y, return_counts=True)
        probabilities = counts / len(y)

        return 1 - np.sum(probabilities ** 2)

    def build_tree(X, y, depth):
        # Leaf node conditions
        if (
            len(np.unique(y)) == 1
            or len(y) < 2
            or depth >= max_depth
        ):
            return majority_class(y)

        # Random feature selection
        features = rng.choice(
            D,
            size=min(max_features, D),
            replace=False
        )

        best_gini = float("inf")
        best_split = None

        # Find the best split
        for feature in features:
            values = np.unique(X[:, feature])

            thresholds = (
                values[:-1] + values[1:]
            ) / 2

            for threshold in thresholds:
                left_mask = X[:, feature] <= threshold
                right_mask = ~left_mask

                y_left = y[left_mask]
                y_right = y[right_mask]

                if len(y_left) == 0 or len(y_right) == 0:
                    continue

                weighted_gini = (
                    len(y_left) * gini(y_left)
                    + len(y_right) * gini(y_right)
                ) / len(y)

                if weighted_gini < best_gini:
                    best_gini = weighted_gini

                    best_split = (
                        feature,
                        threshold,
                        left_mask,
                        right_mask
                    )

        # No valid split
        if best_split is None:
            return majority_class(y)

        feature, threshold, left_mask, right_mask = best_split

        # Build subtrees in pre-order
        left_tree = build_tree(
            X[left_mask], y[left_mask], depth + 1
        )

        right_tree = build_tree(
            X[right_mask], y[right_mask], depth + 1
        )

        return (feature, threshold, left_tree, right_tree)

    def predict_tree(tree, sample):
        # Leaf prediction
        if not isinstance(tree, tuple):
            return tree

        feature, threshold, left_tree, right_tree = tree

        if sample[feature] <= threshold:
            return predict_tree(left_tree, sample)

        return predict_tree(right_tree, sample)

    # Train random forest
    forest = []

    for _ in range(n_trees):
        indices = rng.choice(N, size=N, replace=True)

        X_bootstrap = X_train[indices]
        y_bootstrap = y_train[indices]

        tree = build_tree(X_bootstrap, y_bootstrap, 0)

        forest.append(tree)

    # Predict using majority voting
    predictions = []

    for sample in X_test:
        votes = [
            predict_tree(tree, sample)
            for tree in forest
        ]

        predictions.append(int(majority_class(votes)))

    return predictions
