# Predict yearly insurance charges with linear regression

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

df = pd.read_csv("insurance.csv")

# model needs numbers, so smoker yes/no becomes 1/0
df["smoker_yes"] = (df["smoker"] == "yes").astype(int)

# smoking might cost more at higher BMI, so test an interaction
df["smoker_bmi"] = df["smoker_yes"] * df["bmi"]

X = df[["age", "bmi", "children", "smoker_yes", "smoker_bmi"]]
y = df["charges"]

# hold out 20% for testing (random_state keeps the split the same each run)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("R squared:", round(r2_score(y_test, predictions), 3))
print("Average error: $", round(mean_absolute_error(y_test, predictions)))

print("\nWhat each input adds to predicted charges:")
for name, coef in zip(X.columns, model.coef_):
    print(" ", name, round(coef))

new_person = pd.DataFrame({"age": [45], "bmi": [31], "children": [2], "smoker_yes": [1], "smoker_bmi": [31]})
print("\nPredicted charges for a 45-year-old smoker: $", round(model.predict(new_person)[0]))
