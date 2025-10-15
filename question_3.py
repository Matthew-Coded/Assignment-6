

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
    
    else:
        return "f"
    
while True:
    how_many = float(input("How many test scores do you want to enter? "))
    if how_many > 0:
        break
    else:
        print("Please enter a valid number.")

scores = []
counter = 1
while counter <= how_many:
    entry = float(input(f"Enter score {counter}: "))
    value = entry
    if 0 <= value <= 100:
        scores.append(value)
        counter += 1
        
    else:
        print("Score must be between 0 and 100")


avg = calculate_average(scores)
letter = get_letter_grade

print("\n=== Grade Report ===")
print(f"Test Scores: {scores}")
print(f"Average Score: {avg:.2f}")
print(f"Letter Grade: {letter}")

