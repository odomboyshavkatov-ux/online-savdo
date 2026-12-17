# Mahsulotlar ro'yxati (nomi: narxi so'mda)
mahsulotlar = {
    "telefon": 3500000,
    "noutbuk": 7500000,
    "quloqchin": 450000,
    "soat": 1200000
}

savat = {}

def menyu_korsat():
    print("\n--- ONLAYN DO'KON ---")
    for nom, narx in mahsulotlar.items():
        print(f"- {nom.capitalize()}: {narx:,} so'm")
    print("---------------------")

while True:
    menyu_korsat()
    tanlov = input("Sotib olmoqchi bo'lgan mahsulot nomini yozing (yoki chiqish uchun 'stop'): ").lower()
    
    if tanlov == 'stop':
        break
        
    if tanlov in mahsulotlar:
        try:
            soni = int(input(f"Nechta {tanlov} olasiz? "))
            if soni > 0:
                if tanlov in savat:
                    savat[tanlov] += soni
                else:
                    savat[tanlov] = soni
                print(f"{soni} ta {tanlov} savatga qo'shildi!")
            else:
                print("Iltimos, 0 dan katta son kiriting.")
        except ValueError:
            print("Faqat raqam kiriting!")
    else:
        print("Kechirasiz, bunday mahsulot mavjud emas.")

# Chek chiqarish
print("\n--- SIZNING CHEKINGIZ ---")
jami = 0
for nom, soni in savat.items():
    summa = mahsulotlar[nom] * soni
    jami += summa
    print(f"{nom.capitalize()} x {soni} = {summa:,} so'm")
print(f"JAMI TO'LOV: {jami:,} so'm")
print("Xaridingiz uchun rahmat!")