import numpy as np
from scipy import stats # type: ignore

speed = [90,80,100,50,90,100]

result= np.mean(speed)
result2 = np.median(speed)
print(result)
print(result2)

result3 = stats.mode(speed)
print(result3)