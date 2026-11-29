import json
import os

FAYL = "vazifalar.json"


def yuklash():
    if os.path.exists(FAYL):
        with open(FAYL, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def saqlash(vazifalar):
    with open(FAYL, "w", encoding="utf-8") as f:
        json.dump(vazifalar, f, ensure_ascii=False, indent=2)


def royxat(vazifalar):
    if not vazifalar:
        print("Vazifalar yo'q.")
        return
    for i, v in enumerate(vazifalar, 1):
        belgi = "x" if v["bajarildi"] else " "
        print(f"{i}. [{belgi}] {v['matn']}")


def main():
    vazifalar = yuklash()
    while True:
        print("\n1) Ro'yxat  2) Qo'shish  3) Bajarildi  4) O'chirish  0) Chiqish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            royxat(vazifalar)
        elif tanlov == "2":
            matn = input("Vazifa matni: ").strip()
            if matn:
                vazifalar.append({"matn": matn, "bajarildi": False})
                saqlash(vazifalar)
        elif tanlov in ("3", "4"):
            royxat(vazifalar)
            try:
                n = int(input("Raqamni kiriting: ")) - 1
                if tanlov == "3":
                    vazifalar[n]["bajarildi"] = True
                else:
                    vazifalar.pop(n)
                saqlash(vazifalar)
            except (ValueError, IndexError):
                print("Noto'g'ri raqam.")
        elif tanlov == "0":
            print("Xayr!")
            break
        else:
            print("Noto'g'ri tanlov.")


if __name__ == "__main__":
    main()
