import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('sp.csv')
df=df.drop(columns=df.columns.difference(['gender','math score','reading score','writing score']))
df=df[df['math score']>70]
df.plot.bar(x='writing score',y='math score', rot=0)
plt.show()