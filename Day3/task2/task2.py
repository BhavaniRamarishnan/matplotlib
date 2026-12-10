import pandas as pd

# 1. Create employee.csv and load it with pd.read_csv

df = pd.read_csv("Day3/task2/employee.csv") # AI-Training-week1\task1\employee.csv

#2 head, info, describe
print("head:\n", df.head())
print("\ninfo : ", df.info())
print("\ndescribe : ", df.describe())

#3 select name column and name & salary column
print("\nselect name columns\n" , df["name"])
print("\nselect name and salary columns\n" ,df[["name","salary"]])

#4loc
chennai_emp = df.loc[df["city"] == "Chennai", "name"]
print("chennai employees : ", chennai_emp)

#iloc slice
iloc_slice=df.iloc[0:3, 1:3]
print(iloc_slice)

#5
high_salary = df[df["salary"] > 50000]
it_dept = df[df["department"] == "IT"]
both_filters = df[(df["salary"] > 50000) & (df["department"] == "IT")]

print("Count (salary > 50000):", len(high_salary))
print("Count (department == IT):", len(it_dept))
print("Count (salary > 50000 & IT):", len(both_filters))


#Bonus
import numpy as np

arr= np.arange(24).reshape(2, 3, 4)

for i, slice_0 in enumerate(arr):
  print(f"Slice {i} shape: {slice_0.shape}")
