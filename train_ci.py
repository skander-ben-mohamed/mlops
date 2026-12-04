# ===== 1. Import the libraries =====
import shutil
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier


# ===== 2. Read and prepare the data =====
df = pd.read_csv("churn_data.csv")

# Convert the abonnement column into numerical columns (0/1)
X = pd.get_dummies(
    df.drop(columns=["churn"]),
    columns=["abonnement"]
)

# Target variable
y = df["churn"]


# ===== 3. Train the model =====
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)


# ===== 4. Save the model =====
shutil.rmtree("model", ignore_errors=True)

mlflow.sklearn.save_model(
    model,
    "model",
    serialization_format="cloudpickle"
)

print("Model trained and written to the model/ folder")