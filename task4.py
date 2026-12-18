def make_rating(students):
    return sorted(students, key=lambda item: (-item[1], item[0].lower()))
def main():
    students = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    print(make_rating(students))
    print(students)
    print(make_rating([]))
if __name__ == "__main__":
    main()