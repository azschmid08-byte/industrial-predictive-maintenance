import pandas as pd
import sqlite3

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Load the equipment data from our SQL database
conn = sqlite3.connect("equipment.db")
df = pd.read_sql_query("SELECT * FROM equipment", conn)
conn.close()

# Select the features used to predict equipment failure
features = [
    "type",
    "air_temp_k",
    "process_temp_k",
    "rotational_speed_rpm",
    "torque_nm",
    "tool_wear_min"
]

X = df[features]
y = df["machine_failure"]

# Split the data into 80% training and 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Standardize numeric features and encode product categories
preprocessor = ColumnTransformer([
    ("numeric", StandardScaler(), features[1:]),
    ("categorical", OneHotEncoder(handle_unknown="ignore"), ["type"])
])

# Define the three models
models = {
    "Baseline": DummyClassifier(strategy="most_frequent"),

    "Logistic Regression": LogisticRegression(
        class_weight="balanced",
        max_iter=1000,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42
    )
}

# Train and evaluate each model
results = []

for name, model in models.items():

    pipeline = Pipeline([
        ("preprocessing", preprocessor),
        ("model", model)
    ])

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "Recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, predictions, zero_division=0
        )
    })

    print(name)
    print(confusion_matrix(y_test, predictions))
    print()

# Display the model comparison
results_df = pd.DataFrame(results)
print(results_df.round(4).to_string(index=False))

import matplotlib.pyplot as plt
from pathlib import Path

# Create a folder for the model results
Path("results").mkdir(exist_ok=True)

# Export the model performance metrics
results_df.to_csv("results/model_results.csv", index=False)

# Visualize model performance
results_df.set_index("Model")[
    ["Precision", "Recall", "F1 Score"]
].plot(
    kind="bar",
    figsize=(10, 6),
    color=["#17324D", "#3498DB", "#2ECC71"]
)

plt.title("Predictive Maintenance Model Comparison")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("results/model_comparison.png", dpi=300)
plt.show()