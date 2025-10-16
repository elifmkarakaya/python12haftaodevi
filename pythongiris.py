Python 3.12.0 (v3.12.0:0fb18b02c8, Oct  2 2023, 09:45:56) [Clang 13.0.0 (clang-1300.0.29.30)] on darwin
Type "help", "copyright", "credits" or "license()" for more information.
print("sinan")
sinan
print("sinan","başarslan","T","B","M",sep='.')
sinan.başarslan.T.B.M
a="ali"
b=5
c=3.5
d="k"
type(a)
<class 'str'>
type(b)
<class 'int'>
type(c)
<class 'float'>
type(d)
<class 'str'>
liste1=[1,33,5,4,5,4]
liste1[0]
1
len(liste1)
6
dir(liste1)
['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', 'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']
liste2=[1,33,5,4,5,4]
liste2.sort()
liste2
[1, 4, 4, 5, 5, 33]
liste2[0]=100000
liste2[0]
100000
liste2
[100000, 4, 4, 5, 5, 33]
liste2.pop()
33
liste2.append(25)
liste2.insert(7,"25")
liste2
[100000, 4, 4, 5, 5, 25, '25']
liste2[7]
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    liste2[7]
IndexError: list index out of range
demet=("ali","ayşe")
demet
('ali', 'ayşe')
len(demet)
2
demet[0]
'ali'
dir(demet)
['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 'count', 'index']
demet.count("ali")
1
demet.index("ali")
0
x="sinan"
type(x)
<class 'str'>
x.capitalize()
'Sinan'
def selam():
    print("selam")

    
help(print)
Help on built-in function print in module builtins:

print(*args, sep=' ', end='\n', file=None, flush=False)
    Prints the values to a stream, or to sys.stdout by default.

    sep
      string inserted between values, default a space.
    end
      string appended after the last value, default a newline.
    file
      a file-like object (stream); defaults to the current sys.stdout.
    flush
      whether to forcibly flush the stream.

selam()
selam
def selamGotur(isim):
    print("selam",isim)

    
selamGotur("sinan")
selam sinan
def topla():
    print("toplama yapan fonksiyon")

    
def topla(deger,deger2):
    print("{},{} değerlerini alır.".format(deger,deger2))

    
def topla(parametre):
    print("alınan değerler:",parametre)

    
topla(5)
alınan değerler: 5
topla(3,5)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    topla(3,5)
TypeError: topla() takes 1 positional argument but 2 were given
selam()
selam
selam("sinan)
      
SyntaxError: incomplete input
selam("sinan")
      
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    selam("sinan")
TypeError: selam() takes 0 positional arguments but 1 was given
def topla(a,b):
    c=a+b
    return c

def kareal(a):
    return a*a

sonuc=kareal(4)
print("istenilen değerin karesi {}:".format(sonuc))
istenilen değerin karesi 16:
sonuc=kareal(8)
print("istenilen değerin karesi",sonuc)
istenilen değerin karesi 64
print("sinan")
sinan
def selam(d):
    print("girilen değer",d)

    
selam("gül")
girilen değer gül
help(format)
Help on built-in function format in module builtins:

format(value, format_spec='', /)
    Return type(value).__format__(value, format_spec)

    Many built-in types implement format_spec according to the
    Format Specification Mini-language. See help('FORMATTING').

    If type(value) does not supply a method named __format__
    and format_spec is empty, then str(value) is returned.
    See also help('SPECIALMETHODS').

a=int(input("1.sayı:"))
1.sayı:53
b=int(input("2.sayı:"))
2.sayı:12
def cikar(x,y):
    print("sonuç:",a-b)
    return a-b

def kareal(x):
    return a*a

sonuc=cikar(a,b)
sonuç: 41
kareal(a)
2809
cikar(5,5)
sonuç: 41
41
def ceyrek(x):
    return x/4

def küpal(x):
    return x*x*x

küpal(3)
27
ceyrek(4)
1.0
küpal(ceyrek(12))
27.0
print(küpal(ceyrek(20)))
125.0
liste1=[1,2,3,4,5]
liste1
[1, 2, 3, 4, 5]
liste2=[i*2 for i in liste1]
liste2
[2, 4, 6, 8, 10]
kare=lambda x:x*x
def toplama(x,y):
    return x+y

toplama=lambda x,y: x+y

toplama(5,5)
10
isim="sinan"
pass="sinan"
SyntaxError: invalid syntax
import math as matematik
matematik.pow(2,2)
4.0
2**2
4
matematik.cos(60)
-0.9524129804151563
matematik.sin(60)
-0.3048106211022167
matematik.sqrt(4)
2.0
from math import *
import time
import random
rastgele=random.randint(1,100)
rastgele
74
import random
import time
rastgele=random.randint(1,100)
tahmin=5
while True:
    tahmin=int(input("tahmin gir 1-100 arası:"))
    print("kontrol ediliyor")
    if tahmin==rastgele:
        print("kontrol ediliyor")
        time.sleep(1)
        print("girilen sayı",tahmin)
        break
    elif tahmin<rastgele:
        tahmin<rastgele:
            
SyntaxError: incomplete input
while True:
    tahmin=int(input("tahmin gir 1-100 arası:"))
    print("kontrol ediliyor")
    if tahmin==rastgele:
        print("kontrol ediliyor")
        time.sleep(1)
        print("girilen sayı",tahmin)
        break
    elif tahmin<rastgele:
        tahmin=tahmin-1
        print("sayıyı büyüt")
    elif tahmin>rastgele:
        tahmin=tahmin-1
        print("sayıyı küçült")
    else:
        break

    
tahmin gir 1-100 arası:12
kontrol ediliyor
sayıyı büyüt
tahmin gir 1-100 arası:43
kontrol ediliyor
sayıyı büyüt
tahmin gir 1-100 arası:a
Traceback (most recent call last):
  File "<pyshell#145>", line 2, in <module>
    tahmin=int(input("tahmin gir 1-100 arası:"))
ValueError: invalid literal for int() with base 10: 'a'
a=5
string="dogus"
isci_ismi"ali"
SyntaxError: invalid syntax
isci_ismi="ali"
isci_yas=50
isci_adres="üsküdar"
isci_kurum="dogus"
class Calisan():
    pass

calisan1=Calisan()
class Arac():
    renk="sarı"
    model="jeep"
    marka="kia"

    
a1=Arac()
print(a1)
<__main__.Arac object at 0x101a4bf80>
print(a1.marka)
kia
print(a1.model)
jeep
print(a1.renk)
sarı
a1.marka="BMW"
print(a1.marka)
BMW
class Kare():
    kenar=10
    def alan(self):
        alan=self.kenar*self.kenar
        print("Alan",alan)

        
k1=Kare()
print(k1)
<__main__.Kare object at 0x101cdaae0>
print(k1)
<__main__.Kare object at 0x101cdaae0>
print(k1.kenar)
10
print(k1.alan())
Alan 100
None
class Isci():
    yas=20
    maas=1000
    def yasaGoreMaasOranla(self):
        print(self.yas/self.maas)

        
isci1=Isci()

isci1.yasaGoreMaasOranla()
0.02
def yasMaasOranı(yas,maas):
    a=yas/maas
    print("oran:\t{}".format(a))

    
yasMaasOranı(20,2000)
oran:	0.01
class Hayvan():
    def __init__(self,isim,yas):
        self.isim=isim
        self.yas=yas
    def getYas(self):
        return self.yas
    def getAd(self):
        return self.isim

    
h1=Hayvan("dog",2)
h1_yas=h1.getYas()
print("h1 in yaşı:",h1_yas)
h1 in yaşı: 2
h1_isim=h1.getAd()
print("h1 in ismi:",h1_ismi)
Traceback (most recent call last):
  File "<pyshell#208>", line 1, in <module>
    print("h1 in ismi:",h1_ismi)
NameError: name 'h1_ismi' is not defined. Did you mean: 'h1_isim'?
h2.Hayvan("cat",3)
Traceback (most recent call last):
  File "<pyshell#209>", line 1, in <module>
    h2.Hayvan("cat",3)
NameError: name 'h2' is not defined. Did you mean: 'h1'?
h2=Hayvan("cat",3)
h2_yas=h2.getYas()
print("h2in yaşı:",h2_yas)
h2in yaşı: 3
class Makine():
    "Hesap Makinesi"
    def __init__(self,a,b):
        self.deger1=a
        self.deger2=b
    def topla(self):
        sonuc=self.deger1+self.deger2
        return sonuc
    def carp(self):
        sonuc=self.deger1*self.deger2
        return sonuc
    def cikar(self=:
              
SyntaxError: incomplete input
class Makine():
    "Hesap Makinesi"
    def __init__(self,a,b):
        self.deger1=a
        self.deger2=b
    def topla(self):
        sonuc=self.deger1+self.deger2
        return sonuc
    def carp(self):
        sonuc=self.deger1*self.deger2
        return sonuc
    def cikar(self)
    
SyntaxError: incomplete input
class Makine():
    "Hesap Makinesi"
    def __init__(self,a,b):
        self.deger1=a
        self.deger2=b
    def topla(self):
        sonuc=self.deger1+self.deger2
        return sonuc
    def carp(self):
        sonuc=self.deger1*self.deger2
        return sonuc
    def cikar(self):
        return self.deger1-self.deger2
    def bol(self):
        return self.deger1/self.deger2

    
class Banka():
    def __init__(self,isim,para,adres):
        self.isim=isim
        self.para=para
        self.adres=adres

        
hesap1=Banka("Sinan",1000,"İstanbul")
hesap2=Banka("Ayşe",5000,"Erzurum")
hesap1.para
1000
hesap2.para=hesap2.para+hesap1.para
hesap2.para
6000
hesap1.para=0
hesap1.para
0
class Banka2;():
    
SyntaxError: invalid syntax
class Banka2():
    def __init__(self,isim,para,adres):
        self.__isim=isim
        self.__para=para
        self.__adres=adres
    def getPara(self):
        return self.__para
    def setPara(self,miktar):
        self.__para=miktar
    def islemSayisi(self):
        self.__para=self.__para-10

        
hes1=Banka2("Sinan",1000,"İstanbul")
hes2=Banka2("Ayşe",5000,"Erzurum")
print("1.hesaptaki para:",hes1.getPara())
1.hesaptaki para: 1000
hes1.setPara(100)
print("set işlemi sonrası 1.hesaptaki para değişimi:",hes1.getPara())
set işlemi sonrası 1.hesaptaki para değişimi: 100
class Animal ():
    def __init__(self):
        print("hayvan sınıfının yapıcı metotu")
    def sesCikar(self):
        print("hav,miyav,vak...")
    def hareket(self):
        print("zıplar,koşar,yürür")

        
class kedi(Animal):
    def __init__(self):
        super().__init__()
        print("kedi sınıfı oluşturuldu")
    def sesCikar(self):
        print("miyav")
    def DokuzCan(self):
        print("Bu sevimli hayvanlar hep 4 ayak üstüne düşer.")

        
k1=kedi()
hayvan sınıfının yapıcı metotu
kedi sınıfı oluşturuldu
k1.sesCikar()
miyav
k1.hareket()
zıplar,koşar,yürür
k1.DokuzCan()
Bu sevimli hayvanlar hep 4 ayak üstüne düşer.
class kus(Animal):
    def __init__(self):
        print("kuş sınıfı oluşturuldu")
    def ucma(self):
        print("kanatları vardır uçarlar")

        
kus1=kus()
kuş sınıfı oluşturuldu
kus1.ucma()
kanatları vardır uçarlar
kus1.hareket()
zıplar,koşar,yürür
class Animal():
    pass

class kus(Animal):
    pass

a=Animal()

from abc import ABC, abstractmethod
class Animal (ABC):
    @abstractmethod
    def yurume(self):
        pass
    def kosma(self):
        pass

    
class kus(Animal):
    def __init__(self):
        print("kuş oluşturuldu.")
    def yurume(self):
        print("kuşlar pek yürümez")
    def kosma(self):
        print("kuşlar pek koşmaz")

        
a=Animal()
Traceback (most recent call last):
  File "<pyshell#317>", line 1, in <module>
    a=Animal()
TypeError: Can't instantiate abstract class Animal without an implementation for abstract method 'yurume'
b=kus()
kuş oluşturuldu.
b.kosma()
kuşlar pek koşmaz
b.yurume()
kuşlar pek yürümez
class Animal():
    def sesVer(self):
        print("ses çıkarırlar")

    
class kedi(Animal):
    def sesVer(self):
        print("miyav")

        
a=Animal()
a.sesVer()
ses çıkarırlar
k.kedi()
Traceback (most recent call last):
  File "<pyshell#331>", line 1, in <module>
    k.kedi()
NameError: name 'k' is not defined. Did you mean: 'k1'?
k.sesVer()
Traceback (most recent call last):
  File "<pyshell#332>", line 1, in <module>
    k.sesVer()
NameError: name 'k' is not defined. Did you mean: 'k1'?
class Hayvanlar:
    def __init__(self,isim):
        self.isim=isim
    sef tepki(self):
        
SyntaxError: invalid syntax
class Hayvanlar:
    def __init__(self,isim):
        self.isim=isim
    def tepki(self):
        raise NotImplementedError("Hata")

    
class Kedi(Hayvanlar):
    def tepki(self):
        return "Miyav!"

    
class Kopek(Hayvanlar):
    def tepki(self):
        return "Hav hav"

    
hayvan=[Kedi("Boncuk"),Kedi("Tekir"),Kopek("Elmas")]
for hyvn in hayvan:
    print(hyvn.isim+":",hyvn.tepki())

    
Boncuk: Miyav!
Tekir: Miyav!
Elmas: Hav hav
>>> class Animal():
...     def __init__(self,name):
...         self.name=name
...     def talk(self):
...         raise NotImplementedError("Subclass must implement abstract method")
... 
...     
>>> class Cat(Animal):
...     def talk(self):
...         return "Meow"
... 
...     
>>> class Dog(Animal):
...     def talk(self):
...         return "Woof woof"
... 
...     
>>> animals=[Cat("Missy"),Cat("Mr,Mistoffelees",Dog("Lassie")]
...          
SyntaxError: closing parenthesis ']' does not match opening parenthesis '('
>>> animals=[Cat("Missy"),Cat("Mr,Mistoffelees"),Dog("Lassie")]
...          
>>> for animal in animals:
...          print(animal.name+":",+animal.talk())
... 
...          
Traceback (most recent call last):
  File "<pyshell#371>", line 2, in <module>
    print(animal.name+":",+animal.talk())
TypeError: bad operand type for unary +: 'str'
>>> for animal in animals:
...          print(animal.name+":"+animal.talk())
... 
...          
Missy:Meow
Mr,Mistoffelees:Meow
Lassie:Woof woof
