def select_orders(codes):
    valid_codes = filter(
        lambda c: (len(c.strip()) == 8
            and c.strip().upper().startswith("ORD-")
            and c.strip()[4:].isdigit()),codes)
    result = []
    for code in valid_codes:
        result.append(code.strip().upper())
    return result
def main():
    print(select_orders([" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]))
    print(select_orders([]))
if __name__ == "__main__":
    main()