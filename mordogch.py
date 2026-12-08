# Мөрдөгчийн тоглоомын үндсэн файл.
# py mordogch.py командаар ажиллуулна.

from avral import suulchiin_songolt
from hereg import hereg_murduh, sejigten_unshih, songolt_avah


EHLEL = """
Чамд тав дахь хэргийн мөрдлөгийг даалгав. Энэ бол чиний авсан
анхны хүн амины хэрэг.

Хотод холбоотой таван хэрэг гарч, таван хүн амь үрэгджээ.
Цуврал алуурчин өөрийгөө «Бурханы элч» гэж нэрлэдэг.
«Шунал», «Бардамнал», «Ховдоглол», «Тачаал», «Залхуурал» гэсэн үгнүүд хэргийн газраас олдсон.

Хамтрагч Амар өмнөх дөрвөн хэргийн материалыг ширээн дээр өрөөд,
тав дахь хавтасны дээр битүү зурвас тавив.
«Үүнийг хамгийн сүүлчийн хэргийн газраас олсон.»
"""


def ajilluulah():
    sejigtenuud = sejigten_unshih()

    while True:
        print("\n===== МӨРДӨГЧИЙН ТОГЛООМ =====")
        print("1. Start")
        print("0. Exit")
        if songolt_avah("Сонголт > ", ("1", "0")) == "0":
            break

        print(EHLEL)
        heregten = hereg_murduh(sejigtenuud)
        if heregten is None:
            continue

        print(f"\nХэрэгтэн тогтоогдлоо — {heregten}.")
        print(
            "Амар хэрэгтнийг барихаар түрүүлж хөдөллөө.\n"
            "Чи араас нь гарах гэтэл утсанд чинь хоёр зурвас дараалан ирэв."
        )
        suulchiin_songolt()

        print("\n1. Дахин тоглох")
        print("0. Гарах")
        if songolt_avah("Сонголт > ", ("1", "0")) == "0":
            break

    print("\nБаяртай.")


if __name__ == "__main__":
    try:
        ajilluulah()
    except FileNotFoundError:
        raise SystemExit("sejigtnuud.txt олдсонгүй. Тоглоомын бүх файлыг нэг хавтаст байлгаарай.")
    except ValueError:
        raise SystemExit("Сэжигтний мэдээллийн формат зөрсөн байна. Шинэ ZIP-ийн файлуудыг хамтад нь задлаарай.")
    except (EOFError, KeyboardInterrupt):
        print("\nБаяртай.")
