
import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [92, 85, 80, 75],
    [78, 95, 88, 90],
    [88, 92, 85, 82]
])

subjects = ["Math", "Science", "English", "History"]

average_scores = np.mean(student_scores, axis=0)

print("Average Marks in Each Subject:")
for i in range(len(subjects)):
    print(subjects[i], ":", average_scores[i])

highest_index = np.argmax(average_scores)

print("\nSubject with Highest Average Score:")
print(subjects[highest_index])
print("Highest Average:", average_scores[highest_index])
