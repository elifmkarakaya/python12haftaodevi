Python 3.12.0 (v3.12.0:0fb18b02c8, Oct  2 2023, 09:45:56) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license()" for more information.
class Araba:
    def __init__(self,marka,model):
        self.marka=marka
        self.model=model
    def bilgileri_yazdir(self):
        print(f"Marka:{self.marka}, Model:{self.model}")

        
araba=Araba("Renault","Clio")
araba.bilgileri_yazdir()
Marka:Renault, Model:Clio
class Dikdörtgen:
    def __init__(self, genislik, yukseklik):
        self.genislik=genislik
        self.yukseklik=yukseklik
    def alan_hesapla(self):
        return self.genislik*self.yukseklik

    
dikdortgen=Dikdörtgen(10,20)
alan=dikdortgen.alan_hesapla()
print(f"Dikdörtgenin Alanı:{alan}")
Dikdörtgenin Alanı:200
class Kare:
    def __init__(self,kenar):
        self.kenar=kenar
...     def kareyi_yazdir(self):
...         for i in range(self.kenar):
...             print("*",self.kenar)
... 
...             
>>> kare1=Kare(5)
>>> kare1.kareyi_yazdir
<bound method Kare.kareyi_yazdir of <__main__.Kare object at 0x103493bc0>>
>>> kare1.kareyi_yazdir()
* 5
* 5
* 5
* 5
* 5
>>> class HesapMakinesi:
...     def topla(self,sayi1,sayi2,sayi3=None):
...         if sayi3 is not None:
...             return sayi1+sayi2+sayi3
...         else:
...             return sayi1+sayi2
... 
...         
>>> hesapmakinesi=HesapMakinesi()
>>> sonuc1=hesap_makinesi.topla(10,20)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    sonuc1=hesap_makinesi.topla(10,20)
NameError: name 'hesap_makinesi' is not defined. Did you mean: 'hesapmakinesi'?
>>> sonuc2=hesapmakinesi.topla(10,20,30)
>>> print("3 sayının toplamı:",sonuc2)
3 sayının toplamı: 60
>>> class Merhaba:
...     def merhaba_yazdir(self):
...         print("Merhaba Dünya")
... 
...     
>>> merhaba=Merhaba()
>>> merhaba.merhaba_yazdir()
Merhaba Dünya
