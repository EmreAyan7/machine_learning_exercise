import numpy as np

notes = [10,20,30,40,50,60,70,80,90,100]

print (f"Ortalama:{np.mean(notes)}"),

print (f"25. yüzdelikte:{np.percentile(notes,25)}")
print (f"50. yüzdelikte:{np.percentile(notes,50)}")
print (f"90. yüzdelikte:{np.percentile(notes,90)}")