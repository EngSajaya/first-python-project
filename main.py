# Student Grade Analyzer

# قائمة درجات الطلاب
grades = [88, 92, 76, 81, 95, 67, 90]

def print_grades(grades):
    print("درجات الطلاب:")
    for i, g in enumerate(grades, start=1):
        print(f"طالب {i}: {g}")

def get_average(grades):
    return sum(grades) / len(grades)

def get_max_grade(grades):
    return max(grades)

def get_min_grade(grades):
    return min(grades)

def main():
    print("📊 برنامج تحليل درجات الطلاب\n")
    print_grades(grades)
    avg = get_average(grades)
    max_g = get_max_grade(grades)
    min_g = get_min_grade(grades)

    print("\nالنتائج:")
    print(f"- متوسط الدرجات: {avg:.2f}")
    print(f"- أعلى درجة: {max_g}")
    print(f"- أقل درجة: {min_g}")

if __name__ == "__main__":
    main()
