Python 3.12.0 (v3.12.0:0fb18b02c8, Oct  2 2023, 09:45:56) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license()" for more information.
#Kullanıcıdan Alınan Metni Ekranda Gösterme
a=input("Metin:")
Metin:merhaba
print(a)
merhaba
#Kullanıcının Girdiği İki Sayıyı Toplama
a=int(input("1.sayı:"))
1.sayı:64
b=int(input("2.sayı:"))
2.sayı:76
print(a+b)
140
#Girilen Sayının Tek veya Çift Sayı Olduğunu Belirleme
a=int(input("Sayı:"))
Sayı:52
if a%2==0:
    print("çift")
else:
    print("tek")

    
çift
#İki Sayı ile İşlem Yapan Basit Hesap Makinesi
def hesapMakinesi():
    s1=int(input("1.sayı:"))
    s2=int(input("2.sayı:"))
    islem=input("Bir işlem seçiniz: (+,-,x,/)")
    if islem=="+":
        return s1+s2
    elif islem=="-":
        return s1-s2
    elif islem=="x":
        return s1*s2
    else:
        return s1/s2

    
#Hesap Makinesinde Kullanıcı Hatalarını Önleme
    
def hesapMakinesi():
    s1=int(input("1.sayı:"))
    s2=int(input("2.sayı:"))
    islem=input("Bir işlem seçiniz: (+,-,x,/)")
    if islem !="+" or islem!="-" or islem!="x" or islem!="/":
        print("Lütfen bir islem seçiniz:")
        if islem=="+":
            return s1+s2
        elif islem=="-":
            return s1-s2
        elif islem=="x":
            return s1*s2
        elif islem=="/":
            return s1/s2
        else:
            break
        
SyntaxError: incomplete input
#+/- İşaretine Her Basıldığında Sayıyı Arttırma/Azaltma
def arttır_azalt():
    sayi=int(input("Bir sayı giriniz:"))
    while True:
        secim=input("Arttırmak için +, azaltmak için -'ye basınız(q ile çıkış):")
        if secim=="+":
            sayi+=1
            print(sayi)
        elif secim=="-":
            sayi-=1
            print(sayi)
        elif secim=="q":
            print("çıkış yapıldı.")
            break
        else:
            print("Lütfen geçerli tuşlara basınız.")

            
#+10 ile -10 Arasındaki Sayıları Ekrana Yazma
            
for sayi in range(-10,11):
    print(sayi)

    
-10
-9
-8
-7
-6
-5
-4
-3
-2
-1
0
1
2
3
4
5
6
7
8
9
10
#Metindeki Her Harfin Arasına Virgül Koyma

metin=input("Metin:")
Metin:merhaba
print(*metin,sep=",")
m,e,r,h,a,b,a
#1 ile 100 Arasında Rastgele 10 Tam Sayı Üretip Dizi İçine Ekleme
import random
sayilar_dizisi=[]
for i in range(10):
    sayi=rastgele.randint(1,100)
    sayilar_dizisi.append(sayi)

    
Traceback (most recent call last):
  File "<pyshell#77>", line 2, in <module>
    sayi=rastgele.randint(1,100)
NameError: name 'rastgele' is not defined
for i in range(10):
    sayi=random.randint(1,100)
    sayilar_dizisi.append(sayi)

    
print(sayilar_dizisi)
[12, 77, 100, 62, 99, 17, 60, 85, 7, 13]
#-100 ile +100 Arasındaki 5’e Tam Bölünen Sayıları Yan Yana Gösterme
for i in range(-100,101):
    if i%5==0:
        print(sayi,end=" ")

        
13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 13 
#Üç Adet Sayıyı Karşılaştırıp Sıralama
s1=int(input("1.sayı:"))
1.sayı:53
s2=int(input("2.sayı:"))
2.sayı:64
s3=int(input("3.sayı:"))
3.sayı:75
sayilar=[s1,s2,s3]
sayilar.sort()
print(sayilar)
[53, 64, 75]
#Faktöriyel Hesaplama ve Açılımını Yazdırma
sayi=int(input("Sayı:"))
Sayı:13
faktoriyel=1
for i in range (1,sayi+1):
    faktoriyel*=i

    
print(f"{sayi}!={faktoriyel}")
13!=6227020800
#Metindeki İlk Kelime ile Son Kelimeyi Bulma
metin=input("Metin:")
Metin:merhaba medeniyet öğrencileri
kelimeler=metin.split()
print("İlk kelime:",kelimeler[0])
İlk kelime: merhaba
print("Son kelime:",kelimeler[-1])
Son kelime: öğrencileri
#Girilen Sayıların Toplamını ve Ortalamasını Bulma
sayilar=[]
while True:
    sayi=input("Sayı (çıkış için q):")
    if sayi=="q":
        break
    sayilar.append(int(sayi))

    
Sayı (çıkış için q):53
Sayı (çıkış için q):54
Sayı (çıkış için q):23
Sayı (çıkış için q):q
toplam=sum(sayilar)
ort=sum(sayilar)/len(sayilar)
print(toplam)
130
print(ort)
43.333333333333336
#Büyük Harfleri Küçük Harflere, Küçük Harfleri Büyük Harflere Dönüştürme
cumle=input("Cümle:")
Cümle:hERKESE mERHABA
cumle_revize=cumle.swapcase()
print(cumle_revize)
Herkese Merhaba
#Personel Maaşından Yüzdesel Zam Hesaplama
maas=int(input("Maaş giriniz:"))
Maaş giriniz:100000
zam=int(input("Zam oranı:"))
Zam oranı:30
yeni_maas=maas+(maas*zam/100)
print(yeni_maas)
130000.0
#Sayı Değerlerinin Toplamını Hesaplama
sayilar=[]
while True:
    sayi=input("Sayı (çıkış için q):")
    if sayi=="q":
        break
    else:
        sayilar.append(int(sayi))

        
Sayı (çıkış için q):123
Sayı (çıkış için q):53
Sayı (çıkış için q):642
Sayı (çıkış için q):344
Sayı (çıkış için q):q
print(sum(sayilar))
1162
#Kullanıcının Sonsuz Sayıda Girdiği Değerlerin Yanına Tek/Çift Yazma
while True:
    sayi=input("Sayı (çıkış için q):")
    if sayi=="q":
        break
    else:
        s=int(sayi)
        if s%2==0:
            print(s,"çift")
        else:
            print(s,"tek")

            
Sayı (çıkış için q):43
43 tek
Sayı (çıkış için q):12
12 çift
Sayı (çıkış için q):11
11 tek
Sayı (çıkış için q):94
94 çift
Sayı (çıkış için q):0
0 çift
Sayı (çıkış için q):q
#1 ile 300 Arasındaki Sayılardan 11 Sayısına Bölünenleri Bulma
for sayi in range (1,301):
    if sayi%11==0:
        print(sayi)

        
11
22
33
44
55
66
77
88
99
110
121
132
143
154
165
176
187
198
209
220
231
242
253
264
275
286
297
#Mutlak Sistemde Sınıfı Geçmek İçin Gereken Final Notunu Hesaplama
min_not=50
vize=int(input("Vize:"))
Vize:57
alinmasigereken_final=(min_not-(vize*0.4))/0.6
print(alinmasigereken_final)
45.333333333333336
#Üç Kenarı Girilen Üçgenin Alanını Hesaplama
import math
a=int(input("1.kenar:"))
1.kenar:12
b=int(input("2.kenar:"))
2.kenar:10
c=int(input("3.kenar:"))
3.kenar:15
yaricevre=(a+b+c)/2
alan=math.sqrt(yaricevre-(yaricevre-a)*(yaricevre-b)*(yaricevre-c))
Traceback (most recent call last):
  File "<pyshell#165>", line 1, in <module>
    alan=math.sqrt(yaricevre-(yaricevre-a)*(yaricevre-b)*(yaricevre-c))
ValueError: math domain error
#Metindeki Sesli Harf Sayısını Hesaplama
sesli="euıoüaiöEUIOÜAİÖ"
metin=input("metin")
metinveri bilimine giriş
sayi=0
for harf in metin:
    if harf in sesli:
        sayi+=1
... 
...         
>>> print("Sesli harf sayısı:",sayi)
Sesli harf sayısı: 8
>>> #Her Sayıyı Kendisi Kadar Yan Yana Yazdırma
>>> sayi=int(input("Bir sayı gir:"))
Bir sayı gir:8
>>> print(str(sayi)*sayi)
88888888
>>> #Tekrarsız Rastgele Sayı Üretme
>>> import random
>>> sayilar=random.sample(range(1,51),10)
>>> print(sayilar)
[45, 15, 39, 18, 2, 19, 7, 27, 42, 35]
>>> #Asal Çarpanlarını Bulma
>>> sayi=int(input("Sayı:"))
Sayı:64
>>> asal_carpanlar=[]
>>> for i in range(2,sayi+1):
...     while sayi%i==0:
...         asal_carpanlar.append(i)
...         sayi//=i
... 
...         
>>> print(asal_carpanlar)
[2, 2, 2, 2, 2, 2]
>>> #Metindeki En Uzun Kelimeyi Bulma
>>> metin=input("Metin:")
Metin:herkese merhaba arkadaşlar günaydın
>>> kelimeler=metin.split()
>>> en_uzun=kelimeler[0]
>>> for k in kelimeler:
...     if len(k)>len(en_uzun):
...         en_uzun=k
... 
...         
>>> print(en_uzun)
arkadaşlar
>>> #Kümülatif Toplam Hesaplama
>>> sayi=0
>>> while True:
...     s=int(input("Bir sayı giriniz (çıkış için q):"))
...     if s=="q":
...         print(sayi)
...         break
...     else:
...         print(sayi+s)
... 
...         
Bir sayı giriniz (çıkış için q):12
12
Bir sayı giriniz (çıkış için q):45
45
Bir sayı giriniz (çıkış için q):q
Traceback (most recent call last):
  File "<pyshell#209>", line 2, in <module>
    s=int(input("Bir sayı giriniz (çıkış için q):"))
ValueError: invalid literal for int() with base 10: 'q'
