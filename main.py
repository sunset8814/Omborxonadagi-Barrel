import random

print("🎮 O'yin: Omborxonadagi Barrel 🛢️")
print("5 ta barrel bor, ulardan bittasi xavfli 💥.")
print("1 dan 5 gacha barrel tanla 🔢.")

xavfli = str(random.randint(1, 5))
tanlov = input("Tanloving: ")

if tanlov == xavfli:
    print("💥 BOOM! Bu barrel xavfli edi. O'yin tugadi ☠️.")
elif tanlov == "1":
    print("🛢️ 1-barrel... Xavfsiz 😊.")
elif tanlov == "2":
    print("🛢️ 2-barrel... Xavfsiz 😌.")
elif tanlov == "3":
    print("🛢️ 3-barrel... Xavfsiz 😮‍💨.")
elif tanlov == "4":
    print("🛢️ 4-barrel... Xavfsiz 😎.")
elif tanlov == "5":
    print("🛢️ 5-barrel... Xavfsiz 🍀.")
else:
    print("❗ Noto'g'ri tanlov. 1–5 oralig'idagi sonni kiriting.")
