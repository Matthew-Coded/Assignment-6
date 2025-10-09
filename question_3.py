

def calculate_average(scores):
    average = sum(scores) / len(scores)
    return average

def get_letter_grade(average):
    if average >= 90:
        return "A"
    
    elif average < 90 and average > 79:
        return "B"
    
    elif average < 80 and average > 69:
        return "C"
    
    elif average < 70 and average > 59:
        return "D"