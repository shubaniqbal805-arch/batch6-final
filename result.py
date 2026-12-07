


Name = ("Ali", "Sara", "Usman")
marks = (85 , 62, 35)

def get_grade(marks):
        if marks >= 80:
            return "A"
        elif marks >= 62:
            return "B"
        elif marks >= 35:
            return "C"
        else:
            return "F"
            print("F")


for i in range(len(Name)):
    grade = get_grade(marks[i])
    print(f"{Name[i]} has a grade of {grade} with a score of {marks[i]}")