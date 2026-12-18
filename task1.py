def clean_names(text):
    cleaned = text.strip()
    if not cleaned:
        return ""
    words = cleaned.split()
    formatted_words = map(lambda w: w.title(), words)
    return ", ".join(formatted_words)
def main():
    tests = [
        "  аННА   иВАН   МАРИЯ  ",
        "   пЕТР ",
        "     "]
    for test in tests:
        print(repr(clean_names(test)))
if __name__ == "__main__":
    main()