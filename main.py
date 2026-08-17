import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# HR WORKFORCE & EMPLOYEE ANALYTICS SYSTEM
# ============================================================

print("=" * 60)
print("       HR WORKFORCE & EMPLOYEE ANALYTICS SYSTEM")
print("=" * 60)


# ------------------------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------------------------

file_name = "employee_data.csv"

try:
    df = pd.read_csv(file_name)
    print("\nDataset loaded successfully!")
except FileNotFoundError:
    print("\nError: employee_data.csv not found.")
    exit()


# ------------------------------------------------------------
# 2. BASIC DATASET INFORMATION
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("1. DATASET INFORMATION")
print("=" * 60)

print(f"Total Employees : {len(df)}")
print(f"Total Columns   : {len(df.columns)}")

print("\nColumns:")
print(list(df.columns))

print("\nFirst 5 Records:")
print(df.head())


# ------------------------------------------------------------
# 3. DATA CLEANING
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("2. DATA CLEANING")
print("=" * 60)

print("\nMissing Values:")
print(df.isnull().sum())

duplicate_count = df.duplicated().sum()

print(f"\nDuplicate Records: {duplicate_count}")

if duplicate_count > 0:
    df = df.drop_duplicates()
    print("Duplicate records removed.")
else:
    print("No duplicate records found.")


# ------------------------------------------------------------
# 4. NUMPY ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("3. NUMPY ANALYSIS")
print("=" * 60)

salary_array = np.array(df["Salary"])

print(f"Average Salary : ₹{np.mean(salary_array):,.2f}")
print(f"Minimum Salary : ₹{np.min(salary_array):,.2f}")
print(f"Maximum Salary : ₹{np.max(salary_array):,.2f}")
print(f"Salary Std Dev : ₹{np.std(salary_array):,.2f}")


# ------------------------------------------------------------
# 5. DEPARTMENT ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("4. DEPARTMENT ANALYSIS")
print("=" * 60)

department_count = df["Department"].value_counts()

print("\nEmployees by Department:")
print(department_count)

department_salary = df.groupby("Department")["Salary"].mean()

print("\nAverage Salary by Department:")
print(department_salary.round(2))


# ------------------------------------------------------------
# 6. GENDER ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("5. GENDER ANALYSIS")
print("=" * 60)

gender_count = df["Gender"].value_counts()

print("\nEmployees by Gender:")
print(gender_count)

gender_salary = df.groupby("Gender")["Salary"].mean()

print("\nAverage Salary by Gender:")
print(gender_salary.round(2))


# ------------------------------------------------------------
# 7. AGE ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("6. AGE ANALYSIS")
print("=" * 60)

print(f"\nAverage Age: {df['Age'].mean():.2f}")
print(f"Youngest Employee: {df['Age'].min()}")
print(f"Oldest Employee: {df['Age'].max()}")


# ------------------------------------------------------------
# 8. EXPERIENCE ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("7. EXPERIENCE ANALYSIS")
print("=" * 60)

print(f"\nAverage Experience: {df['Experience_Years'].mean():.2f} years")
print(f"Minimum Experience: {df['Experience_Years'].min()} years")
print(f"Maximum Experience: {df['Experience_Years'].max()} years")


# ------------------------------------------------------------
# 9. PERFORMANCE ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("8. PERFORMANCE ANALYSIS")
print("=" * 60)

performance_avg = df["Performance_Rating"].mean()

print(f"\nAverage Performance Rating: {performance_avg:.2f}")

performance_count = df["Performance_Rating"].value_counts().sort_index()

print("\nPerformance Rating Distribution:")
print(performance_count)


# ------------------------------------------------------------
# 10. JOB SATISFACTION ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("9. JOB SATISFACTION ANALYSIS")
print("=" * 60)

satisfaction_avg = df["Job_Satisfaction"].mean()

print(f"\nAverage Job Satisfaction: {satisfaction_avg:.2f}")

satisfaction_count = df["Job_Satisfaction"].value_counts().sort_index()

print("\nJob Satisfaction Distribution:")
print(satisfaction_count)


# ------------------------------------------------------------
# 11. OVERTIME ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("10. OVERTIME ANALYSIS")
print("=" * 60)

overtime_count = df["Overtime"].value_counts()

print("\nOvertime Employees:")
print(overtime_count)


# ------------------------------------------------------------
# 12. ATTRITION ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("11. ATTRITION ANALYSIS")
print("=" * 60)

attrition_count = df["Attrition"].value_counts()

print("\nAttrition Distribution:")
print(attrition_count)

attrition_rate = (
    df["Attrition"].value_counts(normalize=True).get("Yes", 0) * 100
)

print(f"\nEmployee Attrition Rate: {attrition_rate:.2f}%")


# ------------------------------------------------------------
# 13. HIGH-RISK EMPLOYEES
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("12. HIGH-RISK EMPLOYEE ANALYSIS")
print("=" * 60)

high_risk = df[
    (df["Attrition"] == "Yes") |
    (
        (df["Job_Satisfaction"] <= 2) &
        (df["Overtime"] == "Yes")
    )
]

print("\nPotential High-Risk Employees:")
print(
    high_risk[
        [
            "Employee_ID",
            "Name",
            "Department",
            "Job_Role",
            "Salary",
            "Job_Satisfaction",
            "Overtime",
            "Attrition"
        ]
    ].to_string(index=False)
)


# ------------------------------------------------------------
# 14. TOP PERFORMERS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("13. TOP PERFORMERS")
print("=" * 60)

top_performers = df[
    df["Performance_Rating"] == df["Performance_Rating"].max()
]

print(
    top_performers[
        [
            "Employee_ID",
            "Name",
            "Department",
            "Job_Role",
            "Performance_Rating",
            "Salary"
        ]
    ].to_string(index=False)
)


# ------------------------------------------------------------
# 15. HIGHEST PAID EMPLOYEES
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("14. HIGHEST PAID EMPLOYEES")
print("=" * 60)

highest_paid = df.nlargest(5, "Salary")

print(
    highest_paid[
        [
            "Employee_ID",
            "Name",
            "Department",
            "Job_Role",
            "Salary"
        ]
    ].to_string(index=False)
)


# ------------------------------------------------------------
# 16. AVERAGE WORKING HOURS
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("15. WORKING HOURS ANALYSIS")
print("=" * 60)

average_hours = df["Work_Hours_Per_Week"].mean()

print(f"\nAverage Working Hours: {average_hours:.2f} hours/week")

print(
    f"Maximum Working Hours: "
    f"{df['Work_Hours_Per_Week'].max()} hours/week"
)


# ============================================================
# DATA VISUALIZATION
# ============================================================

print("\n" + "=" * 60)
print("16. GENERATING CHARTS")
print("=" * 60)


# ------------------------------------------------------------
# CHART 1: EMPLOYEES BY DEPARTMENT
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

department_count.plot(kind="bar")

plt.title("Employees by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.tight_layout()

plt.savefig("employee_department_chart.png")

plt.close()

print("Created: employee_department_chart.png")


# ------------------------------------------------------------
# CHART 2: SALARY DISTRIBUTION
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.hist(df["Salary"], bins=8)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()

plt.savefig("salary_distribution_chart.png")

plt.close()

print("Created: salary_distribution_chart.png")


# ------------------------------------------------------------
# CHART 3: ATTRITION
# ------------------------------------------------------------

plt.figure(figsize=(6, 6))

attrition_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Employee Attrition")

plt.ylabel("")

plt.tight_layout()

plt.savefig("attrition_chart.png")

plt.close()

print("Created: attrition_chart.png")


# ------------------------------------------------------------
# CHART 4: EMPLOYEE AGE
# ------------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.hist(df["Age"], bins=8)

plt.title("Employee Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Employees")

plt.tight_layout()

plt.savefig("employee_age_chart.png")

plt.close()

print("Created: employee_age_chart.png")


# ------------------------------------------------------------
# 17. SAVE SUMMARY REPORT
# ------------------------------------------------------------

with open("report.txt", "w", encoding="utf-8") as report:

    report.write("HR WORKFORCE & EMPLOYEE ANALYTICS REPORT\n")
    report.write("=" * 60 + "\n\n")

    report.write(f"Total Employees: {len(df)}\n")
    report.write(f"Total Departments: {df['Department'].nunique()}\n")
    report.write(f"Average Age: {df['Age'].mean():.2f}\n")
    report.write(
        f"Average Salary: ₹{df['Salary'].mean():,.2f}\n"
    )
    report.write(
        f"Average Experience: "
        f"{df['Experience_Years'].mean():.2f} years\n"
    )
    report.write(
        f"Average Performance Rating: "
        f"{df['Performance_Rating'].mean():.2f}\n"
    )
    report.write(
        f"Average Job Satisfaction: "
        f"{df['Job_Satisfaction'].mean():.2f}\n"
    )
    report.write(
        f"Average Working Hours: "
        f"{df['Work_Hours_Per_Week'].mean():.2f}\n"
    )
    report.write(
        f"Attrition Rate: {attrition_rate:.2f}%\n"
    )

    report.write("\nEmployees by Department:\n")
    report.write(str(department_count))

    report.write("\n\nAverage Salary by Department:\n")
    report.write(str(department_salary.round(2)))

print("\nCreated: report.txt")


# ------------------------------------------------------------
# PROJECT COMPLETED
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("       ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 60)

print("\nGenerated Files:")
print("1. employee_department_chart.png")
print("2. salary_distribution_chart.png")
print("3. attrition_chart.png")
print("4. employee_age_chart.png")
print("5. report.txt")

print("\nThank you for using HR Workforce & Employee Analytics System!")