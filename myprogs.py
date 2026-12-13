"""FDS practical programs. Use: import myprogs; myprogs.programs()"""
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

CODE = {}
TITLE = {}

TITLE['A1'] = 'Insert, delete, update in NumPy array'
CODE['A1'] = r'''import numpy as np

arr = np.array([10, 20, 30, 40])
print("Original:", arr)

arr = np.insert(arr, 2, 25)
print("After insert:", arr)

arr = np.delete(arr, 1)
print("After delete:", arr)

arr[0] = 100
print("After update:", arr)
'''

TITLE['A2'] = '1D and 2D arrays with operations'
CODE['A2'] = r'''import numpy as np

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

TITLE['A3'] = 'Read CSV with Pandas'
CODE['A3'] = r'''import pandas as pd

df = pd.read_csv("student.csv")
print(df.head())
print(df.tail())
print(df.columns)
print(df.dtypes)
print(df.shape)
'''

TITLE['A4'] = 'Mean, median, mode'
CODE['A4'] = r'''import pandas as pd

data = pd.Series([10, 18, 25, 10, 27, 32, 18])
print("Mean:", data.mean())
print("Median:", data.median())
print("Mode:", data.mode().tolist())
'''

TITLE['A5'] = 'Bar, line and pie chart'
CODE['A5'] = r'''import matplotlib.pyplot as plt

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

TITLE['A6'] = 'Discrete and continuous attributes'
CODE['A6'] = r'''import pandas as pd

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

TITLE['A7'] = 'Normalization, rescaling, standardization'
CODE['A7'] = r'''import numpy as np

x = np.array([20, 30, 40, 50, 60])

norm = (x - x.min()) / (x.max() - x.min())
print("Min-Max (0 to 1):", norm)

rescaled = 1 + norm * (10 - 1)
print("Rescaled (1 to 10):", rescaled)

z = (x - x.mean()) / x.std()
print("Z-score:", z)
'''

TITLE['A8'] = 'EDA on a dataset'
CODE['A8'] = r'''import pandas as pd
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

TITLE['A9'] = 'Histogram and scatter plot'
CODE['A9'] = r'''import matplotlib.pyplot as plt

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

TITLE['A10'] = 'Area plot and donut chart'
CODE['A10'] = r'''import matplotlib.pyplot as plt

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

TITLE['A11'] = 'Box plot with interpretation'
CODE['A11'] = r'''import matplotlib.pyplot as plt

data = [12, 15, 17, 18, 20, 21, 22, 24, 25, 60]

plt.boxplot(data)
plt.title("Box Plot")
plt.ylabel("Values")
plt.show()
'''

TITLE['A12'] = 'Bubble plot'
CODE['A12'] = r'''import matplotlib.pyplot as plt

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

TITLE['A13'] = 'Heat map of exam scores'
CODE['A13'] = r'''import numpy as np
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

TITLE['A14'] = 'Dendrogram'
CODE['A14'] = r'''import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram

data = [[1, 2], [2, 2], [5, 6], [6, 6], [15, 15]]

link = linkage(data, method="ward")
dendrogram(link, labels=["P1", "P2", "P3", "P4", "P5"])
plt.title("Dendrogram")
plt.xlabel("Points")
plt.ylabel("Distance")
plt.show()
'''

TITLE['A15'] = 'Venn diagram'
CODE['A15'] = r'''import matplotlib.pyplot as plt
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

TITLE['A16'] = 'Tree map'
CODE['A16'] = r'''import matplotlib.pyplot as plt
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

TITLE['A17'] = '3D scatter plot'
CODE['A17'] = r'''import matplotlib.pyplot as plt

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

TITLE['A18'] = 'Missing values and duplicates'
CODE['A18'] = r'''import pandas as pd

df = pd.read_csv("student.csv")
print(df)

df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())

print(df)
print(df.isnull().sum())
'''

TITLE['A19'] = 'Four visualizations'
CODE['A19'] = r'''import pandas as pd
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

TITLE['A20'] = 'Full EDA with report'
CODE['A20'] = r'''import pandas as pd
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

TITLE['B1'] = '1D, 2D and 3D arrays'
CODE['B1'] = r'''import numpy as np

a = np.array([1, 2, 3])
b = np.array([[1, 2], [3, 4]])
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

for x in [a, b, c]:
    print("Dimension:", x.ndim, "Shape:", x.shape)
    print(x)
'''

TITLE['B2'] = 'Mean, median, mode with NumPy and Pandas'
CODE['B2'] = r'''import numpy as np
import pandas as pd

data = [5, 8, 12, 8, 15, 20, 8]

print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Mode:", pd.Series(data).mode()[0])
'''

TITLE['B4'] = 'Missing values and outliers'
CODE['B4'] = r'''import pandas as pd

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

TITLE['B5'] = 'Correlation heatmap'
CODE['B5'] = r'''import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")
corr = df.corr(numeric_only=True)

sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.show()
'''

TITLE['B6'] = 'Box plot for spread and outliers'
CODE['B6'] = r'''import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")

sns.boxplot(data=df[["Marks", "Attendance"]])
plt.title("Spread and Outliers")
plt.show()
'''

TITLE['B9'] = 'Min-Max scaling and Z-score'
CODE['B9'] = r'''import pandas as pd

df = pd.DataFrame({"Marks": [45, 55, 65, 75, 95]})
m = df["Marks"]

df["MinMax"] = (m - m.min()) / (m.max() - m.min())
df["Zscore"] = (m - m.mean()) / m.std()

print(df)
'''

TITLE['B10'] = 'Filtering, grouping, aggregating'
CODE['B10'] = r'''import pandas as pd

df = pd.read_csv("student.csv")

print(df[df["Marks"] > 70])
print(df.groupby("Gender")["Marks"].mean())
print(df.groupby("Gender")["Marks"].agg(["count", "min", "max", "sum"]))
'''

TITLE['B11'] = 'Impute with mean and median'
CODE['B11'] = r'''import pandas as pd

df = pd.read_csv("student.csv")
print(df.isnull().sum())

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())

print(df.isnull().sum())
print(df)
'''

TITLE['B12'] = 'Donut chart of categorical data'
CODE['B12'] = r'''import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv").drop_duplicates()
count = df["Gender"].value_counts()

plt.pie(count, labels=count.index, autopct="%1.1f%%",
        wedgeprops={"width": 0.4})
plt.title("Gender Proportion")
plt.show()
'''

TITLE['B13'] = 'Skewness'
CODE['B13'] = r'''import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.Series([20, 22, 23, 25, 25, 26, 28, 30, 45, 70])
print("Skewness:", data.skew())

sns.histplot(data, kde=True)
plt.title("Skewness")
plt.show()
'''

TITLE['B14'] = 'Heatmap of missing values'
CODE['B14'] = r'''import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("student.csv")

sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Values")
plt.show()
'''

TITLE['B15'] = 'Full analysis on a Kaggle dataset'
CODE['B15'] = r'''import pandas as pd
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


def show(name):
    """Print the code. Example: show("box_plot") or show("A11")."""
    print(CODE[_key(name)])


def load(name):
    """Put the code in a new Jupyter cell so you can edit it."""
    _files()
    get_ipython().set_next_input(CODE[_key(name)])


def run(name):
    _files()
    exec(CODE[_key(name)], {"__name__": "__main__"})

def numpy_insert_delete_update():
    run('A1')


def numpy_1d_2d_operations():
    run('A2')


def pandas_read_csv():
    run('A3')


def mean_median_mode():
    run('A4')


def bar_line_pie_chart():
    run('A5')


def discrete_continuous():
    run('A6')


def normalization_standardization():
    run('A7')


def eda_basic():
    run('A8')


def histogram_scatter_plot():
    run('A9')


def area_donut_chart():
    run('A10')


def box_plot():
    run('A11')


def bubble_plot():
    run('A12')


def heatmap_exam_scores():
    run('A13')


def dendrogram_plot():
    run('A14')


def venn_diagram():
    run('A15')


def tree_map():
    run('A16')


def scatter_3d():
    run('A17')


def missing_duplicates():
    run('A18')


def four_visualizations():
    run('A19')


def eda_full_report():
    run('A20')


def numpy_1d_2d_3d():
    run('B1')


def mean_median_mode_numpy_pandas():
    run('B2')


def missing_outliers():
    run('B4')


def correlation_heatmap():
    run('B5')


def box_plot_outliers():
    run('B6')


def minmax_zscore():
    run('B9')


def filter_group_aggregate():
    run('B10')


def impute_mean_median():
    run('B11')


def donut_chart_categorical():
    run('B12')


def skewness():
    run('B13')


def heatmap_missing_values():
    run('B14')


def eda_kaggle():
    run('B15')


_files()
