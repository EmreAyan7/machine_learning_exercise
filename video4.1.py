import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

x = np.random.normal(7.0,1.0,1000) #ort 7 olacak standat sapma 1 100 veri random
y= np.random.normal(19.0,2.0,1000)

plt.scatter(x,y)
plt.show()