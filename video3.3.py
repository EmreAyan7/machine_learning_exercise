import numpy as np
import matplotlib.pyplot as plt

result = np.random.normal(7.0,1.0,100000)
#birinci veri (7) ortalama değeri belirtir onun etrafında yoğunlasır grafık
#ikinci veri (1) standart sapmayı belirtir
#3. ise ne kadar veri üretileceği için

plt.hist(result,100)

plt.show ()