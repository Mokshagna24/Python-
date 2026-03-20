# Student Grade Calculator

students = [
    ("Priya", 87),
    ("Arjun", 45),
    ("Meena", 92),
    ("Ravi", 61),
    ("Divya", 78),
]


def get_letter_grade(score):

    if score>= 90 :
        return 'A'
    elif score>= 80 and score<90:
        return 'B' 
    elif score>=70 and score<80:
        return 'C'
    elif score>=60 and score<70:
        return 'D'
    else:
        return 'F'
    # A = 90+, B = 80+, C = 60+, D = 50+, F = below 50


def print_report(students):
    print("===== Grade Report =====")

    for name ,score in students:
        grade = get_letter_grade(score)
        print(f"{name:<10} : {score} -> {grade}")
    scores = [score for name,score in students]

    highest_score = max(scores)
    lowest_score  = min(scores)
    average = sum(scores) / len(scores)
    passed =  len([s for s in scores if s>=50])
    
    print(f"\n Highest :{highest_score}")
    print(f" Lowest :  {lowest_score}")
    print(f"Average:{average:.1f}")
    print(f"Passed:{passed} out of {len(students)}")

print_report(students)