import pandas as pd

# load data
data = pd.read_csv("data.csv")

print("Full Data:")
print(data)

# average marks
print("\nAverage Marks:", data["Marks"].mean())

# max marks
print("Max Marks:", data["Marks"].max())

# filter students > 75
print("\nStudents with marks > 75:")
print(data[data["Marks"] > 75])

# group by city
print("\nAverage marks by city:")
print(data.groupby("City")["Marks"].mean())