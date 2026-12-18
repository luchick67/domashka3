def parse_item(line):
    code, sep1, rest = line.partition("|")
    if sep1 == "":
        return None

    name, sep2, qty_str = rest.partition("|")
    if sep2 == "" or "|" in qty_str:
        return None

    code = code.strip().upper()
    name = name.strip()
    qty_str = qty_str.strip()

    if code == "" or name == "" or qty_str == "":
        return None

    if not qty_str.isdigit():
        return None

    qty = int(qty_str)
    if qty <= 0:
        return None

    return (code, name, qty)
def main():
    print(parse_item(" bk-12 | Тетрадь | 4 "))
    print(parse_item(" pen-1|Ручка|0"))
    print(parse_item("a-3|Ластик|два"))
    print(parse_item("x-2|Папка"))
if __name__ == "__main__":
    main()