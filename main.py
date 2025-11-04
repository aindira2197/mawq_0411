#1 - misol
sonlar = [-3, -1, 0, 2, 4, -5, 6]
musbat_kvadrat = [x**2 for x in sonlar if x > 0]
print(musbat_kvadrat)

#2 - misol
uchga_bol = [x for x in range(1, 51) if x % 3 == 0]
print(uchga_bol)

#3 - misol
satr = input("Satr kiriting: ")
katta = [harf.upper() for harf in satr]
print(katta)

#4 - misol
sonlar = [1, 3, 5, 7, 9, 2, 10]
katta_5 = [x for x in sonlar if x > 5]
print(katta_5)

#5 - misol
tub_sonlar = [x for x in range(2, 101) if all(x % i != 0 for i in range(2, int(x**0.5) + 1))]
print(tub_sonlar)

#6 - misol
satr = input("Satr kiriting: ")
unlilar = [harf for harf in satr if harf.lower() in 'aeiouаеёиоуэюя']
print(unlilar)

#7 - misol
sonlar = [2, 4, 6, 8]
indeks_kop = [x * i for i, x in enumerate(sonlar)]
print(indeks_kop)

#8 - misol
sonlar = list(map(int, input("Sonlarni probel bilan kiriting: ").split()))
ikki_barobar = [x * 2 for x in sonlar if x % 2 == 0]
print(ikki_barobar)

#9 - misol
satrlar = ["salom", "python", "list", "comprehension", "uzun"]
uzunlar = [s for s in satrlar if len(s) > 5]
print(uzunlar)

#10 - misol
toq_kvadrat = [x**2 for x in range(1, 21) if x % 2 != 0]
print(toq_kvadrat)
