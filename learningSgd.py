import pandas as pd
import numpy as np
import matplotlib.pyplot as mt
file=pd.read_csv("Advertising.csv")

x=file["TV"].values
# y=file["radio"]
# z=file["newspaper"]
o=file["sales"].values
a=(np.corrcoef(x,o))[0][1]
# b=(np.corrcoef(y,o))[0][1]
# c=(np.corrcoef(z,o))[0][1]
# print(a,b,c), #we saw that x = TV has highest correlation with output sales.
#now we model a linear model using a function which will return bias and weight
def model(w=0,b=0,epoch=10000,n=0.00001):
    #linear function-> f(x)=wx+b. loss function-> g(x)=(o(x)-f(x))^2
    #derivative(w) = 2(o(x)-wx-b)(-x)
    #derivative(b)=2(o(x)-wx-b)(-1)
    for j in range(epoch):
            for i in range(200):    
                w=w-n*2*(w*x[i]+b-o[i])*x[i]
                b=b-n*2*(w*x[i]+b-o[i])
    return w,b
a,b=model()
print("final model",a,"x +",b)
#.  run-  python3 learningSgd.py
def loss(w, b):
    predictions = w*x + b
    return np.mean((o-predictions)**2)
print("Your model:", loss(a, b))