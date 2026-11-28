# Insurance cost model: predict yearly medical charges from personal traits

import pandas as pd                                              # tables
from sklearn.model_selection import train_test_split             # splits data into train/test
from sklearn.linear_model import LinearRegression                # the model (same idea as HW4)
from sklearn.metrics import r2_score, mean_absolute_error        # ways to score accuracy

df = pd.read_csv("insurance.csv")                                # load the data

df["smoker_yes"] = (df["smoker"] == "yes").astype(int)           # smoker -> 1, non-smoker -> 0 (models need numbers)
df["smoker_bmi"] = df["smoker_yes"] * df["bmi"]   # BMI for smokers, 0 for non-smokers
X = df[["age", "bmi", "children", "smoker_yes", "smoker_bmi"]]   # add the new column to the inputs

y = df["charges"]                                                # target: what we predict

X_train, X_test, y_train, y_test = train_test_split(             # hold out 20% as unseen test data
    X, y, test_size=0.2, random_state=42                         # random_state = same split every run
)

model = LinearRegression()                                       # create an empty model
model.fit(X_train, y_train)                                      # train it on the 80%

predictions = model.predict(X_test)                              # predict charges for the unseen 20%

print("R squared:", round(r2_score(y_test, predictions), 3))                      # share of variation explained (0-1)
print("Average error: $", round(mean_absolute_error(y_test, predictions)))        # avg dollars off per prediction

print("\nWhat each input adds to predicted charges:")            # \n = blank line first
for name, coef in zip(X.columns, model.coef_):                   # pair each input with its coefficient
    print(" ", name, round(coef))                                # effect of +1 unit, holding others constant

new_person = pd.DataFrame({"age": [45], "bmi": [31], "children": [2], "smoker_yes": [1], "smoker_bmi": [31]})   # smoker_bmi = 1 × 31
print("\nPredicted charges for a 45-year-old smoker: $", round(model.predict(new_person)[0]))
