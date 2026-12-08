# Хэргийн хавтас болон сэжигтнүүдийн мэдээллийг тулгана.

from pathlib import Path


ZURVAS = "Миний бүтээл төгс болоход дахиад 2 дутуу."

# Хавтас бүрд тоглогчийн унших мэдээлэл, тулгах нэг шинж байна.
HAVTASNUUD = {
    "1": {
        "ner": "Шунал",
        "medeelel": (
            "Хэргийн газраас «Шунал» гэсэн нэг үгтэй хуудас олджээ.\n"
            "\nГэрчийн мэдүүлэг\n"
            "«Би гудамжны эсрэг талд зогсож байсан. Хаалгаар гарсан хүний\n"
            "саарал хүрэм гудамжны гэрэлд тод харагдсан.»"
        ),
        "shinj": "hurem",
        "utga": "саарал",
    },
    "2": {
        "ner": "Бардамнал",
        "medeelel": (
            "Амар хоёр дахь хэргийн хавтаснаас үүдэнд авсан зургийг гаргав.\n"
            "«Энгэрийг нь хараарай.» Цааш эргэн зогссон хүний энгэрт\n"
            "гурвалжин тэмдэг харагдана."
        ),
        "shinj": "temdeg",
        "utga": "гурвалжин",
    },
    "3": {
        "ner": "Ховдоглол",
        "medeelel": (
            "Гурав дахь хэргийн бичлэгийг Амар нэг агшинд зогсоов.\n"
            "Хонгилоор өнгөрч буй хүний бугуй тод үлджээ.\n"
            "Түүний цаг цагаан оосортой байлаа."
        ),
        "shinj": "oosor",
        "utga": "цагаан",
    },
    "4": {
        "ner": "Тачаал",
        "medeelel": (
            "Хэргийн газраас «Тачаал» гэж бичсэн хуудастай дугтуй олджээ.\n"
            "Дугтуйн буланд хотын архивын тамга байна.\n"
            "Амар ийм дугтуй авсан хүмүүсийг архивын бүртгэлээс шалгав."
        ),
        "shinj": "dugtui",
        "utga": "авсан",
    },
    "5": {
        "ner": "Залхуурал",
        "medeelel": (
            "Энэ бол битүү зурвас олдсон тав дахь хэрэг.\n"
            "«Дахиад 2 дутуу» гэсэн мөрийн 2 тооны доогуур хоёр зураас татжээ.\n"
            "Амар энэ зуршлыг сэжигтнүүдийн гар бичмэлтэй тулгажээ."
        ),
        "shinj": "zuraas",
        "utga": "хоёр",
    },
}


def songolt_avah(asuult, bolomjit_songoltuud):
    while True:
        songolt = input(asuult).strip()
        if songolt in bolomjit_songoltuud:
            return songolt
        print("Цэсэн дээрх дугааруудаас нэгийг оруулаарай.")


def sejigten_unshih():
    sejigtenuud = {}
    file_sejigten = Path(__file__).with_name("sejigtnuud.txt")

    with file_sejigten.open(encoding="utf-8") as file:
        for mur in file:
            mur = mur.strip()
            if not mur:
                continue
            dugaar, ner, ajil, hurem, temdeg, oosor, dugtui, zuraas = mur.split("|")
            sejigtenuud[dugaar] = {
                "ner": ner,
                "ajil": ajil,
                "hurem": hurem,
                "temdeg": temdeg,
                "oosor": oosor,
                "dugtui": dugtui,
                "zuraas": zuraas,
            }

    return sejigtenuud


def havtastai_taniltsah():
    songoltuud = list(HAVTASNUUD) + ["0"]

    while True:
        print("\n===== ХАВТАСТ ХЭРЭГ =====\n")
        for dugaar, havtas in HAVTASNUUD.items():
            print(f"{dugaar}. {havtas['ner']}")
        print("0. Үндсэн цэс рүү буцах\n")

        songolt = songolt_avah("Хавтасны дугаар > ", songoltuud)
        if songolt == "0":
            return

        havtas = HAVTASNUUD[songolt]
        print(f"\n===== ХЭРЭГ {songolt} — {havtas['ner'].upper()} =====\n")
        print(havtas["medeelel"])
        print("\n0. Хавтасны жагсаалт руу буцах")
        songolt_avah("Сонголт > ", ("0",))


def sejigten_haruulah(sejigtenuud):
    print("\n===== СЭЖИГТНҮҮД =====\n")
    print("Амар зургаан хүний зураг, бүртгэл, гар бичмэлийг цуглуулжээ.\n")
    for dugaar, hun in sejigtenuud.items():
        print(f"{dugaar}. {hun['ner']} — {hun['ajil']}")
        print(f"   Хүрэм — {hun['hurem']}, энгэрийн тэмдэг — {hun['temdeg']}")
        print(f"   Цагны оосор — {hun['oosor']}, архивын дугтуй — {hun['dugtui']}")
        print(f"   Тооны доогуур {hun['zuraas']} зураас татдаг.\n")


def heregten_songoh(sejigtenuud):
    sejigten_haruulah(sejigtenuud)
    print("0. Мөрдлөгийн цэс рүү буцах")
    songoltuud = list(sejigtenuud) + ["0"]
    songolt = songolt_avah("Хэнийг хэрэгтэн гэж нэрлэх вэ? > ", songoltuud)
    if songolt == "0":
        return None

    hun = sejigtenuud[songolt]
    for havtas in HAVTASNUUD.values():
        shinj = havtas["shinj"]
        if hun[shinj] != havtas["utga"]:
            print("\nЭнэ хүний мэдээлэл зөрж байна. Ул мөрийг хавтаснуудаас харж болно.")
            return None
    return hun["ner"]


def hereg_murduh(sejigtenuud):
    while True:
        print("\n===== МӨРДЛӨГ =====\n")
        print("1. Зурвасыг нээх")
        print("2. Хавтаст хэрэгтэй танилцах")
        print("3. Хэрэгтнийг нэрлэх")
        print("0. Эхлэх цэс рүү буцах\n")
        songolt = songolt_avah("Сонголт > ", ("1", "2", "3", "0"))

        if songolt == "1":
            print(f"\n«{ZURVAS}»")
        elif songolt == "2":
            havtastai_taniltsah()
        elif songolt == "3":
            heregten = heregten_songoh(sejigtenuud)
            if heregten is not None:
                return heregten
        else:
            return None
