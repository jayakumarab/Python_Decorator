# Python_Decorator
Decorator

# Python Decorators – Complete Notes

## 1. What is a Decorator?

A decorator is a function that adds extra functionality to another function without modifying its original code.

**Tamil:** ஏற்கனவே இருக்கும் function-ன் original code-ஐ மாற்றாமல், அதற்கு கூடுதல் functionality சேர்ப்பதுதான் Decorator.

### Why do we use decorators?

- Code reusability.
- Logging.
- Authentication.
- Permission checking.
- Execution time calculation.
- FastAPI route definitions.

---

## 2. Normal Function

First, understand a normal function.

```python
def greet():
    print("Hello!")

greet()
```

**Output:**

```text
Hello!
```

---

## 3. Functions Inside Functions

Python allows us to create a function inside another function.

```python
def outer():

    print("Outer function started")

    def inner():
        print("Inner function called")

    inner()

outer()
```

**Output:**

```text
Outer function started
Inner function called
```

**Explanation:**

- `outer()` – Outer function.
- `inner()` – Inner function.
- `inner()` is called inside `outer()`.

---

## 4. Passing a Function as an Argument

In Python, functions can be passed as arguments to other functions.

```python
def greet():
    print("Hello Jayakumar")

def welcome(func):
    func()

welcome(greet)
```

**Output:**

```text
Hello Jayakumar
```

**Important:**

- `greet` – Passes the function itself.
- `greet()` – Calls the function and passes its result.

---

## 5. Creating Our First Decorator

```python
def my_decorator(func):

    def wrapper():

        print("Before function")

        func()

        print("After function")

    return wrapper


def greet():
    print("Hello Jayakumar")


result = my_decorator(greet)

result()
```

**Output:**

```text
Before function
Hello Jayakumar
After function
```

### Line-by-line explanation

**Step 1:**

```python
def my_decorator(func):
```

Creates a decorator function that accepts another function.

**Step 2:**

```python
def wrapper():
```

Creates an inner function.

**Step 3:**

```python
print("Before function")
```

Executes before the original function.

**Step 4:**

```python
func()
```

Calls the original function.

**Step 5:**

```python
print("After function")
```

Executes after the original function.

**Step 6:**

```python
return wrapper
```

Returns the wrapper function.

---

## 6. What is `@` in Python?

Python provides `@` as a shortcut for applying a decorator.

### Without `@`

```python
def my_decorator(func):

    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper


def greet():
    print("Hello Jayakumar")


greet = my_decorator(greet)

greet()
```

### With `@`

```python
def my_decorator(func):

    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper


@my_decorator
def greet():
    print("Hello Jayakumar")


greet()
```

**Output:**

```text
Before function
Hello Jayakumar
After function
```

Both approaches perform the same decoration.

---

## 7. Real-World Example – Login Checking

Imagine checking whether a user is logged in before allowing access to a dashboard.

```python
def login_required(func):

    def wrapper():

        print("Checking user login")

        func()

    return wrapper


@login_required
def dashboard():
    print("Welcome to Dashboard")


dashboard()
```

**Output:**

```text
Checking user login
Welcome to Dashboard
```

**Tamil:** Dashboard function execute ஆவதற்கு முன்பு login check செய்கிறோம்.

*This is a simplified example, not a complete authentication system.*

---

## 8. Decorator with Arguments

Sometimes the original function receives arguments.

For this, we can use `*args` and `**kwargs`.

```python
def my_decorator(func):

    def wrapper(*args, **kwargs):

        print("Function started")

        func(*args, **kwargs)

        print("Function completed")

    return wrapper


@my_decorator
def add(a, b):
    print("Addition:", a + b)


add(10, 20)
```

**Output:**

```text
Function started
Addition: 30
Function completed
```

### Explanation

- `*args` – Accepts positional arguments.
- `**kwargs` – Accepts keyword arguments.
- `func(*args, **kwargs)` – Passes the arguments to the original function.

---

## 9. `functools.wraps`

A decorator can change the displayed name and documentation of the original function.

`functools.wraps` helps preserve the original function's metadata.

```python
from functools import wraps

def my_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        print("Before function")

        return func(*args, **kwargs)

    return wrapper


@my_decorator
def greet():
    """This function displays a greeting."""
    print("Hello!")


greet()

print(greet.__name__)
```

**Output:**

```text
Before function
Hello!
greet
```

---

## 10. Decorators in FastAPI

Decorators are commonly used in FastAPI.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome"}
```

**Explanation:**

- `@app.get("/")` is a decorator.
- It registers the `home()` function as a GET endpoint.
- `/` is the endpoint path.
- When a GET request reaches `/`, FastAPI executes `home()`.

**Tamil:** FastAPI-ல் decorator பயன்படுத்தி API endpoint-ஐ register செய்கிறோம்.

---

## 11. Important Terms

| Term | Meaning |
|---|---|
| Decorator | Adds extra functionality |
| `func` | Function passed as an argument |
| `wrapper` | Inner function |
| `return wrapper` | Returns the modified function |
| `@` | Decorator syntax |
| `*args` | Positional arguments |
| `**kwargs` | Keyword arguments |
| `wraps` | Preserves original function metadata |

---

## 12. Advantages of Decorators

1. Code reusability.
2. Avoids repeating the same code.
3. Adds functionality without changing original function code.
4. Makes code organization easier.
5. Useful for authentication, logging and API development.

---

## 13. Interview Questions

**Q1. What is a decorator in Python?**

A decorator is a function that adds extra functionality to another function without modifying its original code.

**Q2. What is the purpose of `@`?**

It is the syntax used to apply a decorator to a function.

**Q3. What is a wrapper function?**

A wrapper is an inner function that adds extra behavior around the original function.

**Q4. What is `*args`?**

It accepts multiple positional arguments.

**Q5. What is `**kwargs`?**

It accepts multiple keyword arguments.

**Q6. Why do we use `functools.wraps`?**

It preserves the original function's metadata, such as its name and documentation.

**Q7. Where are decorators used in FastAPI?**

They register API routes, such as `@app.get()` and `@app.post()`.

---

## 14. Practical Task

Create a file named `decorator_practice.py`.

**Task:** Create a decorator that prints:

1. `Program started`
2. Calls the original function.
3. Prints `Program completed`.

Original function:

```python
def learn():
    print("Learning Python Decorators")
```

**Expected Output:**

```text
Program started
Learning Python Decorators
Program completed
```

---

## 15. Quick Revision

Remember these important points:

- Decorator = Adds extra functionality.
- `func` = Original function.
- `wrapper` = Adds extra behavior.
- `return wrapper` = Returns the decorated function.
- `@decorator` = Applies the decorator.
- `*args, **kwargs` = Supports function arguments.
- `functools.wraps` = Preserves function metadata.

**Next Topic:** Python Generators (`yield`).
