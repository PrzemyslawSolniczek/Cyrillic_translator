MAPPING = {
    # trój- i dwuznaki (ważne: najpierw najdłuższe)
    "dż": "дж",
    "dz": "дз",
    "cz": "ч",
    "sz": "ш",
    "rz": "ж",
    "ch": "х",
    # specjalne dla samogłosek + j
    "ja": "я",
    "je": "е",
    "jo": "ё",
    "ju": "ю",
    "ia": "я",
    # "io": "ё",
    # "iu": "ю",

    # pojedyncze litery (małe)
    "a": "а", "ą": "а",
    "b": "б",
    "c": "ц",
    "ć": "ч",
    "d": "д",
    "e": "э",
    "ę": "э",
    "f": "ф",
    "g": "г",
    "h": "х",
    "i": "и",
    "j": "й",
    "k": "к",
    "l": "л",
    "ł": "л",
    "m": "м",
    "n": "н",
    "ń": "нь",
    "o": "о",
    "ó": "у",
    "p": "п",
    "r": "р",
    "s": "с",
    "ś": "сь",
    "t": "т",
    "u": "у",
    "w": "в",
    "y": "ы",
    "z": "з",
    "ź": "зь",
    "ż": "ж",
    "x": "кс",
    "q": "к",
    "v": "в",
    # kilka dodatkowych
    "ć": "ч",
    "ś": "сь",
}

KEYS = sorted(MAPPING.keys(), key=lambda k: -len(k))


def preserve_case(orig: str, mapped: str) -> str:
    if orig.isupper():
        return mapped.upper()
    if orig and orig[0].isupper():
        return mapped.capitalize()
    return mapped


def transliterate(text: str) -> str:
    i = 0
    out = []
    n = len(text)

    while i < n:
        matched = False

        for k in KEYS:
            L = len(k)
            if i + L <= n and text[i:i+L].lower() == k:
                orig = text[i:i+L]
                out.append(preserve_case(orig, MAPPING[k]))
                i += L
                matched = True
                break

        if matched:
            continue

        out.append(text[i])
        i += 1

    return "".join(out)


def save_to_file(original: str, translated: str):
    with open("wynik.txt", "a", encoding="utf-8") as f:
        f.write(f"Oryginał:   {original}\n")
        f.write(f"Cyrylica:   {translated}\n")
        f.write("-" * 40 + "\n")


def main():
    print("Transliterator (łaciński -> cyrylica). Pusta linia kończy program.")
    print("Wynik zapisywany do pliku: wynik.txt\n")

    while True:
        text = input("Wpisz tekst: ")
        if text == "":
            print("Koniec.")
            break

        result = transliterate(text)
        print("->", result)

        save_to_file(text, result)
        print("(Zapisano do pliku wynik.txt)\n")


if __name__ == "__main__":
    main()
