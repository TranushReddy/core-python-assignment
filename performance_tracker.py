def calculate_averages(students):
    return {name: sum(marks) / len(marks) for name, marks in students.items()}


def top_performer(averages):
    return max(averages, key=averages.get)


students = {
    "Tranush": [85, 78, 92],
    "Prabhas": [88, 79, 95],
    "Mahesh Bob": [70, 75, 80],
}
averages = calculate_averages(students)
print("Average Marks:", averages)
print("Top Performer:", top_performer(averages))
