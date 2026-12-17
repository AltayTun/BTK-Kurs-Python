import numpy as np
# 1- (10,15,30,45,60) değerlerine sahip numpy dizisi oluşturunuz.
list=np.array([10,15,30,45,60])
# 2- (5-15) arasındaki sayılarla numpy dizisi oluşturunuz.
list=np.arange(5,15)
# 3- (50-100) arasında 5'er 5'er artarak numpy dizisi oluşturunuz.
list=np.arange(50,100,5)
# 4- 10 elemanlı sıfırlardan oluşan bir dizi oluşturunuz.
list=np.zeros(10)
# 5-10 elemanlı birlerden oluşan bir dizi oluşturunuz.
list=np.ones(10)
# 6- (0-100) arasında eşit aralıklı 5 sayı üretin.
list=np.linspace(0,100,5)
#7 (10-30) arasında rastgele 5 tane tamsayı üretin.
list=np.random.randint(10,30,5)
# 8- [-1 ile 1] arasında 10 adet sayı üretin.
list=np.random.randint(-1,2,10)
# 9- (3x5) boyutlarında (10-50) arasında rastgele bir matris oluşturunuz.
list=np.random.default_rng(50)
list2=list.integers(10,50,(3,5))
# 10- Üretilen matrisin satır ve sütun sayıları toplamlarını hesaplayınız ?
satir=list2.sum(axis=1)
sutun=list2.sum(axis=0)
# 11- Üretilen matrisin en büyük, en küçük ve ortalaması nedir ?
buyuk=list2.max()
kucuk=list2.min()
ortalama=list2.mean()
# 12- Üretilen matrisin en büyük değerinin indeksi kaçtır =
buyuk=list2.argmax()
# 13 (10-20) arasındaki sayıları içeren dizinin ilk 3 elemanını seçiniz.
list=np.arange(10,20)
secim=list[0:3]
# 14- Üretilen dizinin elemanlarını tersten yazdırın.
tersten=list[::-1]
# 15- Üretilen matrisin ilk satırını seçiniz.
secim=list[0]
# 16- Üretilen matrisin 2.satır 3.sütundaki elemanı hangisidir ?
secim=list[1:2]
# 17- Üretilen matrisin tüm satırlardaki ilk elemanı seçiniz.
secim=list[:,0]
# 18- Üretilen matrisin her bir elemanının karesini alınız.
kare=np.square(list)
# 19- Üretilen matris elemanlarının hangisi pozitif çift sayıdır ?

sonuc=(list>0) & (list%2==0)
# Aralığı (-50, +50) arasında yapınız.
list=np.arange(-50,51)