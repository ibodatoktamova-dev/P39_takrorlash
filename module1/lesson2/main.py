# price = int(input("Mahsulot narxini kiriting: "))
# discount = 0
# if price >= 100000:
#     discount = 20
# elif price >= 50000:
#     discount = 10
# elif price >= 20000:
#     discount = 5
# else:
#     discount = 0
# discount_price = price - (price * discount / 100)
# print(f"Chegirma: {discount} %")
# print(f"To'lanadigan summa: {discount_price} so'm")

# 1
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# if (a > b and a + b > 20) or (a == b and a * b % 2 == 0):
#     print("SUCCESS")
# else:
#     print("FAIL")

# 2
# a = int(input("Son kiriting: "))
# musbat = a > 0
# juft = a % 2 == 0
# katta = a > 10
# sanoq = 0
# if musbat:
#     sanoq += 1
# if juft:
#     sanoq += 1
# if katta:
#     sanoq += 1
# if sanoq == 1:
#     print("TRUE")
# else:
#     print("FALSE")

# 3
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))
# katta = 0
# kichik = 0
# if a > b and a > c:
#     katta = a
# if b > a and b > c:
#     katta = b
# if c > a and c > b:
#     katta = c
# if a < b and a < c:
#     kichik = c
# if b < a and b < c:
#     kichik = b
# if c < a and c < b:
#     kichik = c
# if katta % 2 == 0 and kichik % 2 != 0 and katta - kichik > 10:
#     print("WIN")
# else:
#     print("LOSE")

# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))
# maxx = max(a,b,c)
# minn = min(a,b,c)
# if maxx % 2 == 0 and minn % 2 != 0 and maxx - minn > 10:
#     print("WIN")
# else:
#     print("LOSE")

# 4
# a = int(input("Son kiriting: "))
# if (a > 0 and a % 2 == 0) or (a < 0 or a % 2 != 0):
#     print("YES")
# else:
#     print("NO")

# 5
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))
# if (a > b > c) or (a == c):
#     print("PASS")
# else:
#     print("FAIL")

# Topshiriqlar
# 1
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))
# maxx = max(a, b, c)
# print(f"eng katta son: {maxx}")

# 2
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# if a % 3 == 0 and b % 3 == 0:
#     print("Ikkalasi ham 3ga bo'linadi")
# elif a % 3 == 0:
#     print("Faqat birinchisi 3ga bo'linadi")
# elif b % 3 == 0:
#     print("Faqat ikkinchisi 3ga bo'linadi")
# else:
#     print("Hech qaysisi 3ga bo'linmaydi")

# 3
# birth = int(input("Tug'ilgan yilingizni yozing: "))
# age = 2026 - birth
# if 0 <= age <= 12:
#     print("Bola")
# elif 13 <= age <= 17:
#     print("O'smir")
# elif 18 <= age <= 25:
#     print("Yosh")
# elif 26 <= age <= 59:
#     print("Kattalar")
# else:
#     print("Qariyalar")

# 4
# exam1 = int(input("1-imtihon ballini yozing: "))
# exam2 = int(input("2-imtihon ballini yozing: "))
# exam3 = int(input("3-imtihon ballini yozing: "))
# avg = (exam1 + exam2 + exam3) / 3
# if avg >= 90:
#     print("A'lo")
# elif 75 <= avg < 90:
#     print("Yaxshi")
# elif 60 <= avg < 75:
#     print("Qoniqarli")
# else:
#     print("Yomon")

# 5
# a = int(input("1-sonni kiriting: "))
# b = int(input("2-sonni kiriting: "))
# c = int(input("3-sonni kiriting: "))
# if a > 0 and b > 0 and c > 0:
#     print("Hammasi musbat")
# elif a < 0 and b < 0 and c < 0:
#     print("Hammasi manfiy")
# else:
#     print("Aralash")


# 6
# day = int(input("hafta kunini kiriting(1-7): "))
# time = int(input("soat kiriting(0-24): "))
# if 1 <= day <= 5 and 9 <= time <= 18:
#     print("Ish vaqti")
# else:
#     print("Dam olish vaqti")

# Hometasks
# 1
# year = int(input("Yil kiriting: "))
# if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
#     print("Kabisa yili")
# else:
#     print("Oddiy yil")

# 2
# eni = int(input("Tor'tburchakning eni: "))
# boyi = int(input("Tor'tburchakning bo'yi: "))
# yuza = eni * boyi
# if yuza >= 100:
#     print("Katta maydon")
# elif 50 <= yuza < 100:
#     print("O'rtacha maydon")
# else:
#     print("Kichik maydon")

# 3
# a = int(input("To'rt xonali son: "))
# b = a//100
# c = a % 100
# if b > c:
#     print("Birinchi yarmi katta: ", b)
# else:
#     print("Ikkinchi yarmi katta yoki teng: ", c)

# 4
# price = int(input("Narx: "))
# discount = int(input("Chegirma(%): "))
# discount_price = price - (price * discount/100)
# if discount_price < 50000:
#     print("Juda kam")
# elif 50000 < discount_price <= 150000:
#     print("O'rtacha")
# else:
#     print("Qimmat")
# print(discount_price)

# 5
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# if a % 2 == 0 and b % 2 == 0:
#     print("Ikkalasi ham juft")
# elif a % 2 != 0 and b % 2 != 0:
#     print("Ikkalasi ham toq")
# else:
#     print("Aralash")

# 6
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# if a > 0 and b > 0:
#     print("Ikkalasi ham musbat")
# elif a < 0 and b < 0:
#     print("Ikkalasi ham manfiy")
# else:
#     print("Aralash")

# 7
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# c = a + b
# d = a * b
# if c > d:
#     print("Yig'indi katta")
# elif c < d:
#     print("Ko'paytma katta")
# else:
#     print("Teng")

# 8
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# c = int(input("3-son: "))
# d = int(input("4-son: "))
# e = int(input("5-son: "))
# f = a + b + c + d + e
# if f > 500:
#     print("Juda katta yig'indi", f)
# elif 200 <= f < 500:
#     print("O'rtacha yig'indi", f)
# elif 0 <= f < 200:
#     print("Kichik yig'indi", f)
# else:
#     print("Manfiy yig'indi", f)

# 9
# a = int(input("1-son: "))
# b = int(input("2-son: "))
# if a > b:
#     c = a / b
#     if c > 10:
#         print("Katta farq", c)
#     elif 5 <= c < 10:
#         print("O'rtacha farq", c)
#     elif 2 <= c < 5:
#         print("Kichik farq", c)
#     else:
#         print("Juda kichik farq", c)
# elif a < b:
#     d = b / a
#     if d > 10:
#         print("Katta farq", d)
#     elif 5 <= d < 10:
#         print("O'rtacha farq", d)
#     elif 2 <= d < 5:
#         print("Kichik farq", d)
#     else:
#         print("Juda kichik farq", d)
# else:
#     print("Ikkala son teng", a, b)


print("hello world")
print("hello world")
print("hello world")
