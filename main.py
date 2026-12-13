import os

witness = "3:07 a.m. — yes, I saw you eat your sister's labelled tiramisu"
excuse = "standing in my light, whispering 'quality control';"
blame = "at breakfast, the cat takes the fall. Again."
line = f"{witness} {excuse} {blame}"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
