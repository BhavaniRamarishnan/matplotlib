import csv
import os
import shutil
import timeit

# 1. Create folder structure
os.makedirs("project/data", exist_ok=True)
os.makedirs("project/notebooks", exist_ok=True)
os.makedirs("project/reports", exist_ok=True)

# 2. Create employees.csv
csv_path = "project/data/employees.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "City", "Salary"])
    writer.writerow(["Sai", "Chennai", 25000])
    writer.writerow(["Ram", "Bangalore", 30000])
    writer.writerow(["Arun", "Chennai", 28000])

# 3. Search "chennai" (case-insensitive, similar to grep -i)
with open(csv_path, "r", encoding="utf-8") as f:
    for line in f:
        if "chennai" in line.lower():
            print(line.strip())

# 4. Copy, rename, and remove a sample file
sample_file = "project/data/sample.txt"
copied_file = "project/data/copy.txt"
renamed_file = "project/data/newfile.txt"

with open(sample_file, "w", encoding="utf-8") as f:
    f.write("Python Data Engineering")

shutil.copy(sample_file, copied_file)
os.rename(copied_file, renamed_file)
os.remove(renamed_file)

# 5. List comprehension and for loop
numbers = [1, 2, 3, 4, 5]
print("List comprehension:", [x * 2 for x in numbers])

for x in numbers:
    print("Loop item:", x * 2)

# 6. Compare execution time (list comprehension vs for loop)
lc_time = timeit.timeit("[x * 2 for x in range(1000)]", number=1000)
loop_time = timeit.timeit(
    """
res = []
for x in range(1000):
    res.append(x * 2)
""",
    number=1000,
)
print(f"List comprehension time: {lc_time:.6f}s")
print(f"For loop time: {loop_time:.6f}s")

# 7. Write 4 lines on Notebook vs .py file
notes_text = (
    "1. Jupyter Notebook is great for interactive exploration and markdown notes.\n"
    "2. Notebooks run cell by cell, which can get messy if executed out of order.\n"
    "3. Python (.py) files are suited for clean, modular, and reusable scripts.\n"
    "4. .py files are easier to debug, test, and track cleanly in Git.\n"
)
with open("project/reports/notes.txt", "w", encoding="utf-8") as f:
    f.write(notes_text)

print("Task 1 script completed successfully!")