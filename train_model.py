import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

data = {
    "Glucose": [90,140,100,180,120,200,95,92],
    "Diabetes": [0,1,0,1,0,1,0,0]
}

df = pd.DataFrame(data)

x = df[["Glucose"]]
y = df["Diabetes"]

model = LogisticRegression()
model.fit(x, y)

pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved successfully")