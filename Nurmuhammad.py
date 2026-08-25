#ames = ["ali", "vali", "sardor", "madina", "aziza"]
#print(names[0].upper())
#print(names[1].upper())
#print(names[2].upper())
#print(names[3].upper())
#print(names[4].upper())
#print(names[0].capitalize())
#print(names[1].capitalize())
#print(names[2].capitalize())
#print(names[3].capitalize())
#print(names[4].capitalize())
#print("---")
#print(names[0])
#print(names[1])
#print(names[2])
#print(names[3])
#print(names[4])
#print("---")
#print("'a' harfi bor ismlar soni:", len(names))

##------------------------------------------------##

#students = 
    #"Nurmuhammad Axmedov",
    #"Nurmuhammad Axmedov",
   # "Nurmuhammad Axmedov",
   # "Nurmuhammad Axmedov",
  #  "Nurmuhammad Axmedov"

#names = [
   # students[0].split()[0],
   # students[1].split()[0],
   # students[2].split()[0],
   # students[3].split()[0],
   # students[4].split()[0]

#surnames = [
   # students[0].split()[1],
    #students[1].split()[1],
    #students[2].split()[1],
    #students[3].split()[1],
   # students[4].split()[1]

#print("Ism:", names)
#print("Familiya:", surnames)
#print("Eng uzun ismlar:", names[1], names[2])
#print("A bilan boshlanadigan:")
#print(students[0])
#print(students[3])s

##-----------------------------------------------##

#phones = [
   # "+998 90 123 45 67",
  # "+998 91 555 22 11",
  #  "+998 93 777 88 99",
 #   "+998 95 111 22 33"
#]
#clean_phones = [
  #  phones[1].replace(" ", ""),
 #   phones[2].replace(" ", ""),
 #   phones[3].replace(" ", "")
#]
#rint(clean_phones[0])
#print(clean_phones[1])
#print(clean_phones[2])
#print(clean_phones[3])

#print("+998 bilan boshlanadiganlar:")
#print(clean_phones[0])
#print(clean_phones[1])
#print(clean_phones[2])
#print(clean_phones[3])

#print("Uzunliklar:")
#print(len(clean_phones[0]))
#print(len(clean_phones[1]))
#print(len(clean_phones[2]))
#print(len(clean_phones[3]))
#print(len(Nurmuhammad)) 

##---------------------------------##
#emails = [
#    "ali@gmail.com",
#    "madina@yahoo.com",
#    "sardor@gmail.com",
#   "aziza@mail.ru",
#   "jasur@gmail.com"
#]
#print("Faqat gmail.com ishlatadiganlar:")
#print(emails[0])
#print(emails[2])
#print(emails[4])
#usernames = [
#    emails[0].split("@")[0],
#   emails[1].split("@")[0],
#    emails[2].split("@")[0],
#    emails[3].split("@")[0],
#    emails[4].split("@")[0]
#]
#rint("Usernamelar listi:", usernames)
#print("Eng uzun username:", usernames[1], usernames[2])

##-------------------------------------------------##   

#products = [
 #  "iphone 15",
 #  "samsung s24",
 #   "macbook air",
 #   "redmi note 13",
 #   "airpods pro"
#]
#print(products[0].capitalize())
#print(products[1].capitalize())
#print(products[2].capitalize())
#print(products[3].capitalize())
#print(products[4].capitalize())
#print("'pro' bor mahsulot:")
#print(products[4])
#rint("'iphone' bor mahsulot:")
#rint(products[0])
#rint("Belgilar soni:")
#rint(len(products[0]))
#print(len(products[1]))
#print(len(products[2]))
#print(len(products[3]))
#print(len(products[4]))
#roducts.sort(key=len)
#print("Uzunligi bo'yicha saralangan:", products)

##---------------------------------------##
#text = "python juda qiziqarli dasturlash tili python o'rganish juda oson"
#words = text.split()
#print("So'zlar listi:", words)
#print("Nechta so'z borligi:", len(words))
#print("'python' so'zi necha marta:", words.count("python"))
#print("'juda' so'zi necha marta:", words.count("juda"))
#ords_sorted = sorted(words, key=len)
#print("Eng uzun so'z:", words_sorted[-1])

##--------------------------------------------##
students = [
    "Ali:85",
    "Madina:92",
    "Sardor:67",
    "Aziza:95",
    "Jasur:74"
]

names = [
    students[0].split(":")[0],
    students[1].split(":")[0],
    students[2].split(":")[0],
    students[3].split(":")[0],
    students[4].split(":")[0]
]

#scores = [
 #   int(students[0].split(":")[1]),
  #  int(students[1].split(":")[1]),
 #   int(students[2].split(":")[1]),
 #   int(students[3].split(":")[1]),
 #   int(students[4].split(":")[1])
#]
#print("names =", names)
#print("scores =", scores)
#print("Eng yuqori baho:", max(scores))
#print("Eng past baho:", min(scores))
#print("80 dan yuqori baho olganlar:")
#print(names[0], scores[0])
#print(names[1], scores[1])
#print(names[3], scores[3])
#ortacha = sum(scores) / len(scores)
#print("O'rtacha baho:", ortacha)

##--------------------------------------##

#users = [
  #  "ali:python123",
 #   "madina:admin456",
 #   "sardor:qwerty789",
 #   "aziza:hello123"
#]
#usernames = [
  #  users[0].split(":")[0],
  #  users[1].split(":")[0],
 ##   users[2].split(":")[0],
#    users[3].split(":")[0]
#]
#passwords = [
 #   users[0].split(":")[1],
 #   users[1].split(":")[1],
 #   users[2].split(":")[1],
 #   users[3].split(":")[1]
#]
#print("usernames =", usernames)
#print("passwords =", passwords)
#print("Paroli 8 yoki undan ko'p belgili foydalanuvchilar:")
#print(usernames[0])
#print(usernames[1], usernames[2], usernames[3])
#print("'admin' so'zi bor parol:")
#print(passwords[1])
#passwords_sorted = sorted(passwords, key=len)
#print("Eng uzun parol:", passwords_sorted[-1])

##-----------------------------------------##

#users = [
 #   "ali:python123",
  # # "madina:admin456",
   # "sardor:qwerty789",
   # "aziza:hello123"
#]
#usernames = [
#    users[0].split(":")[0],
#    users[1].split(":")[0],
##    users[2].split(":")[0],
 #   users[3].split(":")[0]
#]
#passwords = [
 #   users[0].split(":")[1],
#   users[1].split(":")[1],
#   users[2].split(":")[1],
#   users[3].split(":")[1]
#]
#print("usernames =", usernames)
#print("passwords =", passwords)
#print("Paroli 8 yoki undan ko'p belgili foydalanuvchilar:")
#print(usernames[0])
#print("'admin' so'zi bor parol:")
#print(passwords[1])
#passwords_sorted = sorted(passwords, key=len)
#print("Eng uzun parol:", passwords_sorted[-1])

##--------------------------------------------##
students = [
    "Ali Valiyev",
    "Madina Karimova",
    "Sardor Toshmatov",
    "Aziza Qodirova",
    "Jasur Abdullayev",
    "Alisher Rustamov",
    "Malika Sobirova"
]

search = input("Ism kiting: ").lower()

found = [s for s in students if search in s.lower()]

print("\nTopilgan talabalar:")
print("\n".join(found) if found else "Bunday student topilmadi.")
