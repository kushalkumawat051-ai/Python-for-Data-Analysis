# 🐍 Python Learning Journey – Day 8

Welcome to **Day 8** of my Python Learning Journey! 🚀

Today, I practiced Python String Methods, Nested Loops, and Pattern Printing. I focused on improving my logical thinking and understanding how loops work together.

## 📚 Topics Covered

### 1. String Methods

- `lower()`
- `upper()`
- `title()`
- `capitalize()`
- `swapcase()`
- `strip()`
- `isalpha()`

### 2. For Loop

- Using `range()`
- Using `end=" "` in print statements
- Printing output line by line

### 3. Nested Loops

- Understanding Outer Loop and Inner Loop
- Printing multiple rows and columns
- Creating patterns using nested loops

### 4. Pattern Printing

- Star patterns
- Number patterns
- Alphabet patterns
- Row-wise and column-wise printing

### 5. ASCII Characters

- Using Python's `chr()` function
- Printing alphabets using ASCII values
- Understanding `chr(65)` = A

## 💻 Practice Examples

**Example 1: Alphabet Pattern**

```python
for row in range(4):
    for col in range(4):
        print(chr(65 + row), end=" ")
    print()
```

Output:

```text
A A A A
B B B B
C C C C
D D D D
```

**Example 2: Number Pattern**

```python
num = 1

for row in range(3):
    for col in range(3):
        print(num, end=" ")
        num += 1
    print()
```

Output:

```text
1 2 3
4 5 6
7 8 9
```

**Example 3: Alphabet Sequence**

```python
num = 0

for row in range(3):
    for col in range(4):
        print(chr(65 + num), end=" ")
        num += 1
    print()
```

Output:

```text
A B C D
E F G H
I J K L
```

## 🎯 What I Learned Today

- How nested loops work.
- How to control rows and columns.
- How to generate number and alphabet patterns.
- How ASCII values work with `chr()`.
- How to improve Python problem-solving skills.

## 📈 My Learning Progress

**Day 8 Completed!** ✅

Every day, I am learning something new and improving my Python programming skills.

> Consistency is the key to becoming a better programmer.

⭐ Follow my GitHub journey to see my daily progress!

\#Python #PythonProgramming #100DaysOfCode #LearningPython #DataScience #CodingJourney
