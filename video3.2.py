import numpy as np
import matplotlib.pyplot as plt

result = np.random.uniform(0.0,5.0,1000)
#uniform oranların duzgun dagılmasını sağlar 1000 tane veri olusturrur 1 ve 5 arasında

plt.hist(result,5)

plt.show()