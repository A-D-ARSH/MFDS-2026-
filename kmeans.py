import pandas as pd
import random

df = pd.read_csv("peng.csv")
df = df.dropna(subset=["bill_l", "bill_d", "flipper", "weight_g"])

for col in ["bill_l", "bill_d", "flipper", "weight_g"]:
    df[col] = (df[col] - df[col].mean()) / df[col].std()

x = df[["bill_l", "bill_d", "flipper", "weight_g"]].values.tolist()

k = 3
epochs = 100

#pick k random points as the starting centroids
centroids = []
for point in random.sample(x, k):
    centroids.append(list(point))

# one cluster class for every point
cluster = [0] * len(x)

for epoch in range(epochs):

    # give each point the class of its nearest centroid
    for i in range(len(x)):
        smallest = None
        for j in range(k):
            total = 0
            for f in range(4):
                total = total + (x[i][f] - centroids[j][f]) ** 2
            distance = total ** 0.5

            if smallest is None or distance < smallest:
                smallest = distance
                cluster[i] = j

    #  update each centroid to the average of its points
    for j in range(k):
        sums = [0, 0, 0, 0]
        count = 0
        for i in range(len(x)):
            if cluster[i] == j:
                count = count + 1
                for f in range(4):
                    sums[f] = sums[f] + x[i][f]

        if count > 0:
            for f in range(4):
                centroids[j][f] = sums[f] / count

print(cluster)

# to run:   python3 KMeans.py