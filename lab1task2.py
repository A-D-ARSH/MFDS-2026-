import pandas as pd
df=pd.read_csv('mc.csv')
# df=df.drop(df.columns.difference(['Gender','Age','Annual Income (k$)','Spending Score (1-100)']), axis=1)
df=df.drop('CustomerID', axis=1)
df=df[df['Spending Score (1-100)']>50]
print(df.info())