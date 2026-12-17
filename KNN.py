import pandas as pd
import numpy as np
from collections import Counter

df = pd.read_csv("peng.csv")  # species,island,bill_l,bill_d,flipper,weight_g,sex,year
# print(df.head())
df = df.fillna(df.mean(numeric_only=True))
a = df["bill_l"].mean()
b = df["bill_l"].std()
df["bill_l"] = (df["bill_l"] - a) / b
c = df["bill_d"].mean()
d = df["bill_d"].std()
df["bill_d"] = (df["bill_d"] - c) / d
e = df["flipper"].mean()
f = df["flipper"].std()
df["flipper"] = (df["flipper"] - e) / f
g = df["weight_g"].mean()
h = df["weight_g"].std()
df["weight_g"] = (df["weight_g"] - g) / h

x = df[["bill_l", "bill_d", "flipper", "weight_g"]].values
y = df["species"].values

z = [42, 20.2, 190, 4250]
z[0] = (z[0] - a) / b
z[1] = (z[1] - c) / d
z[2] = (z[2] - e) / f
z[3] = (z[3] - g) / h
z = np.array(z)

def knn(x, y, z, k=5):
    distances = np.sqrt(((x - z) ** 2).sum(axis=1))
    nearest = np.argsort(distances)[:k]
    # majority vote
    votes = Counter(y[nearest])
    prediction = votes.most_common(1)[0][0]
    return prediction

print("Predicted species:", knn(x, y, z, k=5))

# to run:   python3 KNN.py