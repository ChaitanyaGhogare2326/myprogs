"""FDS practical programs: library and user-defined versions.
Use: import myprogs; myprogs.programs()"""
import os, shutil

STUDENT_CSV = """RollNo,Name,Gender,Hours,Marks,Attendance
1,Amit,M,2,45,70
2,Sneha,F,5,72,85
3,Rahul,M,3,,75
4,Priya,F,6,81,90
5,Kiran,M,4,65,
6,Neha,F,7,88,95
7,Sagar,M,1,35,60
8,Pooja,F,5,70,80
8,Pooja,F,5,70,80
9,Rohit,M,8,95,92
10,Anjali,F,2,50,72
11,Vikas,M,9,99,15
"""

CODE = {}      # library version
MANUAL = {}    # user-defined function version
TITLE = {}

# ============================================================
# A1 : numpy_insert_delete_update
# ============================================================
TITLE['A1'] = 'Insert, delete, update in NumPy array'

CODE['A1'] = r'''
import numpy as np

arr = np.array([10, 20, 30, 40])
print("Original:", arr)

arr = np.insert(arr, 2, 25)
print("After insert:", arr)

arr = np.delete(arr, 1)
print("After delete:", arr)

arr[0] = 100
print("After update:", arr)
'''

MANUAL['A1'] = r'''
def insert(arr, index, value):
    return arr[:index] + [value] + arr[index:]

def delete(arr, index):
    return arr[:index] + arr[index + 1:]

def update(arr, index, value):
    arr[index] = value
    return arr

arr = [10, 20, 30, 40]
print("Original:", arr)
arr = insert(arr, 2, 25)
print("After insert:", arr)
arr = delete(arr, 1)
print("After delete:", arr)
arr = update(arr, 0, 100)
print("After update:", arr)
'''


# ============================================================
# A2 : numpy_1d_2d_operations
# ============================================================
TITLE['A2'] = '1D and 2D arrays with operations'

CODE['A2'] = r'''
import numpy as np

a = np.array([1, 2, 3, 4, 5])
b = np.array([[1, 2, 3], [4, 5, 6]])

for x in [a, b]:
    print("Array:")
    print(x)
    print("Sum:", x.sum())
    print("Mean:", x.mean())
    print("Min:", x.min())
    print("Max:", x.max())
    print("Transpose:")
    print(x.T)
'''

MANUAL['A2'] = r'''
def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def flatten(x):
    if type(x[0]) != list:
        return x
    result = []
    for row in x:
        result = result + row
    return result

def transpose(x):
    if type(x[0]) != list:
        return x
    result = []
    for c in range(len(x[0])):
        row = []
        for r in range(len(x)):
            row.append(x[r][c])
        result.append(row)
    return result

a = [1, 2, 3, 4, 5]
b = [[1, 2, 3], [4, 5, 6]]
for x in [a, b]:
    f = flatten(x)
    print("Array:", x)
    print("Sum:", total(f), "Mean:", mean(f))
    print("Min:", minimum(f), "Max:", maximum(f))
    print("Transpose:", transpose(x))
'''


# ============================================================
# A3 : pandas_read_csv
# ============================================================
TITLE['A3'] = 'Read CSV with Pandas'

CODE['A3'] = r'''
import pandas as pd

df = pd.read_csv("student.csv")
print(df.head())
print(df.tail())
print(df.columns)
print(df.dtypes)
print(df.shape)
'''

MANUAL['A3'] = r'''
def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def show_table(columns, rows):
    for item in [columns] + rows:
        for v in item:
            print(str(round(v, 2) if type(v) == float else v).ljust(12), end="")
        print()

def data_type(columns, rows, i):
    kind = "int"
    for row in rows:
        if type(row[i]) == str:
            return "text"
        if row[i] is None or type(row[i]) == float:
            kind = "float"
    return kind

columns, rows = read_csv("student.csv")
print("Head:")
show_table(columns, rows[:5])
print("Tail:")
show_table(columns, rows[-5:])
print("Columns:", columns)
for i in range(len(columns)):
    print(columns[i], ":", data_type(columns, rows, i))
print("Shape:", (len(rows), len(columns)))
'''


# ============================================================
# A4 : mean_median_mode
# ============================================================
TITLE['A4'] = 'Mean, median, mode'

CODE['A4'] = r'''
import pandas as pd

data = pd.Series([10, 18, 25, 10, 27, 32, 18])
print("Mean:", data.mean())
print("Median:", data.median())
print("Mode:", data.mode().tolist())
'''

MANUAL['A4'] = r'''
def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def median(values):
    a = sort_list(values)
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    return (a[n // 2 - 1] + a[n // 2]) / 2

def mode(values):
    count = {}
    for v in values:
        count[v] = count.get(v, 0) + 1
    high = 0
    for v in count:
        if count[v] > high:
            high = count[v]
    result = []
    for v in count:
        if count[v] == high:
            result.append(v)
    return result

data = [10, 18, 25, 10, 27, 32, 18]
print("Mean:", mean(data))
print("Median:", median(data))
print("Mode:", mode(data))
'''


# ============================================================
# A5 : bar_line_pie_chart
# ============================================================
TITLE['A5'] = 'Bar, line and pie chart'

CODE['A5'] = r'''
import matplotlib.pyplot as plt

products = ["A", "B", "C", "D"]
sales = [100, 250, 300, 200]

plt.bar(products, sales)
plt.title("Bar Chart of Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

plt.plot(products, sales, marker="o")
plt.title("Line Chart of Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

plt.pie(sales, labels=products, autopct="%1.1f%%")
plt.title("Pie Chart of Sales")
plt.show()
'''

MANUAL['A5'] = r'''
import matplotlib.pyplot as plt

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def percent_labels(names, values):
    s = total(values)
    labels = []
    for name, v in zip(names, values):
        labels.append(name + " " + str(round(v * 100 / s, 1)) + "%")
    return labels

products = ["A", "B", "C", "D"]
sales = [100, 250, 300, 200]

plt.bar(products, sales)
plt.title("Bar Chart of Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

plt.plot(products, sales, marker="o")
plt.title("Line Chart of Sales")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()

plt.pie(sales, labels=percent_labels(products, sales))
plt.title("Pie Chart of Sales")
plt.show()
'''


# ============================================================
# A6 : discrete_continuous
# ============================================================
TITLE['A6'] = 'Discrete and continuous attributes'

CODE['A6'] = r'''
import pandas as pd

df = pd.DataFrame({
    "RollNo": [1, 2, 3],
    "Height": [165.5, 170.2, 158.0],
    "Weight": [55.5, 68.0, 49.5],
    "Gender": ["M", "F", "F"],
    "Temperature": [36.5, 37.1, 36.8],
    "Salary": [25000.0, 32000.5, 28000.0],
    "Marks": [78.5, 85.0, 66.5],
    "BloodGroup": ["A", "B", "O"]
})

discrete = []
continuous = []

for col in df.columns:
    if df[col].dtype == float:
        continuous.append(col)
    else:
        discrete.append(col)

print("Discrete:", discrete)
print("Continuous:", continuous)
'''

MANUAL['A6'] = r'''
def is_continuous(values):
    for v in values:
        if type(v) != float:
            return False
    return True

data = {
    "RollNo": [1, 2, 3],
    "Height": [165.5, 170.2, 158.0],
    "Weight": [55.5, 68.0, 49.5],
    "Gender": ["M", "F", "F"],
    "Temperature": [36.5, 37.1, 36.8],
    "Salary": [25000.0, 32000.5, 28000.0],
    "Marks": [78.5, 85.0, 66.5],
    "BloodGroup": ["A", "B", "O"]
}
discrete = []
continuous = []
for name in data:
    if is_continuous(data[name]):
        continuous.append(name)
    else:
        discrete.append(name)
print("Discrete:", discrete)
print("Continuous:", continuous)
'''


# ============================================================
# A7 : normalization_standardization
# ============================================================
TITLE['A7'] = 'Normalization, rescaling, standardization'

CODE['A7'] = r'''
import numpy as np

x = np.array([20, 30, 40, 50, 60])

norm = (x - x.min()) / (x.max() - x.min())
print("Min-Max (0 to 1):", norm)

rescaled = 1 + norm * (10 - 1)
print("Rescaled (1 to 10):", rescaled)

z = (x - x.mean()) / x.std()
print("Z-score:", z)
'''

MANUAL['A7'] = r'''
def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def std(values, sample=False):
    m = mean(values)
    s = 0
    for v in values:
        s = s + (v - m) ** 2
    n = len(values)
    if sample:
        n = n - 1
    return (s / n) ** 0.5

def min_max(values, new_low=0, new_high=1):
    low = minimum(values)
    high = maximum(values)
    result = []
    for v in values:
        result.append(new_low + (v - low) / (high - low) * (new_high - new_low))
    return result

def z_score(values):
    m = mean(values)
    s = std(values)
    result = []
    for v in values:
        result.append(round((v - m) / s, 4))
    return result

x = [20, 30, 40, 50, 60]
print("Min-Max (0 to 1):", min_max(x))
print("Rescaled (1 to 10):", min_max(x, 1, 10))
print("Z-score:", z_score(x))
'''


# ============================================================
# A8 : eda_basic
# ============================================================
TITLE['A8'] = 'EDA on a dataset'

CODE['A8'] = r'''
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")

print(df.isnull().sum())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())

print(df.describe())
print(df.corr(numeric_only=True))
print(df.nunique())
print(df["Gender"].unique())

df.hist()
plt.show()
'''

MANUAL['A8'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def present(values):
    result = []
    for v in values:
        if v is not None:
            result.append(v)
    return result

def fill(columns, rows, name, value):
    i = columns.index(name)
    for row in rows:
        if row[i] is None:
            row[i] = value

def missing_count(columns, rows):
    for i in range(len(columns)):
        count = 0
        for row in rows:
            if row[i] is None:
                count = count + 1
        print(columns[i], ":", count)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def median(values):
    a = sort_list(values)
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    return (a[n // 2 - 1] + a[n // 2]) / 2

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def std(values, sample=False):
    m = mean(values)
    s = 0
    for v in values:
        s = s + (v - m) ** 2
    n = len(values)
    if sample:
        n = n - 1
    return (s / n) ** 0.5

columns, rows = read_csv("student.csv")
print("Missing values:")
missing_count(columns, rows)
fill(columns, rows, "Marks", mean(present(column(columns, rows, "Marks"))))
fill(columns, rows, "Attendance", median(present(column(columns, rows, "Attendance"))))

numeric = ["RollNo", "Hours", "Marks", "Attendance"]
for name in numeric:
    v = column(columns, rows, name)
    print(name, "mean:", round(mean(v), 2), "std:", round(std(v, True), 2),
          "min:", minimum(v), "median:", median(v), "max:", maximum(v))

def correlation(xs, ys):
    x = []
    y = []
    for a, b in zip(xs, ys):
        if a is not None and b is not None:
            x.append(a)
            y.append(b)
    mx = mean(x)
    my = mean(y)
    top = 0
    sx = 0
    sy = 0
    for a, b in zip(x, y):
        top = top + (a - mx) * (b - my)
        sx = sx + (a - mx) ** 2
        sy = sy + (b - my) ** 2
    return top / (sx * sy) ** 0.5

print("Correlation:")
for a in numeric:
    line = a.ljust(12)
    for b in numeric:
        r = correlation(column(columns, rows, a), column(columns, rows, b))
        line = line + str(round(r, 2)).rjust(7)
    print(line)

for name in columns:
    print(name, "unique values:", len(set(column(columns, rows, name))))
print("Genders:", set(column(columns, rows, "Gender")))

for i in range(len(numeric)):
    plt.subplot(2, 2, i + 1)
    plt.hist(column(columns, rows, numeric[i]))
    plt.title(numeric[i])
plt.tight_layout()
plt.show()
'''


# ============================================================
# A9 : histogram_scatter_plot
# ============================================================
TITLE['A9'] = 'Histogram and scatter plot'

CODE['A9'] = r'''
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 45, 50, 65, 70, 78, 88, 95]

plt.hist(marks, bins=5, edgecolor="black", label="Marks")
plt.title("Histogram of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.legend()
plt.show()

plt.scatter(hours, marks, label="Students")
plt.title("Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.legend()
plt.show()
'''

MANUAL['A9'] = r'''
import matplotlib.pyplot as plt

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def histogram(values, bins):
    low = minimum(values)
    width = (maximum(values) - low) / bins
    counts = [0] * bins
    for v in values:
        i = int((v - low) / width)
        if i == bins:
            i = bins - 1
        counts[i] = counts[i] + 1
    starts = []
    for i in range(bins):
        starts.append(low + i * width)
    plt.bar(starts, counts, width=width, align="edge", edgecolor="black")

hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 45, 50, 65, 70, 78, 88, 95]

histogram(marks, 5)
plt.title("Histogram of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

plt.scatter(hours, marks)
plt.title("Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
'''


# ============================================================
# A10 : area_donut_chart
# ============================================================
TITLE['A10'] = 'Area plot and donut chart'

CODE['A10'] = r'''
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [200, 250, 220, 300, 350, 320]

plt.fill_between(months, sales, alpha=0.5)
plt.title("Monthly Sales - Area Plot")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

plt.pie(sales, labels=months, autopct="%1.1f%%",
        pctdistance=0.8, wedgeprops={"width": 0.4})
plt.title("Monthly Sales - Donut Chart")
plt.show()
'''

MANUAL['A10'] = r'''
import matplotlib.pyplot as plt

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def percent_labels(names, values):
    s = total(values)
    labels = []
    for name, v in zip(names, values):
        labels.append(name + " " + str(round(v * 100 / s, 1)) + "%")
    return labels

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [200, 250, 220, 300, 350, 320]

plt.fill_between(months, sales, alpha=0.5)
plt.title("Monthly Sales - Area Plot")
plt.show()

plt.pie(sales, labels=percent_labels(months, sales), wedgeprops={"width": 0.4})
plt.title("Monthly Sales - Donut Chart")
plt.show()
'''


# ============================================================
# A11 : box_plot
# ============================================================
TITLE['A11'] = 'Box plot with interpretation'

CODE['A11'] = r'''
import matplotlib.pyplot as plt

data = [12, 15, 17, 18, 20, 21, 22, 24, 25, 60]

plt.boxplot(data)
plt.title("Box Plot")
plt.ylabel("Values")
plt.show()
'''

MANUAL['A11'] = r'''
import matplotlib.pyplot as plt

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def quantile(values, q):
    a = sort_list(values)
    pos = q * (len(a) - 1)
    low = int(pos)
    high = min(low + 1, len(a) - 1)
    return a[low] + (pos - low) * (a[high] - a[low])

def outliers(values):
    q1 = quantile(values, 0.25)
    q3 = quantile(values, 0.75)
    iqr = q3 - q1
    result = []
    for v in values:
        if v < q1 - 1.5 * iqr or v > q3 + 1.5 * iqr:
            result.append(v)
    return result

data = [12, 15, 17, 18, 20, 21, 22, 24, 25, 60]
print("Q1:", quantile(data, 0.25))
print("Median:", quantile(data, 0.5))
print("Q3:", quantile(data, 0.75))
print("Outliers:", outliers(data))

plt.boxplot(data)
plt.title("Box Plot")
plt.ylabel("Values")
plt.show()
'''


# ============================================================
# A12 : bubble_plot
# ============================================================
TITLE['A12'] = 'Bubble plot'

CODE['A12'] = r'''
import matplotlib.pyplot as plt

hours = [2, 3, 4, 5, 6]
score = [45, 55, 65, 75, 85]
students = [10, 25, 40, 20, 15]

size = [n * 20 for n in students]

plt.scatter(hours, score, s=size, alpha=0.5)
for i in range(len(hours)):
    plt.text(hours[i], score[i], students[i], ha="center")
plt.title("Study Hours vs Score (bubble size = students)")
plt.xlabel("Study Hours")
plt.ylabel("Score")
plt.show()
'''

MANUAL['A12'] = r'''
import matplotlib.pyplot as plt

def bubble_sizes(values, scale):
    sizes = []
    for v in values:
        sizes.append(v * scale)
    return sizes

hours = [2, 3, 4, 5, 6]
score = [45, 55, 65, 75, 85]
students = [10, 25, 40, 20, 15]

plt.scatter(hours, score, s=bubble_sizes(students, 20), alpha=0.5)
for i in range(len(hours)):
    plt.text(hours[i], score[i], students[i], ha="center")
plt.title("Study Hours vs Score (bubble size = students)")
plt.xlabel("Study Hours")
plt.ylabel("Score")
plt.show()
'''


# ============================================================
# A13 : heatmap_exam_scores
# ============================================================
TITLE['A13'] = 'Heat map of exam scores'

CODE['A13'] = r'''
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

np.random.seed(1)
marks = np.random.randint(35, 100, size=(10, 5))

df = pd.DataFrame(marks,
                  columns=["Maths", "Stats", "Python", "DBMS", "FDS"],
                  index=["S" + str(i) for i in range(1, 11)])

sns.heatmap(df, annot=True, fmt="d", cmap="Blues")
plt.title("Exam Scores")
plt.show()
'''

MANUAL['A13'] = r'''
import matplotlib.pyplot as plt

def heatmap(matrix, xnames, ynames, cmap):
    plt.imshow(matrix, cmap=cmap, aspect="auto")
    plt.colorbar()
    plt.xticks(range(len(xnames)), xnames, rotation=45)
    plt.yticks(range(len(ynames)), ynames)
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            plt.text(c, r, round(matrix[r][c], 2), ha="center", va="center")

def random_marks(rows, cols, low, high):
    seed = 1
    table = []
    for r in range(rows):
        row = []
        for c in range(cols):
            seed = (seed * 1103515245 + 12345) % 2147483648
            row.append(low + (seed // 65536) % (high - low))
        table.append(row)
    return table

subjects = ["Maths", "Stats", "Python", "DBMS", "FDS"]
students = []
for i in range(1, 11):
    students.append("S" + str(i))

heatmap(random_marks(10, 5, 35, 100), subjects, students, "Blues")
plt.title("Exam Scores")
plt.show()
'''


# ============================================================
# A14 : dendrogram_plot
# ============================================================
TITLE['A14'] = 'Dendrogram'

CODE['A14'] = r'''
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram

data = [[1, 2], [2, 2], [5, 6], [6, 6], [15, 15]]

link = linkage(data, method="ward")
dendrogram(link, labels=["P1", "P2", "P3", "P4", "P5"])
plt.title("Dendrogram")
plt.xlabel("Points")
plt.ylabel("Distance")
plt.show()
'''

MANUAL['A14'] = r'''
import matplotlib.pyplot as plt

def distance(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5

def centre(points):
    x = 0
    y = 0
    for p in points:
        x = x + p[0]
        y = y + p[1]
    return [x / len(points), y / len(points)]

def ward(a, b):
    n = len(a)
    m = len(b)
    return (2 * n * m / (n + m)) ** 0.5 * distance(centre(a), centre(b))

def dendrogram(data, names):
    groups = []
    for i in range(len(data)):
        groups.append({"points": [data[i]], "x": i, "y": 0, "name": names[i]})
    while len(groups) > 1:
        best = None
        for i in range(len(groups)):
            for k in range(i + 1, len(groups)):
                d = ward(groups[i]["points"], groups[k]["points"])
                if best is None or d < best[0]:
                    best = [d, i, k]
        d = best[0]
        a = groups[best[1]]
        b = groups[best[2]]
        print(a["name"], "+", b["name"], "distance", round(d, 3))
        plt.plot([a["x"], a["x"], b["x"], b["x"]], [a["y"], d, d, b["y"]], color="blue")
        new = {"points": a["points"] + b["points"], "x": (a["x"] + b["x"]) / 2,
               "y": d, "name": a["name"] + "," + b["name"]}
        groups.remove(a)
        groups.remove(b)
        groups.append(new)

data = [[1, 2], [2, 2], [5, 6], [6, 6], [15, 15]]
names = ["P1", "P2", "P3", "P4", "P5"]
dendrogram(data, names)
plt.xticks(range(5), names)
plt.title("Dendrogram")
plt.ylabel("Distance")
plt.show()
'''


# ============================================================
# A15 : venn_diagram
# ============================================================
TITLE['A15'] = 'Venn diagram'

CODE['A15'] = r'''
import matplotlib.pyplot as plt
from matplotlib_venn import venn2

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}

v = venn2([A, B], set_labels=("A", "B"))
v.get_label_by_id("10").set_text(str(A - B))
v.get_label_by_id("11").set_text(str(A & B))
v.get_label_by_id("01").set_text(str(B - A))
plt.title("Venn Diagram")
plt.show()
'''

MANUAL['A15'] = r'''
import matplotlib.pyplot as plt

def difference(a, b):
    result = []
    for x in a:
        if x not in b:
            result.append(x)
    return result

def intersection(a, b):
    result = []
    for x in a:
        if x in b:
            result.append(x)
    return result

A = [1, 2, 3, 4, 5]
B = [4, 5, 6, 7]
parts = [difference(A, B), intersection(A, B), difference(B, A)]
print("A - B:", parts[0])
print("A & B:", parts[1])
print("B - A:", parts[2])

ax = plt.gca()
ax.add_patch(plt.Circle((-0.6, 0), 1.2, color="skyblue", alpha=0.5))
ax.add_patch(plt.Circle((0.6, 0), 1.2, color="lightgreen", alpha=0.5))
for x, part in zip([-1.15, 0, 1.15], parts):
    plt.text(x, 0, str(part)[1:-1], ha="center")
plt.text(-1.2, 1.4, "A")
plt.text(1.2, 1.4, "B")
plt.xlim(-2, 2)
plt.ylim(-1.7, 1.7)
ax.set_aspect("equal")
plt.axis("off")
plt.title("Venn Diagram")
plt.show()
'''


# ============================================================
# A16 : tree_map
# ============================================================
TITLE['A16'] = 'Tree map'

CODE['A16'] = r'''
import matplotlib.pyplot as plt
import squarify

dept = ["HR", "IT", "Sales", "Finance", "Marketing"]
funds = [10, 35, 25, 18, 12]

labels = [d + "\n" + str(f) + " lakh" for d, f in zip(dept, funds)]
colors = ["skyblue", "orange", "lightgreen", "pink", "violet"]

squarify.plot(sizes=funds, label=labels, color=colors)
plt.title("Fund Allocation")
plt.axis("off")
plt.show()
'''

MANUAL['A16'] = r'''
import matplotlib.pyplot as plt

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def tree_map(names, values, colors):
    x = 0
    y = 0
    width = 100
    height = 100
    ax = plt.gca()
    for i in range(len(values)):
        share = values[i] / total(values[i:])
        if i % 2 == 0:
            w = width * share
            h = height
        else:
            w = width
            h = height * share
        ax.add_patch(plt.Rectangle((x, y), w, h, color=colors[i]))
        plt.text(x + w / 2, y + h / 2, names[i] + " " + str(values[i]), ha="center")
        if i % 2 == 0:
            x = x + w
            width = width - w
        else:
            y = y + h
            height = height - h
    plt.xlim(0, 100)
    plt.ylim(0, 100)
    plt.axis("off")

dept = ["HR", "IT", "Sales", "Finance", "Marketing"]
funds = [10, 35, 25, 18, 12]
colors = ["skyblue", "orange", "lightgreen", "pink", "violet"]
tree_map(dept, funds, colors)
plt.title("Fund Allocation (lakh)")
plt.show()
'''


# ============================================================
# A17 : scatter_3d
# ============================================================
TITLE['A17'] = '3D scatter plot'

CODE['A17'] = r'''
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5, 6]
y = [2, 4, 5, 7, 8, 10]
z = [3, 5, 7, 8, 11, 12]

ax = plt.figure().add_subplot(projection="3d")
ax.scatter(x, y, z, color="red")
ax.set_title("3D Scatter Plot")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
plt.show()
'''

MANUAL['A17'] = r'''
import matplotlib.pyplot as plt

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def correlation(xs, ys):
    x = []
    y = []
    for a, b in zip(xs, ys):
        if a is not None and b is not None:
            x.append(a)
            y.append(b)
    mx = mean(x)
    my = mean(y)
    top = 0
    sx = 0
    sy = 0
    for a, b in zip(x, y):
        top = top + (a - mx) * (b - my)
        sx = sx + (a - mx) ** 2
        sy = sy + (b - my) ** 2
    return top / (sx * sy) ** 0.5

x = [1, 2, 3, 4, 5, 6]
y = [2, 4, 5, 7, 8, 10]
z = [3, 5, 7, 8, 11, 12]
print("Correlation X-Y:", round(correlation(x, y), 3))
print("Correlation X-Z:", round(correlation(x, z), 3))

ax = plt.figure().add_subplot(projection="3d")
ax.scatter(x, y, z, color="red")
ax.set_title("3D Scatter Plot")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
plt.show()
'''


# ============================================================
# A18 : missing_duplicates
# ============================================================
TITLE['A18'] = 'Missing values and duplicates'

CODE['A18'] = r'''
import pandas as pd

df = pd.read_csv("student.csv")
print(df)

df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())

print(df)
print(df.isnull().sum())
'''

MANUAL['A18'] = r'''
def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def present(values):
    result = []
    for v in values:
        if v is not None:
            result.append(v)
    return result

def fill(columns, rows, name, value):
    i = columns.index(name)
    for row in rows:
        if row[i] is None:
            row[i] = value

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def median(values):
    a = sort_list(values)
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    return (a[n // 2 - 1] + a[n // 2]) / 2

def drop_duplicates(rows):
    result = []
    for row in rows:
        if row not in result:
            result.append(row)
    return result

def show_table(columns, rows):
    for item in [columns] + rows:
        for v in item:
            print(str(round(v, 2) if type(v) == float else v).ljust(12), end="")
        print()

def missing_count(columns, rows):
    for i in range(len(columns)):
        count = 0
        for row in rows:
            if row[i] is None:
                count = count + 1
        print(columns[i], ":", count)

columns, rows = read_csv("student.csv")
show_table(columns, rows)
rows = drop_duplicates(rows)

fill(columns, rows, "Marks", mean(present(column(columns, rows, "Marks"))))
fill(columns, rows, "Attendance", median(present(column(columns, rows, "Attendance"))))

print("After cleaning:")
show_table(columns, rows)
missing_count(columns, rows)
'''


# ============================================================
# A19 : four_visualizations
# ============================================================
TITLE['A19'] = 'Four visualizations'

CODE['A19'] = r'''
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv").drop_duplicates()

plt.figure(figsize=(10, 8))

plt.subplot(2, 2, 1)
plt.hist(df["Marks"].dropna())
plt.title("Histogram of Marks")

plt.subplot(2, 2, 2)
plt.boxplot(df["Attendance"].dropna())
plt.title("Boxplot of Attendance")

plt.subplot(2, 2, 3)
plt.bar(df["Name"], df["Hours"])
plt.title("Study Hours")
plt.xticks(rotation=90)

plt.subplot(2, 2, 4)
plt.scatter(df["Hours"], df["Marks"])
plt.title("Hours vs Marks")

plt.tight_layout()
plt.show()
'''

MANUAL['A19'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def present(values):
    result = []
    for v in values:
        if v is not None:
            result.append(v)
    return result

def drop_duplicates(rows):
    result = []
    for row in rows:
        if row not in result:
            result.append(row)
    return result

columns, rows = read_csv("student.csv")
rows = drop_duplicates(rows)
marks = column(columns, rows, "Marks")
hours = column(columns, rows, "Hours")

plt.figure(figsize=(10, 8))
plt.subplot(2, 2, 1)
plt.hist(present(marks))
plt.title("Histogram of Marks")
plt.subplot(2, 2, 2)
plt.boxplot(present(column(columns, rows, "Attendance")))
plt.title("Boxplot of Attendance")
plt.subplot(2, 2, 3)
plt.bar(column(columns, rows, "Name"), hours)
plt.title("Study Hours")
plt.xticks(rotation=90)
plt.subplot(2, 2, 4)
for h, m in zip(hours, marks):
    if m is not None:
        plt.scatter(h, m, color="blue")
plt.title("Hours vs Marks")
plt.tight_layout()
plt.show()
'''


# ============================================================
# A20 : eda_full_report
# ============================================================
TITLE['A20'] = 'Full EDA with report'

CODE['A20'] = r'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# load
df = pd.read_csv("student.csv")
print(df.head())
df.info()

# clean
df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())

# summary
print(df.describe())

# graphs
sns.histplot(df["Marks"])
plt.show()

sns.boxplot(y=df["Attendance"])
plt.show()

sns.scatterplot(x="Hours", y="Marks", data=df)
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()
'''

MANUAL['A20'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def present(values):
    result = []
    for v in values:
        if v is not None:
            result.append(v)
    return result

def fill(columns, rows, name, value):
    i = columns.index(name)
    for row in rows:
        if row[i] is None:
            row[i] = value

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def median(values):
    a = sort_list(values)
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    return (a[n // 2 - 1] + a[n // 2]) / 2

def drop_duplicates(rows):
    result = []
    for row in rows:
        if row not in result:
            result.append(row)
    return result

def show_table(columns, rows):
    for item in [columns] + rows:
        for v in item:
            print(str(round(v, 2) if type(v) == float else v).ljust(12), end="")
        print()

def missing_count(columns, rows):
    for i in range(len(columns)):
        count = 0
        for row in rows:
            if row[i] is None:
                count = count + 1
        print(columns[i], ":", count)

def correlation(xs, ys):
    x = []
    y = []
    for a, b in zip(xs, ys):
        if a is not None and b is not None:
            x.append(a)
            y.append(b)
    mx = mean(x)
    my = mean(y)
    top = 0
    sx = 0
    sy = 0
    for a, b in zip(x, y):
        top = top + (a - mx) * (b - my)
        sx = sx + (a - mx) ** 2
        sy = sy + (b - my) ** 2
    return top / (sx * sy) ** 0.5

def heatmap(matrix, xnames, ynames, cmap):
    plt.imshow(matrix, cmap=cmap, aspect="auto")
    plt.colorbar()
    plt.xticks(range(len(xnames)), xnames, rotation=45)
    plt.yticks(range(len(ynames)), ynames)
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            plt.text(c, r, round(matrix[r][c], 2), ha="center", va="center")

columns, rows = read_csv("student.csv")
show_table(columns, rows[:5])
missing_count(columns, rows)
print("Duplicates:", len(rows) - len(drop_duplicates(rows)))
rows = drop_duplicates(rows)

fill(columns, rows, "Marks", mean(present(column(columns, rows, "Marks"))))
fill(columns, rows, "Attendance", median(present(column(columns, rows, "Attendance"))))

numeric = ["Hours", "Marks", "Attendance"]
for name in numeric:
    v = column(columns, rows, name)
    print(name, "mean:", round(mean(v), 2), "median:", median(v))

hours = column(columns, rows, "Hours")
marks = column(columns, rows, "Marks")
plt.hist(marks)
plt.title("Marks")
plt.show()
plt.boxplot(column(columns, rows, "Attendance"))
plt.title("Attendance")
plt.show()
plt.scatter(hours, marks)
plt.title("Hours vs Marks")
plt.show()

matrix = []
for a in numeric:
    line = []
    for b in numeric:
        line.append(correlation(column(columns, rows, a), column(columns, rows, b)))
    matrix.append(line)
heatmap(matrix, numeric, numeric, "coolwarm")
plt.show()
print("Report: duplicates removed, missing values filled.")
print("Hours-Marks correlation:", round(correlation(hours, marks), 2))
'''


# ============================================================
# B1 : numpy_1d_2d_3d
# ============================================================
TITLE['B1'] = '1D, 2D and 3D arrays'

CODE['B1'] = r'''
import numpy as np

a = np.array([1, 2, 3])
b = np.array([[1, 2], [3, 4]])
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

for x in [a, b, c]:
    print("Dimension:", x.ndim, "Shape:", x.shape)
    print(x)
'''

MANUAL['B1'] = r'''
def shape(x):
    result = []
    while type(x) == list:
        result.append(len(x))
        x = x[0]
    return result

a = [1, 2, 3]
b = [[1, 2], [3, 4]]
c = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
for x in [a, b, c]:
    print("Dimension:", len(shape(x)), "Shape:", shape(x))
    print(x)
'''


# ============================================================
# B2 : mean_median_mode_numpy_pandas
# ============================================================
TITLE['B2'] = 'Mean, median, mode with NumPy and Pandas'

CODE['B2'] = r'''
import numpy as np
import pandas as pd

data = [5, 8, 12, 8, 15, 20, 8]

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Mode:", pd.Series(data).mode()[0])
'''

MANUAL['B2'] = r'''
def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def median(values):
    a = sort_list(values)
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    return (a[n // 2 - 1] + a[n // 2]) / 2

def mode(values):
    count = {}
    for v in values:
        count[v] = count.get(v, 0) + 1
    high = 0
    for v in count:
        if count[v] > high:
            high = count[v]
    result = []
    for v in count:
        if count[v] == high:
            result.append(v)
    return result

data = [5, 8, 12, 8, 15, 20, 8]
print("Mean:", mean(data))
print("Median:", median(data))
print("Mode:", mode(data)[0])
'''


# ============================================================
# B4 : missing_outliers
# ============================================================
TITLE['B4'] = 'Missing values and outliers'

CODE['B4'] = r'''
import pandas as pd

df = pd.read_csv("student.csv")
print("Missing values:")
print(df.isnull().sum())

for col in ["Hours", "Marks", "Attendance"]:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr
    out = df[(df[col] < low) | (df[col] > high)]
    print("Outliers in", col, ":", out[col].tolist())
'''

MANUAL['B4'] = r'''
def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def present(values):
    result = []
    for v in values:
        if v is not None:
            result.append(v)
    return result

def missing_count(columns, rows):
    for i in range(len(columns)):
        count = 0
        for row in rows:
            if row[i] is None:
                count = count + 1
        print(columns[i], ":", count)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def quantile(values, q):
    a = sort_list(values)
    pos = q * (len(a) - 1)
    low = int(pos)
    high = min(low + 1, len(a) - 1)
    return a[low] + (pos - low) * (a[high] - a[low])

def outliers(values):
    q1 = quantile(values, 0.25)
    q3 = quantile(values, 0.75)
    iqr = q3 - q1
    result = []
    for v in values:
        if v < q1 - 1.5 * iqr or v > q3 + 1.5 * iqr:
            result.append(v)
    return result

columns, rows = read_csv("student.csv")
print("Missing values:")
missing_count(columns, rows)
for name in ["Hours", "Marks", "Attendance"]:
    print("Outliers in", name, ":", outliers(present(column(columns, rows, name))))
'''


# ============================================================
# B5 : correlation_heatmap
# ============================================================
TITLE['B5'] = 'Correlation heatmap'

CODE['B5'] = r'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")
corr = df.corr(numeric_only=True)

sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.show()
'''

MANUAL['B5'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def correlation(xs, ys):
    x = []
    y = []
    for a, b in zip(xs, ys):
        if a is not None and b is not None:
            x.append(a)
            y.append(b)
    mx = mean(x)
    my = mean(y)
    top = 0
    sx = 0
    sy = 0
    for a, b in zip(x, y):
        top = top + (a - mx) * (b - my)
        sx = sx + (a - mx) ** 2
        sy = sy + (b - my) ** 2
    return top / (sx * sy) ** 0.5

def heatmap(matrix, xnames, ynames, cmap):
    plt.imshow(matrix, cmap=cmap, aspect="auto")
    plt.colorbar()
    plt.xticks(range(len(xnames)), xnames, rotation=45)
    plt.yticks(range(len(ynames)), ynames)
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            plt.text(c, r, round(matrix[r][c], 2), ha="center", va="center")

columns, rows = read_csv("student.csv")
numeric = ["RollNo", "Hours", "Marks", "Attendance"]
matrix = []
for a in numeric:
    line = []
    for b in numeric:
        line.append(correlation(column(columns, rows, a), column(columns, rows, b)))
    matrix.append(line)
    print(a.ljust(12), [round(r, 2) for r in line])
heatmap(matrix, numeric, numeric, "coolwarm")
plt.title("Correlation Matrix")
plt.show()
'''


# ============================================================
# B6 : box_plot_outliers
# ============================================================
TITLE['B6'] = 'Box plot for spread and outliers'

CODE['B6'] = r'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")

sns.boxplot(data=df[["Marks", "Attendance"]])
plt.title("Spread and Outliers")
plt.show()
'''

MANUAL['B6'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def present(values):
    result = []
    for v in values:
        if v is not None:
            result.append(v)
    return result

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def quantile(values, q):
    a = sort_list(values)
    pos = q * (len(a) - 1)
    low = int(pos)
    high = min(low + 1, len(a) - 1)
    return a[low] + (pos - low) * (a[high] - a[low])

def outliers(values):
    q1 = quantile(values, 0.25)
    q3 = quantile(values, 0.75)
    iqr = q3 - q1
    result = []
    for v in values:
        if v < q1 - 1.5 * iqr or v > q3 + 1.5 * iqr:
            result.append(v)
    return result

columns, rows = read_csv("student.csv")
marks = present(column(columns, rows, "Marks"))
attendance = present(column(columns, rows, "Attendance"))
print("Outliers in Marks:", outliers(marks))
print("Outliers in Attendance:", outliers(attendance))

plt.boxplot([marks, attendance])
plt.xticks([1, 2], ["Marks", "Attendance"])
plt.title("Spread and Outliers")
plt.show()
'''


# ============================================================
# B9 : minmax_zscore
# ============================================================
TITLE['B9'] = 'Min-Max scaling and Z-score'

CODE['B9'] = r'''
import pandas as pd

df = pd.DataFrame({"Marks": [45, 55, 65, 75, 95]})
m = df["Marks"]

df["MinMax"] = (m - m.min()) / (m.max() - m.min())
df["Zscore"] = (m - m.mean()) / m.std()

print(df)
'''

MANUAL['B9'] = r'''
def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def std(values, sample=False):
    m = mean(values)
    s = 0
    for v in values:
        s = s + (v - m) ** 2
    n = len(values)
    if sample:
        n = n - 1
    return (s / n) ** 0.5

marks = [45, 55, 65, 75, 95]
low = minimum(marks)
high = maximum(marks)
m = mean(marks)
s = std(marks, True)
print("Marks   MinMax   Zscore")
for v in marks:
    print(v, "    ", round((v - low) / (high - low), 4), "   ", round((v - m) / s, 4))
'''


# ============================================================
# B10 : filter_group_aggregate
# ============================================================
TITLE['B10'] = 'Filtering, grouping, aggregating'

CODE['B10'] = r'''
import pandas as pd

df = pd.read_csv("student.csv")

print(df[df["Marks"] > 70])
print(df.groupby("Gender")["Marks"].mean())
print(df.groupby("Gender")["Marks"].agg(["count", "min", "max", "sum"]))
'''

MANUAL['B10'] = r'''
def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def show_table(columns, rows):
    for item in [columns] + rows:
        for v in item:
            print(str(round(v, 2) if type(v) == float else v).ljust(12), end="")
        print()

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def filter_rows(columns, rows, name, limit):
    i = columns.index(name)
    result = []
    for row in rows:
        if row[i] is not None and row[i] > limit:
            result.append(row)
    return result

def group_by(columns, rows, group, value):
    g = columns.index(group)
    v = columns.index(value)
    groups = {}
    for row in rows:
        if row[g] not in groups:
            groups[row[g]] = []
        if row[v] is not None:
            groups[row[g]].append(row[v])
    return groups

columns, rows = read_csv("student.csv")
show_table(columns, filter_rows(columns, rows, "Marks", 70))
groups = group_by(columns, rows, "Gender", "Marks")
for g in groups:
    v = groups[g]
    print(g, "count:", len(v), "mean:", round(mean(v), 2), "min:", minimum(v),
          "max:", maximum(v), "sum:", total(v))
'''


# ============================================================
# B11 : impute_mean_median
# ============================================================
TITLE['B11'] = 'Impute with mean and median'

CODE['B11'] = r'''
import pandas as pd

df = pd.read_csv("student.csv")
print(df.isnull().sum())

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())

print(df.isnull().sum())
print(df)
'''

MANUAL['B11'] = r'''
def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def present(values):
    result = []
    for v in values:
        if v is not None:
            result.append(v)
    return result

def fill(columns, rows, name, value):
    i = columns.index(name)
    for row in rows:
        if row[i] is None:
            row[i] = value

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def median(values):
    a = sort_list(values)
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    return (a[n // 2 - 1] + a[n // 2]) / 2

def show_table(columns, rows):
    for item in [columns] + rows:
        for v in item:
            print(str(round(v, 2) if type(v) == float else v).ljust(12), end="")
        print()

def missing_count(columns, rows):
    for i in range(len(columns)):
        count = 0
        for row in rows:
            if row[i] is None:
                count = count + 1
        print(columns[i], ":", count)

columns, rows = read_csv("student.csv")
print("Before:")
missing_count(columns, rows)

fill(columns, rows, "Marks", mean(present(column(columns, rows, "Marks"))))
fill(columns, rows, "Attendance", median(present(column(columns, rows, "Attendance"))))

print("After:")
missing_count(columns, rows)
show_table(columns, rows)
'''


# ============================================================
# B12 : donut_chart_categorical
# ============================================================
TITLE['B12'] = 'Donut chart of categorical data'

CODE['B12'] = r'''
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv").drop_duplicates()
count = df["Gender"].value_counts()

plt.pie(count, labels=count.index, autopct="%1.1f%%",
        wedgeprops={"width": 0.4})
plt.title("Gender Proportion")
plt.show()
'''

MANUAL['B12'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def drop_duplicates(rows):
    result = []
    for row in rows:
        if row not in result:
            result.append(row)
    return result

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def percent_labels(names, values):
    s = total(values)
    labels = []
    for name, v in zip(names, values):
        labels.append(name + " " + str(round(v * 100 / s, 1)) + "%")
    return labels

def value_counts(values):
    count = {}
    for v in values:
        count[v] = count.get(v, 0) + 1
    return count

columns, rows = read_csv("student.csv")
count = value_counts(column(columns, drop_duplicates(rows), "Gender"))
print(count)
names = list(count.keys())
values = list(count.values())
plt.pie(values, labels=percent_labels(names, values), wedgeprops={"width": 0.4})
plt.title("Gender Proportion")
plt.show()
'''


# ============================================================
# B13 : skewness
# ============================================================
TITLE['B13'] = 'Skewness'

CODE['B13'] = r'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.Series([20, 22, 23, 25, 25, 26, 28, 30, 45, 70])
print("Skewness:", data.skew())

sns.histplot(data, kde=True)
plt.title("Skewness")
plt.show()
'''

MANUAL['B13'] = r'''
import matplotlib.pyplot as plt

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def std(values, sample=False):
    m = mean(values)
    s = 0
    for v in values:
        s = s + (v - m) ** 2
    n = len(values)
    if sample:
        n = n - 1
    return (s / n) ** 0.5

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def histogram(values, bins):
    low = minimum(values)
    width = (maximum(values) - low) / bins
    counts = [0] * bins
    for v in values:
        i = int((v - low) / width)
        if i == bins:
            i = bins - 1
        counts[i] = counts[i] + 1
    starts = []
    for i in range(bins):
        starts.append(low + i * width)
    plt.bar(starts, counts, width=width, align="edge", edgecolor="black")

def skewness(values):
    m = mean(values)
    s = std(values, True)
    n = len(values)
    t = 0
    for v in values:
        t = t + ((v - m) / s) ** 3
    return t * n / ((n - 1) * (n - 2))

data = [20, 22, 23, 25, 25, 26, 28, 30, 45, 70]
k = skewness(data)
print("Skewness:", k)
if k > 0:
    print("Positively skewed: long tail on the right")
else:
    print("Negatively skewed: long tail on the left")
histogram(data, 8)
plt.title("Skewness")
plt.show()
'''


# ============================================================
# B14 : heatmap_missing_values
# ============================================================
TITLE['B14'] = 'Heatmap of missing values'

CODE['B14'] = r'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")

sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Values")
plt.show()
'''

MANUAL['B14'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def missing_matrix(rows):
    matrix = []
    for row in rows:
        line = []
        for v in row:
            if v is None:
                line.append(1)
            else:
                line.append(0)
        matrix.append(line)
    return matrix

columns, rows = read_csv("student.csv")
plt.imshow(missing_matrix(rows), aspect="auto")
plt.xticks(range(len(columns)), columns)
plt.title("Missing Values (yellow = missing)")
plt.show()
'''


# ============================================================
# B15 : eda_kaggle
# ============================================================
TITLE['B15'] = 'Full analysis on a Kaggle dataset'

CODE['B15'] = r'''
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("StudentsPerformance.csv")
print(df.head())
print(df.shape)
df.info()
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()
print(df.describe())
print(df.groupby("gender")["math score"].mean())

sns.histplot(df["math score"], kde=True)
plt.show()

sns.boxplot(data=df[["math score", "reading score", "writing score"]])
plt.show()

sns.countplot(x="gender", data=df)
plt.show()

sns.scatterplot(x="reading score", y="writing score", data=df)
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()
'''

MANUAL['B15'] = r'''
import matplotlib.pyplot as plt

def to_value(text):
    if text == "":
        return None
    try:
        number = float(text)
    except ValueError:
        return text
    if number == int(number):
        return int(number)
    return number

def read_csv(filename):
    file = open(filename)
    lines = file.read().splitlines()
    file.close()
    columns = []
    for name in lines[0].split(","):
        columns.append(name.strip('"'))
    rows = []
    for line in lines[1:]:
        row = []
        for text in line.split(","):
            row.append(to_value(text.strip('"')))
        rows.append(row)
    return columns, rows

def column(columns, rows, name):
    i = columns.index(name)
    values = []
    for row in rows:
        values.append(row[i])
    return values

def drop_duplicates(rows):
    result = []
    for row in rows:
        if row not in result:
            result.append(row)
    return result

def show_table(columns, rows):
    for item in [columns] + rows:
        for v in item:
            print(str(round(v, 2) if type(v) == float else v).ljust(12), end="")
        print()

def missing_count(columns, rows):
    for i in range(len(columns)):
        count = 0
        for row in rows:
            if row[i] is None:
                count = count + 1
        print(columns[i], ":", count)

def sort_list(values):
    a = list(values)
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def median(values):
    a = sort_list(values)
    n = len(a)
    if n % 2 == 1:
        return a[n // 2]
    return (a[n // 2 - 1] + a[n // 2]) / 2

def minimum(values):
    m = values[0]
    for v in values:
        if v < m:
            m = v
    return m

def maximum(values):
    m = values[0]
    for v in values:
        if v > m:
            m = v
    return m

def total(values):
    s = 0
    for v in values:
        s = s + v
    return s

def mean(values):
    return total(values) / len(values)

def correlation(xs, ys):
    x = []
    y = []
    for a, b in zip(xs, ys):
        if a is not None and b is not None:
            x.append(a)
            y.append(b)
    mx = mean(x)
    my = mean(y)
    top = 0
    sx = 0
    sy = 0
    for a, b in zip(x, y):
        top = top + (a - mx) * (b - my)
        sx = sx + (a - mx) ** 2
        sy = sy + (b - my) ** 2
    return top / (sx * sy) ** 0.5

def std(values, sample=False):
    m = mean(values)
    s = 0
    for v in values:
        s = s + (v - m) ** 2
    n = len(values)
    if sample:
        n = n - 1
    return (s / n) ** 0.5

def heatmap(matrix, xnames, ynames, cmap):
    plt.imshow(matrix, cmap=cmap, aspect="auto")
    plt.colorbar()
    plt.xticks(range(len(xnames)), xnames, rotation=45)
    plt.yticks(range(len(ynames)), ynames)
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            plt.text(c, r, round(matrix[r][c], 2), ha="center", va="center")

columns, rows = read_csv("StudentsPerformance.csv")
show_table(columns, rows[:5])
print("Shape:", (len(rows), len(columns)))
missing_count(columns, rows)
print("Duplicates:", len(rows) - len(drop_duplicates(rows)))
rows = drop_duplicates(rows)

numeric = ["math score", "reading score", "writing score"]
scores = []
for name in numeric:
    v = column(columns, rows, name)
    scores.append(v)
    print(name, "mean:", round(mean(v), 2), "std:", round(std(v, True), 2),
          "min:", minimum(v), "median:", median(v), "max:", maximum(v))

genders = column(columns, rows, "gender")
for g in sort_list(set(genders)):
    v = []
    for gender, score in zip(genders, scores[0]):
        if gender == g:
            v.append(score)
    print(g, "mean math score:", round(mean(v), 2))
    plt.bar(g, len(v))
plt.title("Gender Count")
plt.show()

plt.hist(scores[0])
plt.title("Math Score")
plt.show()
plt.boxplot(scores)
plt.xticks([1, 2, 3], numeric)
plt.show()
plt.scatter(scores[1], scores[2])
plt.title("Reading vs Writing")
plt.show()

matrix = []
for a in scores:
    line = []
    for b in scores:
        line.append(correlation(a, b))
    matrix.append(line)
heatmap(matrix, numeric, numeric, "viridis")
plt.show()
'''


NAMES = {'A1': 'numpy_insert_delete_update', 'A2': 'numpy_1d_2d_operations', 'A3': 'pandas_read_csv', 'A4': 'mean_median_mode', 'A5': 'bar_line_pie_chart', 'A6': 'discrete_continuous', 'A7': 'normalization_standardization', 'A8': 'eda_basic', 'A9': 'histogram_scatter_plot', 'A10': 'area_donut_chart', 'A11': 'box_plot', 'A12': 'bubble_plot', 'A13': 'heatmap_exam_scores', 'A14': 'dendrogram_plot', 'A15': 'venn_diagram', 'A16': 'tree_map', 'A17': 'scatter_3d', 'A18': 'missing_duplicates', 'A19': 'four_visualizations', 'A20': 'eda_full_report', 'B1': 'numpy_1d_2d_3d', 'B2': 'mean_median_mode_numpy_pandas', 'B4': 'missing_outliers', 'B5': 'correlation_heatmap', 'B6': 'box_plot_outliers', 'B9': 'minmax_zscore', 'B10': 'filter_group_aggregate', 'B11': 'impute_mean_median', 'B12': 'donut_chart_categorical', 'B13': 'skewness', 'B14': 'heatmap_missing_values', 'B15': 'eda_kaggle'}
SAME = {'B3': 'A6', 'B7': 'A17', 'B8': 'A15', 'B16': 'B12', 'B17': 'B1', 'B18': 'B2', 'B19': 'A6', 'B20': 'B4'}

def _files():
    if not os.path.exists("student.csv"):
        with open("student.csv", "w") as f:
            f.write(STUDENT_CSV)
    saved = os.path.join(os.path.dirname(os.path.abspath(__file__)), "StudentsPerformance.csv")
    if os.path.exists(saved) and not os.path.exists("StudentsPerformance.csv"):
        shutil.copy(saved, "StudentsPerformance.csv")


def _key(name):
    k = name.upper()
    k = SAME.get(k, k)
    if k in CODE:
        return k
    for k, n in NAMES.items():
        if n == name:
            return k
    raise ValueError("Not found: " + name + ". Run myprogs.programs()")


def programs():
    """List every program."""
    for k, n in NAMES.items():
        print(f"{k:<4} {n:<32} {TITLE[k]}")
    print("Repeated:", ", ".join(f"{a}={b}" for a, b in SAME.items()))
    print('Add manual=True for user-defined functions: show("A4", manual=True)')


def _code(name, manual):
    source = MANUAL if manual else CODE
    return source[_key(name)].strip()


def show(name, manual=False):
    """Print the code. Example: show("A4") or show("A4", manual=True)."""
    print(_code(name, manual))


def load(name, manual=False):
    """Put the code in a new Jupyter cell so you can edit it."""
    _files()
    get_ipython().set_next_input(_code(name, manual))


def run(name, manual=False):
    _files()
    exec(_code(name, manual), {"__name__": "__main__"})

def numpy_insert_delete_update(manual=False):
    run('A1', manual)


def numpy_1d_2d_operations(manual=False):
    run('A2', manual)


def pandas_read_csv(manual=False):
    run('A3', manual)


def mean_median_mode(manual=False):
    run('A4', manual)


def bar_line_pie_chart(manual=False):
    run('A5', manual)


def discrete_continuous(manual=False):
    run('A6', manual)


def normalization_standardization(manual=False):
    run('A7', manual)


def eda_basic(manual=False):
    run('A8', manual)


def histogram_scatter_plot(manual=False):
    run('A9', manual)


def area_donut_chart(manual=False):
    run('A10', manual)


def box_plot(manual=False):
    run('A11', manual)


def bubble_plot(manual=False):
    run('A12', manual)


def heatmap_exam_scores(manual=False):
    run('A13', manual)


def dendrogram_plot(manual=False):
    run('A14', manual)


def venn_diagram(manual=False):
    run('A15', manual)


def tree_map(manual=False):
    run('A16', manual)


def scatter_3d(manual=False):
    run('A17', manual)


def missing_duplicates(manual=False):
    run('A18', manual)


def four_visualizations(manual=False):
    run('A19', manual)


def eda_full_report(manual=False):
    run('A20', manual)


def numpy_1d_2d_3d(manual=False):
    run('B1', manual)


def mean_median_mode_numpy_pandas(manual=False):
    run('B2', manual)


def missing_outliers(manual=False):
    run('B4', manual)


def correlation_heatmap(manual=False):
    run('B5', manual)


def box_plot_outliers(manual=False):
    run('B6', manual)


def minmax_zscore(manual=False):
    run('B9', manual)


def filter_group_aggregate(manual=False):
    run('B10', manual)


def impute_mean_median(manual=False):
    run('B11', manual)


def donut_chart_categorical(manual=False):
    run('B12', manual)


def skewness(manual=False):
    run('B13', manual)


def heatmap_missing_values(manual=False):
    run('B14', manual)


def eda_kaggle(manual=False):
    run('B15', manual)


_files()
