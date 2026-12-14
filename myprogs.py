"""AI Lab Practical Programs A1-A32 (Slips 1-25)

python myprogs_ai.py               list all titles
python myprogs_ai.py A2            show the code of A2
python myprogs_ai.py slip 4        show all code for slip 4
python myprogs_ai.py extract A2    save it as extracted_ai/A2.py
python myprogs_ai.py extract all   save every program
"""
import os
import sys

TITLE = {}
CODE = {}
SLIPS = {}


# ==================================================
# A1 : welcome_message
# ==================================================
TITLE['A1'] = 'Welcome message (Slips 1(a))'
SLIPS['A1'] = [1]

CODE['A1'] = r'''
# Check install in Command Prompt: python --version
print("Welcome to Artificial Intelligence Lab")
'''


# ==================================================
# A2 : factorial_while
# ==================================================
TITLE['A2'] = 'Factorial with a while loop (Slips 1(b))'
SLIPS['A2'] = [1]

CODE['A2'] = r'''
n = int(input("Enter a number: "))
fact = 1
i = 1
while i <= n:
    fact = fact * i
    i = i + 1
print("Factorial of", n, "is", fact)
'''


# ==================================================
# A3 : data_types
# ==================================================
TITLE['A3'] = 'Variables of different data types (Slips 6(a))'
SLIPS['A3'] = [6]

CODE['A3'] = r'''
a = 10
b = 3.5
c = "AI"
d = True
e = [1, 2, 3]
print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
'''


# ==================================================
# A4 : for_loop_1_to_20
# ==================================================
TITLE['A4'] = 'Numbers 1 to 20 with a for loop (Slips 6(b))'
SLIPS['A4'] = [6]

CODE['A4'] = r'''
for i in range(1, 21):
    print(i)
'''


# ==================================================
# A5 : student_details
# ==================================================
TITLE['A5'] = 'Student details (Slips 11(a), 21(b))'
SLIPS['A5'] = [11, 21]

CODE['A5'] = r'''
name = input("Enter name: ")
roll = input("Enter roll number: ")
branch = input("Enter branch: ")
print("Name:", name)
print("Roll Number:", roll)
print("Branch:", branch)
'''


# ==================================================
# A6 : arithmetic_operations
# ==================================================
TITLE['A6'] = 'Arithmetic operations (Slips 11(b))'
SLIPS['A6'] = [11]

CODE['A6'] = r'''
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Floor division:", x // y)
print("Remainder:", x % y)
print("Power:", x ** y)
'''


# ==================================================
# A7 : larger_of_two
# ==================================================
TITLE['A7'] = 'Larger of two numbers (Slips 21(a))'
SLIPS['A7'] = [21]

CODE['A7'] = r'''
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print("Larger number is", a)
elif b > a:
    print("Larger number is", b)
else:
    print("Both are equal")
'''


# ==================================================
# A8 : square_cube_function
# ==================================================
TITLE['A8'] = 'Square and cube using a function (Slips 16(a))'
SLIPS['A8'] = [16]

CODE['A8'] = r'''
def square_cube(n):
    return n ** 2, n ** 3

s, c = square_cube(4)
print("Square:", s)
print("Cube:", c)
'''


# ==================================================
# A9 : pass_fail
# ==================================================
TITLE['A9'] = 'Pass or fail (Slips 16(b))'
SLIPS['A9'] = [16]

CODE['A9'] = r'''
marks = int(input("Enter marks: "))
if marks >= 40:
    print("Pass")
else:
    print("Fail")
'''


# ==================================================
# A10 : list_names_len
# ==================================================
TITLE['A10'] = 'Five names and len() (Slips 2(a))'
SLIPS['A10'] = [2]

CODE['A10'] = r'''
students = ["Asha", "Ravi", "Neha", "Amit", "Priya"]
for s in students:
    print(s)
print("Length:", len(students))
'''


# ==================================================
# A11 : list_indexing_slicing
# ==================================================
TITLE['A11'] = 'Indexing and slicing (Slips 2(b))'
SLIPS['A11'] = [2]

CODE['A11'] = r'''
students = ["Asha", "Ravi", "Neha", "Amit", "Priya"]
print(students[0])      # first
print(students[-1])     # last
print(students[1:4])    # positions 1, 2, 3
print(students[:2])     # first two
print(students[::-1])   # reversed
'''


# ==================================================
# A12 : nested_list
# ==================================================
TITLE['A12'] = 'Nested list and looping (Slips 7(a), 7(b), 22(b))'
SLIPS['A12'] = [7, 7, 22]

CODE['A12'] = r'''
data = [["Asha", 85], ["Ravi", 72], ["Neha", 90]]
print(data[0])        # first student
print(data[0][0])     # first student's name
print(data[2][1])     # third student's marks

for student in data:
    print(student[0], "scored", student[1])
'''


# ==================================================
# A13 : list_concat_in
# ==================================================
TITLE['A13'] = 'Concatenation and the in operator (Slips 12(a), 12(b))'
SLIPS['A13'] = [12, 12]

CODE['A13'] = r'''
a = [1, 2, 3]
b = [4, 5, 6]
c = a + b
print(c)

x = int(input("Element to search: "))
if x in c:
    print(x, "exists in the list")
else:
    print(x, "does not exist")
'''


# ==================================================
# A14 : list_add_delete
# ==================================================
TITLE['A14'] = 'Adding and deleting elements (Slips 17(a), 17(b))'
SLIPS['A14'] = [17, 17]

CODE['A14'] = r'''
nums = [1, 2, 3]
nums.append(4)          # add at the end
nums.extend([5, 6])     # add many at the end
nums.insert(0, 0)       # add 0 at position 0
print(nums)

nums.remove(3)          # delete by value
nums.pop()              # delete the last item
del nums[0]             # delete by position
print(nums)
'''


# ==================================================
# A15 : menu_driven_list
# ==================================================
TITLE['A15'] = 'Menu-driven list program (Slips 22(a))'
SLIPS['A15'] = [22]

CODE['A15'] = r'''
items = []
while True:
    print("1.Add 2.Delete 3.Search 4.Display 5.Exit")
    ch = input("Choice: ")
    if ch == "1":
        items.append(input("Item to add: "))
    elif ch == "2":
        x = input("Item to delete: ")
        if x in items:
            items.remove(x)
        else:
            print("Not found")
    elif ch == "3":
        x = input("Item to search: ")
        print("Found" if x in items else "Not found")
    elif ch == "4":
        print(items)
    elif ch == "5":
        break
    else:
        print("Invalid choice")
'''


# ==================================================
# A16 : dfs_recursive
# ==================================================
TITLE['A16'] = 'Adjacency list and recursive DFS (Slips 1(a), 1(b))'
SLIPS['A16'] = [1, 1]

CODE['A16'] = r'''
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

visited = []

def dfs(node):
    visited.append(node)
    for n in graph[node]:
        if n not in visited:
            dfs(n)

dfs('A')
print("DFS order:", visited)
'''


# ==================================================
# A17 : dfs_8_nodes
# ==================================================
TITLE['A17'] = 'DFS on an 8-node graph (Slips 7(a))'
SLIPS['A17'] = [7]

CODE['A17'] = r'''
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B', 'H'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C', 'H'],
    'H': ['D', 'G']
}

visited = []

def dfs(node):
    visited.append(node)
    for n in graph[node]:
        if n not in visited:
            dfs(n)

dfs('A')
print("DFS order:", visited)
'''


# ==================================================
# A18 : dfs_stack
# ==================================================
TITLE['A18'] = 'DFS with an explicit stack (Slips 13(a), 13(b))'
SLIPS['A18'] = [13, 13]

CODE['A18'] = r'''
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def dfs_stack(start):
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            order.append(node)
            for n in reversed(graph[node]):
                if n not in visited:
                    stack.append(n)
    return order

print("DFS order:", dfs_stack('A'))
'''


# ==================================================
# A19 : dfs_cycle_detection
# ==================================================
TITLE['A19'] = 'Cycle detection with DFS (Slips 19(a), 19(b))'
SLIPS['A19'] = [19, 19]

CODE['A19'] = r'''
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

visited = []

def has_cycle(node, parent):
    visited.append(node)
    for n in graph[node]:
        if n not in visited:
            if has_cycle(n, node):
                return True
        elif n != parent:
            return True
    return False

print("Cycle found:", has_cycle('A', None))
'''


# ==================================================
# A20 : bfs_traversal
# ==================================================
TITLE['A20'] = 'BFS traversal (Slips 5(a), 5(b), 25(a))'
SLIPS['A20'] = [5, 5, 25]

CODE['A20'] = r'''
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs(start):
    visited = [start]
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                queue.append(n)
    return visited

print("BFS order:", bfs('A'))
'''


# ==================================================
# A21 : bfs_8_nodes
# ==================================================
TITLE['A21'] = 'BFS on an 8-node graph (Slips 10(a))'
SLIPS['A21'] = [10]

CODE['A21'] = r'''
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B', 'H'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C', 'H'],
    'H': ['D', 'G']
}

def bfs(start):
    visited = [start]
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for n in graph[node]:
            if n not in visited:
                visited.append(n)
                queue.append(n)
    return visited

print("BFS order:", bfs('A'))
'''


# ==================================================
# A22 : bfs_shortest_path
# ==================================================
TITLE['A22'] = 'Shortest path with BFS (Slips 15(a), 15(b))'
SLIPS['A22'] = [15, 15]

CODE['A22'] = r'''
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def shortest_path(start, goal):
    visited = {start}
    queue = deque([[start]])
    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        for n in graph[node]:
            if n not in visited:
                visited.add(n)
                queue.append(path + [n])
    return None

print("Shortest path A to F:", shortest_path('A', 'F'))
'''


# ==================================================
# A23 : bfs_levels
# ==================================================
TITLE['A23'] = 'BFS with levels (Slips 20(a))'
SLIPS['A23'] = [20]

CODE['A23'] = r'''
from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

def bfs_levels(start):
    level = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        print(node, "level", level[node])
        for n in graph[node]:
            if n not in level:
                level[n] = level[node] + 1
                queue.append(n)

bfs_levels('A')
'''


# ==================================================
# A24 : water_jug_bfs
# ==================================================
TITLE['A24'] = 'Water Jug problem using BFS (Slips 3, 8(a), 13(a), 13(b), 18(a), 23(a))'
SLIPS['A24'] = [3, 8, 13, 13, 18, 23]

CODE['A24'] = r'''
from collections import deque

def water_jug(a, b, target):
    start = (0, 0)
    visited = {start}
    queue = deque([[start]])
    count = 0
    while queue:
        path = queue.popleft()
        x, y = path[-1]
        count += 1
        print("Visited:", (x, y))
        if x == target or y == target:
            print("Goal state:", (x, y))
            print("Solution path:", path)
            print("States explored:", count)
            return
        pour1 = min(x, b - y)
        pour2 = min(y, a - x)
        moves = [(a, y), (x, b), (0, y), (x, 0),
                 (x - pour1, y + pour1), (x + pour2, y - pour2)]
        for m in moves:
            if m not in visited:
                visited.add(m)
                queue.append(path + [m])
    print("No solution")

water_jug(4, 3, 2)

# Other slips: change the last line
# water_jug(5, 3, 4)   # slip 8: path (0,0) (5,0) (2,3) (2,0) (0,2) (5,2) (4,3)
# water_jug(8, 5, 4)   # slip 13: goal (8, 4), 22 states explored
'''


# ==================================================
# A25 : eight_puzzle_bfs
# ==================================================
TITLE['A25'] = '8-Puzzle using BFS (Slips 6, 12, 18(a), 18(b), 25(a))'
SLIPS['A25'] = [6, 12, 18, 18, 25]

CODE['A25'] = r'''
from collections import deque

def neighbours(state):
    result = []
    i = state.index(0)
    row, col = i // 3, i % 3
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            j = r * 3 + c
            s = list(state)
            s[i], s[j] = s[j], s[i]
            result.append(tuple(s))
    return result

def solve(start, goal):
    visited = {start}
    queue = deque([[start]])
    count = 0
    while queue:
        path = queue.popleft()
        state = path[-1]
        count += 1
        if state == goal:
            return path, count
        for n in neighbours(state):
            if n not in visited:
                visited.add(n)
                queue.append(path + [n])
    return None, count

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
path, count = solve(start, goal)
for s in path:
    print(s[0:3]); print(s[3:6]); print(s[6:9]); print()
print("Moves:", len(path) - 1)
print("States explored:", count)

# Slip 18: change only the start line
# start = (1, 2, 3, 0, 4, 6, 7, 5, 8)   # Moves: 3, States explored: 17
'''


# ==================================================
# A26 : eight_puzzle_solvable
# ==================================================
TITLE['A26'] = 'Detecting an unsolvable puzzle (Slips 24(a), 24(b))'
SLIPS['A26'] = [24, 24]

CODE['A26'] = r'''
def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inversions = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions += 1
    return inversions % 2 == 0

print(is_solvable((1, 2, 3, 4, 0, 6, 7, 5, 8)))
print(is_solvable((1, 2, 3, 4, 5, 6, 8, 7, 0)))
'''


# ==================================================
# A27 : rule_based_chatbot
# ==================================================
TITLE['A27'] = 'Rule-based chatbot (Slips 2, 8, 14, 20(a))'
SLIPS['A27'] = [2, 8, 14, 20]

CODE['A27'] = r'''
responses = {
    "hello": "Hi there! How can I help you?",
    "name": "I am a simple rule-based chatbot.",
    "ai": "AI means Artificial Intelligence.",
    "python": "Python is a popular programming language.",
    "weather": "Sorry, I cannot check the weather.",
    "time": "Please check the clock on your device.",
    "course": "This is the AI Lab course.",
    "thanks": "You're welcome!"
}

user = input("What is your name? ")
print("Bot: Nice to meet you,", user + "!")
count = 0

while True:
    msg = input("You: ").lower()
    if msg == "bye":
        print("Bot: Goodbye,", user + "! You sent", count, "messages.")
        break
    count += 1
    reply = "Sorry, I don't understand that."
    for key in responses:
        if key in msg:
            reply = responses[key]
            break
    print("Bot:", reply)
'''


# ==================================================
# A28 : linear_regression
# ==================================================
TITLE['A28'] = 'Linear regression with plot (Slips 3(a), 3(b), 9(a), 9(b), 15(a), 15(b))'
SLIPS['A28'] = [3, 3, 9, 9, 15, 15]

CODE['A28'] = r'''
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
y = np.array([3, 5, 7, 10, 11, 13, 16, 17, 19, 22])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Prediction for 12:", model.predict([[12]])[0])

y_pred = model.predict(X_test)
print("MSE:", mean_squared_error(y_test, y_pred))
print("R2:", r2_score(y_test, y_pred))

plt.scatter(X, y, label="Actual data")
plt.plot(X, model.predict(X), color="red", label="Regression line")
plt.xlabel("X"); plt.ylabel("y"); plt.legend()
plt.show()
'''


# ==================================================
# A29 : multiple_linear_regression
# ==================================================
TITLE['A29'] = 'Multiple linear regression (Slips 21(a), 21(b))'
SLIPS['A29'] = [21, 21]

CODE['A29'] = r'''
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

X = np.array([[1, 2], [2, 1], [3, 4], [4, 3], [5, 6],
              [6, 5], [7, 8], [8, 7], [9, 10], [10, 9]])
y = np.array([8, 8, 15, 13, 22, 21, 30, 28, 35, 36])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print("Coefficients:", model.coef_)
print("Intercept:", model.intercept_)
print("Train R2:", r2_score(y_train, model.predict(X_train)))
print("Test R2:", r2_score(y_test, model.predict(X_test)))
'''


# ==================================================
# A30 : knn_iris
# ==================================================
TITLE['A30'] = 'KNN classifier on Iris (Slips 4(a), 4(b), 9(a), 9(b), 14(a), 14(b), 17(b), 19(a), 19(b), 24(a))'
SLIPS['A30'] = [4, 4, 9, 9, 14, 14, 17, 19, 19, 24]

CODE['A30'] = r'''
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=7)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

for k in [3, 5, 7]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    print("K =", k, "Accuracy:", accuracy_score(y_test, knn.predict(X_test)))

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)
print(confusion_matrix(y_test, knn.predict(X_test)))

new = scaler.transform([[5.1, 3.5, 1.4, 0.2]])
print("Predicted:", iris.target_names[knn.predict(new)[0]])
'''


# ==================================================
# A31 : random_forest_iris
# ==================================================
TITLE['A31'] = 'Random Forest classifier on Iris (Slips 4 (Q2), 10(a), 10(b), 16(a), 16(b), 22(a))'
SLIPS['A31'] = [4, 10, 10, 16, 16, 22]

CODE['A31'] = r'''
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=7)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred = rf.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))

for t in [50, 200]:
    m = RandomForestClassifier(n_estimators=t, random_state=42).fit(X_train, y_train)
    print(t, "trees:", accuracy_score(y_test, m.predict(X_test)))

print("Predicted:", iris.target_names[rf.predict([[6.5, 3.0, 5.5, 2.0]])[0]])

for name, imp in zip(iris.feature_names, rf.feature_importances_):
    print(name, round(imp, 3))

dt = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
print("Decision Tree:", accuracy_score(y_test, dt.predict(X_test)))
'''


# ==================================================
# A32 : naive_bayes_iris
# ==================================================
TITLE['A32'] = 'Gaussian Naive Bayes on Iris (Slips 5 (Q2), 11(a), 11(b), 17(a), 17(b), 23(a), 23(b))'
SLIPS['A32'] = [5, 11, 11, 17, 17, 23, 23]

CODE['A32'] = r'''
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=7)

nb = GaussianNB()
nb.fit(X_train, y_train)
y_pred = nb.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
print("Predicted:", iris.target_names[nb.predict([[5.9, 3.0, 4.2, 1.5]])[0]])
'''


def show(key):
    print('#', key, ':', TITLE[key])
    print(CODE[key])


def extract(key):
    os.makedirs('extracted_ai', exist_ok=True)
    path = os.path.join('extracted_ai', key + '.py')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('# ' + key + ' : ' + TITLE[key] + '\n' + CODE[key] + '\n')
    print('Saved', path)


if __name__ == '__main__':
    args = [a.upper() for a in sys.argv[1:]]
    if not args:
        for key in TITLE:
            print(key, ':', TITLE[key])
    elif len(args) == 1 and args[0] in CODE:
        show(args[0])
    elif len(args) == 2 and args[0] == 'SLIP' and args[1].isdigit():
        keys = [k for k in CODE if int(args[1]) in SLIPS[k]]
        for key in keys:
            show(key)
            print()
        if not keys:
            print('Invalid slip number')
    elif args == ['EXTRACT', 'ALL']:
        for key in CODE:
            extract(key)
    elif len(args) == 2 and args[0] == 'EXTRACT' and args[1] in CODE:
        extract(args[1])
    else:
        print('Invalid choice')


def programs():
    for key, title in TITLE.items():
        print(key, ':', title)
