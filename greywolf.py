print("Pavan G - 1BM24CS200")

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = load_iris()
X = data.data
y = data.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Parameters
wolves = 10
iterations = 20
features = X.shape[1]

# Initialize wolf population
population = np.random.randint(0, 2, (wolves, features))

# Ensure every wolf selects at least one feature
population[:, 0] = 1

def fitness(wolf):
    selected = np.where(wolf == 1)[0]

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train[:, selected], y_train)

    prediction = model.predict(X_test[:, selected])
    accuracy = accuracy_score(y_test, prediction)

    # Reward accuracy and fewer features
    score = accuracy - 0.01 * len(selected) / features

    return score

# Grey Wolf Optimization
for iteration in range(iterations):

    scores = np.array([fitness(w) for w in population])

    # Identify Alpha, Beta and Delta
    sorted_indices = np.argsort(scores)[::-1]

    alpha = population[sorted_indices[0]].copy()
    beta = population[sorted_indices[1]].copy()
    delta = population[sorted_indices[2]].copy()

    a = 2 - 2 * iteration / iterations

    new_population = population.copy()

    for i in range(wolves):

        r1, r2 = np.random.rand(features), np.random.rand(features)
        A1 = 2 * a * r1 - a
        C1 = 2 * r2
        D1 = abs(C1 * alpha - population[i])
        X1 = alpha - A1 * D1

        r1, r2 = np.random.rand(features), np.random.rand(features)
        A2 = 2 * a * r1 - a
        C2 = 2 * r2
        D2 = abs(C2 * beta - population[i])
        X2 = beta - A2 * D2

        r1, r2 = np.random.rand(features), np.random.rand(features)
        A3 = 2 * a * r1 - a
        C3 = 2 * r2
        D3 = abs(C3 * delta - population[i])
        X3 = delta - A3 * D3

        # Average position
        position = (X1 + X2 + X3) / 3

        # Convert continuous values to binary
        probability = 1 / (1 + np.exp(-position))
        new_population[i] = (
            np.random.rand(features) < probability
        ).astype(int)

        # Select at least one feature
        if np.sum(new_population[i]) == 0:
            new_population[i, np.random.randint(features)] = 1

    population = new_population

# Find best solution
scores = np.array([fitness(w) for w in population])
best_wolf = population[np.argmax(scores)]

selected_features = np.where(best_wolf == 1)[0]

print("Selected Features:", selected_features)
print("Feature Names:", [data.feature_names[i] for i in selected_features])
# Final classification
model = RandomForestClassifier(random_state=42)
model.fit(X_train[:, selected_features], y_train)

predictions = model.predict(X_test[:, selected_features])

print("Final Accuracy:",
      accuracy_score(y_test, predictions) * 100, "%")
