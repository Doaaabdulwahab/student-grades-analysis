import numpy as np
import pandas as pd

# Name: Duaa Abdulwahab
# Major: Information Technology (IT)
# Age: 20
# University: University of Al-Saeeda

grades_array = np.array([
    [98, 95, 96],  # Duaa (Highest Average)
    [85, 88, 90],  # Fatima
    [70, 65, 72],  # Mohammed
    [76, 80, 85]   # Mona
])

student_means = np.mean(grades_array, axis=1)
student_maxs = np.max(grades_array, axis=1)
student_mins = np.min(grades_array, axis=1)

student_names = ["Duaa", "Fatima", "Mohammed", "Mona"]
course_names = ["Programming", "Databases", "Networks"]

df = pd.DataFrame(grades_array, index=student_names, columns=course_names)

df["Average"] = student_means
df["Highest"] = student_maxs
df["Lowest"] = student_mins

print("--- Full Student DataFrame ---")
print(df)
print("\n" + "="*50 + "\n")

top_student = df.loc[df["Average"].idxmax()]
print("--- Student with the Highest Average ---")
print(top_student)
print("\n" + "="*50 + "\n")

high_achievers = df[df["Average"] > 80]
print("--- Students with Average Greater than 80 ---")
print(high_achievers)
print("\n" + "="*50 + "\n")

course_averages = df[course_names].mean()
print("--- Course Averages ---")
print(course_averages)
print("\n" + "="*50 + "\n")

sorted_df = df.sort_values(by="Average", ascending=False)
print("--- Students Sorted by Average (Descending) ---")
print(sorted_df)