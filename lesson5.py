import numpy as np

# Creating array
arr = np.array([1, 2, 3, 4, 5])
print(arr)
print(type(arr))

# Math on entire array — no loop needed!
print(arr + 10)
print(arr * 2)
print(arr ** 2)

# Useful functions
print(np.sum(arr))
print(np.mean(arr))
print(np.max(arr))
print(np.min(arr))


# 2D array — like a table/matrix
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(matrix)
print(matrix.shape)      # (3, 3) — 3 rows, 3 columns

# Accessing elements
print(matrix[0])         # first row → [1 2 3]
print(matrix[0][1])      # row 0, column 1 → 2
print(matrix[1][2])      # row 1, column 2 → 6

# Math on entire matrix
print(matrix * 2)        # every element multiplied by 2
print(np.sum(matrix))    # sum of everything → 45



import pandas as pd

# Creating a DataFrame — like an Excel table
data = {
    "name": ["Ali", "Ahmed", "Usman"],
    "age": [20, 22, 25],
    "grade": [85, 90, 78]
}

df = pd.DataFrame(data)
print(df)
print("---")

# Accessing data
print(df["name"])        # entire column
print("---")
print(df["age"][0])      # first value in age column
print("---")

# Quick stats
print(df.describe())     # summary of numbers



# Create a CSV file first
data = {
    "name": ["Ali", "Ahmed", "Usman", "Sara", "Ayesha"],
    "age": [20, 22, 25, 21, 23],
    "grade": [85, 90, 78, 92, 88]
}

df = pd.DataFrame(data)

# Save to CSV
df.to_csv("students.csv", index=False)
print("CSV saved!")

# Read it back
df2 = pd.read_csv("students.csv")
print(df2)
print("---")

# Filtering — only students with grade above 85
top_students = df2[df2["grade"] > 85]
print(top_students)
print("---")

# Sorting
sorted_df = df2.sort_values("grade", ascending=False)
print(sorted_df)