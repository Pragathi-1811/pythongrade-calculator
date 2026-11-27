def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    elif marks >= 50:
        return "E"
    else:
        return "Fail"

if __name__ == "__main__":
    marks = int(input("Enter marks: "))
    print("Grade:", calculate_grade(marks))