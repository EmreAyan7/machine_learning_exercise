import numpy as np

speed1 = [48,49,50,51,52]
speed2 = [30,40,50,60,70]

print (f"Orrtalama hız{np.mean(speed1)}")
print (f"Orrtalama hız:{np.mean(speed2)}")

print (f"Popülasyon standart sapma{np.std(speed1,ddof=0)}")
print (f"Örrneklem standart sapma{np.std(speed1,ddof=1)}")


print (f"Popülasyon standart sapma{np.std(speed2,ddof=0)}")
print (f"Örrneklem standart sapma{np.std(speed2,ddof=1)}") #populasyon butun veriler yoksa kullanılır

#populasyon butun veriler varsa kullanılır
#örneklem ise mesela 100 tane ogrencı var bizde sadece 30unun versı var o zman orneklem standat sapma kullanılır.
#orneklemde hata oranı bıraz daha artar cunku bızde butun verıler yok
