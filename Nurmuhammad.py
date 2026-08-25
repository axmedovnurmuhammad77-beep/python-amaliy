#fafimport os

#print("Joriy papka:", os.getcwd())

#print("\nIchidagi elementlar:")
#for item in os.listdir():
   # print(item)

##---------------------------##

 #   import os
#
#folder_name = input("Papka nomini kiriting: ")

#if os.path.exists(folder_name):
  #  print("Bu papka allaqachon mavjud.")
#else:
#    os.mkdir(folder_name)
 #   print(f"'{folder_name}' papkasi muvaffaqiyatli yaratildi.")

#import os

#print("--- Amaliy 3 ---")
#print("Joriy papka:", os.getcwd())
#print("\nIchidagi elementlar:")
#for item in os.listdir():
  #  print(item)


#print("\n--- Amaliy 4 ---")
#new_folder = input("Yaratish uchun papka nomini kiriting: ")
#if os.path.exists(new_folder):
 #   print("Bu papka allaqachon mavjud.")
#else:
    #os.mkdir(new_folder)
 #   print(f"'{new_folder}' papkasi muvaffaqiyatli yaratildi.")


#print("\n--- Amaliy 5 ---")
#check_file = input("Tekshirish uchun fayl nomini kiriting: ")
#if os.path.exists(check_file) and os.path.isfile(check_file):
 #   print(f"{check_file} mavjud.")
#lse:
#    print(f"{check_file} mavjud emas.")


#print("\n--- Amaliy 6 ---")
#target_file = "data.txt"
#if os.path.exists(target_file):
 #   print(f"Fayl hajmi: {os.path.getsize(target_file)} bytes")
#else:
 #   print(f"{target_file} fayli topilmadi.")

# --- Amaliy 7: Fayl yoki papka ekanligini aniqlash ---
#print("\n--- Amaliy 7 ---")
#item_name = input("Nom kiriting: ")
#if os.path.isfile(item_name):
 #   print("Bu fayl.")
#elif os.path.isdir(item_name):
 #   print("Bu papka.")
#else:
 #   print("Bunday fayl yoki papka mavjud emas.")

#names = []
#surnames = []


#with open("students.txt", "r") as file:
 #   for line in file:
 #       line = line.strip()
 #       if line:
 #           # Ism va familiyani split() orqali ajratish
#            parts = line.split()
#           names.append(parts[0])
#            surnames.append(parts[1])
#
#print("Names:")
#print(names)

#print("\nSurnames:")
#print(surnames)

#a_names = [name for name in names if name.startswith("A")]
#print("\n'A' bilan boshlanadigan ismlar:")
#print(a_names)


import os

def show_menu():
    print("\n===== FILE MANAGER =====")
    print("1. Papkadagi fayllarni ko'rish")
    print("2. Yangi papka yaratish")
    print("3. Yangi fayl yaratish")
    print("4. Faylni o'qish")
    print("5. Faylga yozish")
    print("6. Faylni o'chirish")
    print("7. Papkani o'chirish")
    print("8. Fayl hajmini ko'rish")
    print("9. Chiqish")

while True:
    show_menu()
    choice = input("\nTanlang: ").strip()

    if choice == "1":
        print("\nPapkadagi elementlar:")
        items = os.listdir()
        if items:
            for item in items:
                print(item)
        else:
            print("Papka bo'sh.")

    elif choice == "2":
        folder_name = input("Papka nomi: ").strip()
        if os.path.exists(folder_name):
            print("Bu nomdagi papka yoki fayl allaqachon mavjud.")
        else:
            os.mkdir(folder_name)
            print("Papka yaratildi.")

    elif choice == "3":
        file_name = input("Fayl nomi: ").strip()
        if os.path.exists(file_name):
            print("Bu nomdagi fayl allaqachon mavjud.")
        else:
            with open(file_name, "w") as f:
                pass
            print("Fayl yaratildi.")

    elif choice == "4":
        file_name = input("Fayl nomi: ").strip()
        if os.path.isfile(file_name):
            print("\nFayl mazmuni:")
            with open(file_name, "r") as f:
                content = f.read()
                print(content if content else "[Fayl bo'sh]")
        else:
            print("Bunday fayl topilmadi.")

    elif choice == "5":
        file_name = input("Fayl nomi: ").strip()
        if os.path.isfile(file_name):
            text = input("Faylga yoziladigan matn: ")
            with open(file_name, "a") as f:
                f.write(text + "\n")
            print("Matn faylga yozildi.")
        else:
            print("Bunday fayl topilmadi.")

    elif choice == "6":
        file_name = input("O'chiriladigan fayl nomi: ").strip()
        if os.path.isfile(file_name):
            os.remove(file_name)
            print("Fayl o'chirildi.")
        else:
            print("Bunday fayl topilmadi.")

    elif choice == "7":
        folder_name = input("O'chiriladigan papka nomi: ").strip()
        if os.path.isdir(folder_name):
            try:
                os.rmdir(folder_name)
                print("Papka o'chirildi.")
            except OSError:
                print("Papka bo'sh emas, uni o'chirib bo'lmadi.")
        else:
            print("Bunday papka topilmadi.")

    elif choice == "8":
   #     file_name = input("Fayl nomi: ").strip()
      #  if os.path.isfile(file_name):
   #         size = os.path.getsize(file_name)
      #      print(f"Fayl hajmi: {size} bytes")
   #     else:
     #       print("Bunday fayl topilmadi.")
#
  #  elif choice == "9":
   #     print("Dastur yakunlandi.")
    #    break

   ## else:
  #      print("Noto'g me'yor tanlandi. Qaytadan urinib ko'ring.")