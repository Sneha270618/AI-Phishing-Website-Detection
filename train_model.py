import pandas as pd
import json
import math
import random

from feature_extraction import extract_features

# Load dataset
data = pd.read_csv("dataset/dataset.csv")

# Extract features and labels
X = data["url"].apply(extract_features).tolist()
y = data["verdict"].astype(int).tolist()

# Split dataset into training and testing data
random.seed(42)

train_indices = []
test_indices = []

for label in set(y):
    indices = [i for i in range(len(y)) if y[i] == label]
    random.shuffle(indices)

    split = int(len(indices) * 0.8)

    train_indices.extend(indices[:split])
    test_indices.extend(indices[split:])

# Prepare training data
X_train = [X[i] for i in train_indices]
y_train = [y[i] for i in train_indices]

X_test = [X[i] for i in test_indices]
y_test = [y[i] for i in test_indices]

# Train Gaussian Naive Bayes model
model = {}

for label in sorted(set(y_train)):
    rows = [X_train[i] for i in range(len(y_train))
            if y_train[i] == label]

    means = []
    variances = []

    for col in zip(*rows):
        mean = sum(col) / len(col)
        variance = sum((v - mean) ** 2 for v in col) / len(col)

        means.append(mean)
        variances.append(max(variance, 0.0001))

    model[str(label)] = {
        "mean": means,
        "variance": variances,
        "count": len(rows)
    }


# Prediction function
def predict(features):
    probabilities = {}
    total = sum(item["count"] for item in model.values())

    for label, details in model.items():

        probability = math.log(details["count"] / total)

        for i in range(len(features)):
            mean = details["mean"][i]
            variance = details["variance"][i]

            probability += (
                -0.5 * math.log(2 * math.pi * variance)
                - ((features[i] - mean) ** 2) / (2 * variance)
            )

        probabilities[label] = probability

    return int(max(probabilities, key=probabilities.get))


# Test model
predictions = [predict(features) for features in X_test]

# Calculate evaluation metrics
TP = sum(1 for a, b in zip(y_test, predictions) if a == 1 and b == 1)
TN = sum(1 for a, b in zip(y_test, predictions) if a == 0 and b == 0)
FP = sum(1 for a, b in zip(y_test, predictions) if a == 0 and b == 1)
FN = sum(1 for a, b in zip(y_test, predictions) if a == 1 and b == 0)

accuracy = (TP + TN) / len(y_test) * 100

precision = TP / (TP + FP) if TP + FP else 0
recall = TP / (TP + FN) if TP + FN else 0

f1 = (
    2 * precision * recall / (precision + recall)
    if precision + recall else 0
)

# Save trained model
with open("phishing_model.json", "w") as file:
    json.dump(model, file)

# Display results
print("\nMODEL TRAINING COMPLETED!")
print("Total URLs:", len(data))
print("Training URLs:", len(X_train))
print("Testing URLs:", len(X_test))

print("\nMODEL PERFORMANCE")
print("Accuracy:", round(accuracy, 2), "%")
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))

print("\nCONFUSION MATRIX")
print("True Positives:", TP)
print("True Negatives:", TN)
print("False Positives:", FP)
print("False Negatives:", FN)