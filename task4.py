import pandas as pd
import plotly.express as px

# Load dataset
data = pd.read_csv("students.csv")

print("----- Dataset Preview -----")
print(data)

# -------------------------------
# Statistical Validation
# -------------------------------

# Mean
mean_marks = data["Marks"].mean()

# Median
median_marks = data["Marks"].median()

# Standard Deviation
std_marks = data["Marks"].std()

# Correlation between Age and Marks
correlation = data["Age"].corr(data["Marks"])

print("\n----- Statistical Analysis -----")
print("Average Marks:", mean_marks)
print("Median Marks:", median_marks)
print("Standard Deviation:", std_marks)
print("Correlation (Age vs Marks):", correlation)

# -------------------------------
# Identify Top Student
# -------------------------------

top_student = data.loc[data["Marks"].idxmax()]

print("\n----- Top Performing Student -----")
print(top_student)

# -------------------------------
# Data Storytelling Insights
# -------------------------------

print("\n----- Data Storytelling Insights -----")

print("1. The student with the highest marks is:", top_student["Name"], 
      "with", top_student["Marks"], "marks.")

print("2. The average marks of the class is:", round(mean_marks,2))

if correlation > 0:
    print("3. There is a positive relationship between Age and Marks.")
elif correlation < 0:
    print("3. There is a negative relationship between Age and Marks.")
else:
    print("3. There is no strong relationship between Age and Marks.")

print("4. Standard deviation of marks is:", round(std_marks,2),
      "which indicates how spread out the marks are.")

# -------------------------------
# Visualizations for Storytelling
# -------------------------------

# Bar Chart
bar_chart = px.bar(data, x="Name", y="Marks",
                   title="Student Marks Comparison")

# Histogram
histogram = px.histogram(data, x="Marks",
                         title="Marks Distribution")

# Scatter Plot
scatter = px.scatter(data, x="Age", y="Marks",
                     title="Age vs Marks Relationship")

# Show charts
bar_chart.show()
histogram.show()
scatter.show()