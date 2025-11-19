okul=" kayseri fen lisesi "
tarih="1893"
print(okul+" "+tarih)

#strin büyük küçük harf

#upper büyük yazdırır / metodlarda parantez koyulur
print(okul.upper())
print(okul.lower())
print(okul.capitalize())
#split komutu değişkeni listeler
#split parantez içine tırnak içinde yazdığın yerden böler
print(okul.split())
print(okul)
#strip komudu boşlukları siler
print(okul.strip())
#değişken startswith parantezi içine yazdığın karakterle başlıyorsa true başlamıyorsa false yazar
print(okul.startswith(" k"))
#count parantezi içine yazılan o karakter sayısını sayar
print(okul.count("e"))

#string parçalama

#ikinci karakterde ne olduğunu gösterir
print(okul[2])
#ilk 3 karakteri gösterir
print(okul[0:3])
print(okul[:3])
print(okul[18:0:-1])
print(okul[-5])
print(okul[2:18:3])

print(len(okul))
print(len(tarih))