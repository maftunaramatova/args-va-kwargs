# 26.07.2025-yil
# Mavzu:Args va kwargs masalalari

# args bo'yicha masalalar to'plami

##1-Masala:

# def baholar_ortachasi(*args):
#     if len(args) == 0:
#         return "Baholar kiritilmagan"
#
#     yigindi = 0
#     for baho in args:
#         yigindi += baho
#
#     ortacha = yigindi / len(args)
#     return ortacha
#
#
# print(baholar_ortachasi(5, 4, 3, 5, 4))
# print(baholar_ortachasi(5, 5, 5))

##2-Masala:

# def umumiy_summa(*args):
#     summa = 0
#     for narx in args:
#         summa += narx
#     return summa
#
# print(umumiy_summa(12000, 8500, 15000))
# print(umumiy_summa(5000, 3000, 7500, 2000))


##3-Masala:

# def eng_katta(*args):
#     if len(args) == 0:
#         return "Sonlar kiritilmagan"
#
#     maksimum = args[0]
#     for son in args:
#         if son > maksimum:
#             maksimum = son
#
#     return maksimum
#
#
# print(eng_katta(45, 23, 67, 12, 89))
# print(eng_katta(5, 5, 5))

##4-Masala:
# def matnlarni_birlashtirish(*args):
#     natija = ""
#     for i, matn in enumerate(args):
#         if i > 0:
#              natija += " "
#         natija += str(matn)
#
#     return natija
# print(matnlarni_birlashtirish("salom ","dunyo","!"))
# print(matnlarni_birlashtirish("Python","dasturlash","tili"))
 ##5-Masala:
# def juft_sonlar_hisoblash(*args):
#     juftlar = 0
#     for son in args:
#         if son % 2 == 0:
#             juftlar += 1
#     return juftlar
#
# print(juft_sonlar_hisoblash( 2,3,  4,  6))
# print(juft_sonlar_hisoblash(11, 13, 15))
# print(juft_sonlar_hisoblash(8, 10, 12, 14, 16))

##6-Masala:

# def minimal_qiymat(*args):
#     if not args:
#         return "Hech qanday son kiritilmadi."
#
#     for val in args:
#         if not isinstance(val, (int, float)):
#             return "Faqat sonlar kiritilishi kerak."
#
#     eng_kichik = args[0]
#     for son in args[1:]:
#         if son < eng_kichik:
#             eng_kichik = son
#     return eng_kichik
#
# print(minimal_qiymat(12, 5, 8, 3, 10))
# print(minimal_qiymat(7.2, 3.4, 9.1))
# print(minimal_qiymat())

##7-Masala:
# def kopaytma(*args):
#     result = 1
#     for son in args:
#         result *= son
#     return result
#
# print(kopaytma(10, 3, 4))     # natija: 120 ga teng bo'ladi.
# print(kopaytma(1,2))          #natija : 2 ga teng bo'ladi.
# print(kopaytma(8))            # natija:8 ga teng bo'ladi.
# print(kopaytma())             #natija: 1 ga teng bo'ladi.


##8-Masala:
# def musbat_son(*args):
#     if len(args) == 0:
#         return "Musbat son kiritilmagan"
#
#     musbat = args[0]
#     for son in args:
#         if son == musbat:
#             musbat = son
#
#     return musbat
#
# print(musbat_son(1,-9,-0))  #natija: 1 ga teng
# print(musbat_son(7,-8,-32)) #natija:7 ga teng

##9-Masala:
# def sonlarni_tartiblash(*numbers):
#     sonlar = list(numbers)
#
#     #Pufakcha algoritmi
#     n =len (sonlar)
#     for x in range(n):
#         for y in range (0,n-x-1):
#             if sonlar[y] > sonlar[y+1]:
#                 sonlar[y],sonlar[y+1] = sonlar [y + 1],sonlar[y]
#
#     return sonlar
#
# print(sonlarni_tartiblash(-23,20,78,1,-39,-9,100))

##10-Masala:
# def takrorlanuvchilar(*args):
#     hisoblagich = {}
#
#     for element in args:
#         if element in hisoblagich:
#             hisoblagich[element] += 1
#         else:
#             hisoblagich[element] = 1
#
#     natija = []
#     for element, soni in hisoblagich.items():
#         if soni > 1 and element not in natija:
#             natija.append(element)
#
#     return natija
#
#
# print(takrorlanuvchilar(1, 2, 3, 2, 4, 1, 5))  # [1, 2]
# print(takrorlanuvchilar('a', 'b', 'c', 'a'))  # ['a']

##11-Masala:
# def son_va_kopaytma(*args):
#     yigindi = 0
#     kopaytma = 1
#
#     for son in args:
#         yigindi += son
#         kopaytma *= son
#
#     return yigindi, kopaytma
#
#
# son, kopaytma = son_va_kopaytma(78, 15, 4,0)
# print("Yig'indi:", son)
# print("Ko'paytma:", kopaytma)

# #12-Masala:
# def eng_uzun_matn(*args):
#     if not args:
#         return "Hech qanday matn berilmagan."
#
#     eng_uzun = args[0]
#
#     for matn in args[1:]:
#         if len(matn) > len(eng_uzun):
#             eng_uzun = matn
#
#     return eng_uzun
#
#
# print(eng_uzun_matn("Salom", "Dunyo", "Bu juda uzun matn hisoblanadi", "Qisqa"))

##13-Masala:
# def summa(*sonlar):
#     yigindi = 0
#     for son in sonlar:
#         son_str = str(abs(son))
#         for raqam in son_str:
#             if raqam.isdigit():
#                 yigindi += int(raqam)
#     return yigindi
# sonlar=int(input("Son kiriting: "))
# print("Yig'indi: ",summa(sonlar))

##14-Masala:
## 14-masala:
# def noyob_elementlar (*son):
#     element_sanash = {}
#     for element in son:
#         if element in element_sanash:
#             element_sanash[element] += 1
#         else:
#             element_sanash[element] = 1
#     noyoblar = [element for element,soni in element_sanash.items() ]
#     return noyoblar
# print(noyob_elementlar(1,2,4,4,8,9))

##15-Masala:
# def juft_toq_guruhlash(*sonlar):
#     juft_sonlar = []
#     toq_sonlar = []
#
#     for son in sonlar:
#         if son % 2 == 0:
#             juft_sonlar.append(son)
#         else:
#             toq_sonlar.append(son)
#
#     return juft_sonlar, toq_sonlar
#
#
# juft, toq = juft_toq_guruhlash(1, 2, 3, 4, 5, 6, 7, 8)
# print("Juft sonlar:", juft)  # [2, 4, 6, 8]
# print("Toq sonlar:", toq)  # [1, 3, 5, 7]
#
# ##16-Masala:
# def intervaldagi_sonlarni_sanash(min_val, max_val, *args):
#     hisoblagich = 0
#     for son in args:
#         if min_val <= son <= max_val:
#             hisoblagich += 1
#     return hisoblagich
# natija = intervaldagi_sonlarni_sanash(60, 100, 45, 67, 89, 23, 100, 59, 60, 101)
# print(natija)

##17-Masala:
# def matnlar_uzunligini_hisoblash(*args):
#     umumiy_uzunlik = 0
#     for matn in args:
#         umumiy_uzunlik += len(matn)
#     return umumiy_uzunlik
#
# natija = matnlar_uzunligini_hisoblash("Assalomu aleykum !","Darsimizga xush kelibsiz!")
# print(natija)

##18-Masala:
# def eng_kop_takrorlangan_element(*args):
#     hisoblagich = {}
#     for element in args:
#         if element in hisoblagich:
#             hisoblagich[element] += 1
#         else:
#             hisoblagich[element] = 1
#
#     eng_kop = None
#     eng_kop_element = 0
#     for element,soni in hisoblagich.items():
#        if soni > eng_kop_element:
#             eng_kop = element
#             eng_kop_element = soni
#     return eng_kop
#
# print(eng_kop_takrorlangan_element(1,1,2,4,5,1,7,9,0,1))
# print(eng_kop_takrorlangan_element('a','b','c','b','b'))
# print(eng_kop_takrorlangan_element(1,1,4,4))

##19-masala:
# def musbat_va_manfiy_yigindi(*args):
#     musbat_yigindi = 0
#     manfiy_yigindi = 0
#
#     for son in args:
#         if son > 0:
#             musbat_yigindi += son
#         elif son < 0:
#             manfiy_yigindi += son
#
#     return musbat_yigindi, manfiy_yigindi
# print(musbat_va_manfiy_yigindi(10, -5, 3, -2, 0))  # (13, -7)
# print(musbat_va_manfiy_yigindi(-1, -2, -3))        # (0, -6)
# print(musbat_va_manfiy_yigindi(1, 2, 3))           # (6, 0)

##20-Masala:











##21-Masala: