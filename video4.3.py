import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import pandas as pd

df = pd.read_csv("student.csv")
x= df["Hours"]
y= df["Scores"]


a,b,r,p,std_err =stats.linregress(x,y)

print("p:",p)

print("r:",r)

def myfunc (x):
    return a*x+b

my_model = list(map(myfunc,x))

plt.scatter(x,y)

plt.plot(x,my_model)

plt.show ()