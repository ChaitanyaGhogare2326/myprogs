"""Python Programs A1-A13

python myprogs_pg.py               list all titles
python myprogs_pg.py A2            show the code of A2
python myprogs_pg.py extract A2    save it as extracted/A2.py
python myprogs_pg.py extract all   save every program
"""
import os
import sys

TITLE = {}
CODE = {}


# ==================================================
# A1 : student_performance_report
# ==================================================
TITLE['A1'] = 'Student performance report with grade, rank and CSV export'

CODE['A1'] = r'''
import pandas as pd
def main():
    students = []
    n = int(input("Enter number of students: "))
    for i in range(n):
        print("\nEnter student details")
        name = input("Enter name: ")
        roll = int(input("Enter roll number: "))
        m1 = float(input("Enter marks of subject 1: "))
        m2 = float(input("Enter marks of subject 2: "))
        m3 = float(input("Enter marks of subject 3: "))
        if not (0 <= m1 <= 100 and 0 <= m2 <= 100 and 0 <= m3 <= 100):
            print("Invalid marks! Enter marks between 0 and 100.")
            continue
        total = m1 + m2 + m3
        percentage = total / 3
        if percentage >= 75:
            grade = "A"
        elif percentage >= 60:
            grade = "B"
        elif percentage >= 40:
            grade = "C"
        else:
            grade = "Fail"
        student = {
            "Name": name,
            "Roll No": roll,
            "Total": total,
            "Percentage": percentage,
            "Grade": grade
        }
        students.append(student)
    students.sort(key=lambda x: x["Percentage"], reverse=True)
    print("\nStudent Performance Report")
    for i in range(len(students)):
        students[i]["Rank"] = i + 1
        print(students[i])
    df = pd.DataFrame(students)
    df.to_csv("student_report.csv", index=False)
    print("\nCSV file created successfully!")

if __name__ == "__main__":
    main()
'''


# ==================================================
# A2 : log_file_analyzer
# ==================================================
TITLE['A2'] = 'Count errors and warnings in a log file and write a report'

CODE['A2'] = r'''
def main():
    # Create sample log file

    with open("app.log","w") as f:
        f.write("INFO Application started\n")
        f.write("ERROR Database failed\n")
        f.write("WARNING Low memory\n")
        f.write("ERROR Database failed\n")

    errors = 0
    warnings = 0
    error_list = {}

    try:
        with open("app.log","r") as f:
            for line in f:
                if "ERROR" in line:
                    errors += 1
                    error_list[line.strip()] = error_list.get(line.strip(),0) + 1
                elif "WARNING" in line:
                    warnings += 1

        print("Total errors: ", errors)
        print("Total warnings: ", warnings)
        print("Frequent errors: ")
        for error, count in error_list.items():
            print(error, ":", count)
        with open("report.txt","w") as f:
            f.write("Errors: " + str(errors) + "\n")
            f.write("Warnings: " + str(warnings))
        print("Report created successfully ")

    except FileNotFoundError:
        print("File not found")

if __name__=="__main__":
    main()
'''


# ==================================================
# A3 : bank_transaction_check
# ==================================================
TITLE['A3'] = 'Account summary and suspicious bank transactions'

CODE['A3'] = r'''
def main():
    transactions = [
        {"account" : 101, "amount" : 500},
        {"account" : 102, "amount" : 12000},
        {"account" : 101, "amount" : 2000},
        {"account" : 103, "amount" : 25000},
    ]
    summary = {}
    risk = 0
    for t in transactions:
        account = t["account"]
        amount = t["amount"]
        summary[account] = summary.get(account, 0) + amount
        if amount > 10000:
            print("Suspicious Transaction: ",t)
            risk += 1
    print("\nAccount Summary")
    for account, total in summary.items():
        print("Account: ", account, "Total: ", total)

    print("\nRisk score: ", risk)

if __name__=="__main__":
    main()
'''


# ==================================================
# A4 : prime_iterative_recursive
# ==================================================
TITLE['A4'] = 'Prime number check using iteration and recursion with timing'

CODE['A4'] = r'''
import time

def prime_iterative(n):
    for i in range(2, n):
        if n % i == 0:
            return False
    return n > 1

def prime_recursive(n, i=2):
    if n < 2:
        return False
    if i * i > n:
        return True
    if n % i == 0:
        return False
    return prime_recursive(n, i + 1)

def main():
    n = int(input("Enter a number: "))
    start = time.time()
    print("Iterative:", prime_iterative(n))
    print("Iterative Time:", time.time() - start)

    start = time.time()
    print("Recursive:", prime_recursive(n))
    print("Recursive Time:", time.time() - start)

if __name__ == "__main__":
    main()
'''


# ==================================================
# A5 : statistics_functions
# ==================================================
TITLE['A5'] = 'Mean, median, variance and standard deviation using functions'

CODE['A5'] = r'''
import statistics

def mean(data):
    """Calculate mean"""
    return statistics.mean(data)

def median(data):
    """Calculate median"""
    return statistics.median(data)

def variance(data):
    """Calculate variance"""
    return statistics.variance(data)

def standard_deviation(data):
    """Calculate standard deviation"""
    return statistics.stdev(data)

def main():
    data = [10, 20, 30, 40, 50]

    if len(data) == 0:
        print("Dataset is empty")
    elif len(data) < 2:
        print("Enter at least two values")
    else:
        print("Mean:", mean(data))
        print("Median:", median(data))
        print("Variance:", variance(data))
        print("Standard Deviation:", standard_deviation(data))

if __name__ == "__main__":
    main()
'''


# ==================================================
# A6 : map_filter_sorted_lambda
# ==================================================
TITLE['A6'] = 'Process marks using map, filter, sorted and lambda'

CODE['A6'] = r'''
def main():
    marks = [45,80,65,90,35,75]

    #Using map()
    updated = list(map(lambda x: x + 5, marks))
    print("Updated marks: ", updated)

    #Using filter
    passed = list(filter(lambda x: x >= 40, updated))
    print("Passed marks: ", passed)

    #Using sorted
    ranking = sorted(updated, reverse = True)
    print("Ranking: ", ranking)

    #Named function
    def square(x):
        return x * x

    print("Square", square(5))

if __name__=="__main__":
    main()
'''


# ==================================================
# A7 : inventory_billing
# ==================================================
TITLE['A7'] = 'Inventory billing with discount and tax'

CODE['A7'] = r'''
def inventory():
    products = {"Pen": 10, "Book": 50}
    return products

def billing(price, quantity):
    total = price * quantity

    if total >= 500:
        discount = total * 0.10
    else:
        discount = 0

    amount = total - discount
    tax = amount * 0.05
    final_bill = amount + tax

    return total, discount, tax, final_bill

def main():
    products = inventory()
    print("Available Products:", products)
    try:
        name = input("Enter product name: ")
        if name not in products:
            print("Product not available")
            return
        quantity = int(input("Enter quantity: "))
        if quantity <= 0:
            print("Invalid quantity")
            return
        total, discount, tax, bill = billing(products[name], quantity)
        print("Total:", total)
        print("Discount:", discount)
        print("Tax:", tax)
        print("Final Bill:", bill)
    except ValueError:
        print("Please enter a valid quantity")

if __name__ == "__main__":
    main()
'''


# ==================================================
# A8 : text_analysis_jaccard
# ==================================================
TITLE['A8'] = 'Word frequency and Jaccard similarity of two texts'

CODE['A8'] = r'''
def main():
    text1 = "python is easy and python is useful"
    text2 = "python is useful for data science"

    words1 = text1.split()
    words2 = text2.split()

    # Word frequency
    frequency = {}

    for word in words1:
        frequency[word] = frequency.get(word, 0) + 1
    print("Word Frequency:", frequency)

    # Remove common words
    common = ["is", "and", "the", "a"]

    set1 = set(words1) - set(common)
    set2 = set(words2) - set(common)

    # Jaccard similarity
    similarity = len(set1 & set2) / len(set1 | set2)

    print("Keywords:", set1)
    print("Jaccard Similarity:", similarity)

    # Character frequency (total characters)
    print("Character Frequency:", len(text1))


if __name__ == "__main__":
    main()
'''


# ==================================================
# A9 : regex_data_extraction
# ==================================================
TITLE['A9'] = 'Extract emails, phone numbers, dates and IDs using regex'

CODE['A9'] = r'''
import re

def main():
    text = """
    Email: abc@gmail.com
    Phone: 9876543210
    Date: 22-11-2026
    ID: 12345
    """

    emails = re.findall(r'\b[\w.-]+@[\w.-]+\.\w+\b', text)
    phones = re.findall(r'\b[6-9]\d{9}\b', text)
    dates = re.findall(r'\b\d{2}-\d{2}-\d{4}\b', text)
    ids = re.findall(r'ID:\s*(\d+)', text)

    print("Emails:", emails)
    print("Phone Numbers:", phones)
    print("Dates:", dates)
    print("IDs:", ids)

    with open("cleaned_data.txt", "w") as file:
        file.write(str(emails) + "\n")
        file.write(str(phones) + "\n")
        file.write(str(dates) + "\n")
        file.write(str(ids))

    print("Cleaned data saved successfully!")


if __name__ == "__main__":
    main()
'''


# ==================================================
# A10 : student_course_inheritance
# ==================================================
TITLE['A10'] = 'Student course enrollment using inheritance'

CODE['A10'] = r'''
class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
    def display(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll)

class Course(Student):
    def __init__(self, name, roll, course):
        super().__init__(name, roll)
        self.course = course
    def display(self):
        super().display()
        print("Course:", self.course)

def main():
    name = input("Enter student name: ")
    roll = int(input("Enter roll number: "))
    course = input("Enter course name: ")
    if roll > 0 and name != "" and course != "":
        s = Course(name, roll, course)
        s.display()
        print("Enrollment Successful")
    else:
        print("Invalid student details!")


if __name__ == "__main__":
    main()
'''


# ==================================================
# A11 : employee_salary_polymorphism
# ==================================================
TITLE['A11'] = 'Employee salary using method overriding'

CODE['A11'] = r'''
class Employee:
    def salary(self):
        return 0

class Permanent(Employee):
    def salary(self):
        return 30000

class Contractual(Employee):
    def salary(self):
        return 20000

class Hourly(Employee):
    def salary(self):
        hours = 100
        rate = 200
        return hours * rate

def main():
    e1 = Permanent()
    e2 = Contractual()
    e3 = Hourly()
    print("Permanent Salary:", e1.salary())
    print("Contractual Salary:", e2.salary())
    print("Hourly Salary:", e3.salary())

if __name__ == "__main__":
    main()
'''


# ==================================================
# A12 : numpy_statistics_matrix_outliers
# ==================================================
TITLE['A12'] = 'NumPy statistics, matrix multiplication and outlier detection'

CODE['A12'] = r'''
import numpy as np

def main():
    a = np.array([10, 20, 30, 40, 100])

    print("Array:", a)
    print("Addition:", a + 5)
    print("Mean:", np.mean(a))
    print("Median:", np.median(a))
    print("Variance:", np.var(a))
    print("Standard Deviation:", np.std(a))

    # Matrix multiplication
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])

    print("Matrix Multiplication:")
    print(np.dot(A, B))

    # Simple outlier detection using IQR
    Q1 = np.percentile(a, 25)
    Q3 = np.percentile(a, 75)
    IQR = Q3 - Q1
    outliers = a[(a < Q1 - 1.5 * IQR) | (a > Q3 + 1.5 * IQR)]
    print("Outliers:", outliers)

if __name__ == "__main__":
    main()
'''


# ==================================================
# A13 : pandas_data_cleaning
# ==================================================
TITLE['A13'] = 'Pandas data cleaning, pivot table and CSV export'

CODE['A13'] = r'''
import pandas as pd
def main():
    # Create datasets
    data1 = {
        "Name": ["Atharva", "Rahul", "Amit"],
        "Marks": [95, 79, None]
    }
    data2 = {
        "Name": ["Priya", "Rahul"],
        "Marks": [80, 70]
    }
    df1 = pd.DataFrame(data1)
    df2 = pd.DataFrame(data2)
    # Combine datasets
    df = pd.concat([df1, df2], ignore_index=True)
    print("Original Data:")
    print(df)
    # Handle missing values
    df["Marks"] = df["Marks"].fillna(0)
    # Remove duplicates
    df = df.drop_duplicates()
    print("\nCleaned Data:")
    print(df)
    # Grouping and aggregation
    print("\nAverage Marks:")
    print(df["Marks"].mean())
    # Pivot table
    df["Result"] = df["Marks"].apply(
        lambda x: "Pass" if x >= 40 else "Fail"
    )
    pivot = pd.pivot_table(
        df,
        values="Marks",
        index="Result",
        aggfunc="mean"
    )
    print("\nPivot Table:")
    print(pivot)
    # Save CSV file
    df.to_csv("cleaned_data.csv", index=False)
    print("\nCleaned File Saved!")
if __name__ == "__main__":
    main()
'''


def extract(key):
    os.makedirs('extracted', exist_ok=True)
    path = os.path.join('extracted', key + '.py')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('# ' + key + ' : ' + TITLE[key] + '\n' + CODE[key])
    print('Saved', path)


if __name__ == '__main__':
    args = [a.upper() for a in sys.argv[1:]]
    if not args:
        for key in TITLE:
            print(key, ':', TITLE[key])
    elif len(args) == 1 and args[0] in CODE:
        print('#', args[0], ':', TITLE[args[0]])
        print(CODE[args[0]])
    elif args == ['EXTRACT', 'ALL']:
        for key in CODE:
            extract(key)
    elif len(args) == 2 and args[0] == 'EXTRACT' and args[1] in CODE:
        extract(args[1])
    else:
        print('Invalid choice')
