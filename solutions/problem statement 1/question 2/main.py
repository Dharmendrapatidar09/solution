
import pandas as pd
import matplotlib.pyplot as plt

from database import (
    create_database,
    insert_students,
    get_students
)


# Step 1: Initialize database
create_database()

# Step 2: Insert random students
insert_students()

# Step 3: Fetch data from database
students = get_students()

# Step 4: Convert data into DataFrame
df = pd.DataFrame(
    students,
    columns=["ID", "Name", "Marks"]
)

print("\nStudent Records:")
print(df)

# Step 5: Calculate average marks
average_marks = df["Marks"].mean()

print("\nAverage Marks:", round(average_marks, 2))

# Step 6: Visualize using bar chart
plt.figure(figsize=(9, 5))

plt.bar(
    df["Name"],
    df["Marks"],
    label="Student Marks"
)

# Show average marks
plt.axhline(
    y=average_marks,
    linestyle="--",
    label=f"Average: {average_marks:.2f}"
)

plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")

plt.legend()
plt.tight_layout()

plt.show()
