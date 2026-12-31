<!-- curso_practico_de_python__creacion_de_un_crud_clases -->

- :link: [Python Tips - Intermediate Python — Python Tips 0.1 documentation](http://book.pythontips.com/en/latest/index.html)
- :link: [Built-in Functions](https://docs.python.org/3/library/functions.html)
- :link: [itertools — Functions creating iterators for efficient looping](https://docs.python.org/3.10/library/itertools.html)

## 1. Basics

- ### [Basic syntax](#1-basic-syntax)
  - statements, indentation, comments, names, expressions, and how Python blocks are delimited.

  - ### [Variables](#33-naming-conventions) - [data types](#13-data-types) - [Tipos de datos](#tipos-de-datos) - [Operador de multiplicación de matrices](#-operador-de-multiplicación-de-matrices)
    - assignment and the core values: numbers, strings, booleans, `None`, and collections.

  - ### [Conditionals](#16-control-flow)
    - `if`, `else-if`, and `else` to select which code runs.

  - ### Loops
    - repeat work with `for` and `while`, and use loop control such as `break` and `continue` where appropriate.

  - ### Type casting
    - convert values deliberately, for example from text input to an integer, and handle conversions that can fail.

  - ### Exceptions
    - understand tracebacks and use `try`/`except` to handle expected errors without hiding unrelated failures.

  - ### Functions and built-in functions
    - define reusable behavior with parameters and return values; become familiar with built-ins such as `len`, `range`, `enumerate`, and `sum`.

  - ### Lists, tuples, sets, and dictionaries
    - choose a collection based on whether you need ordering, mutability, uniqueness, or key-based lookup.

## 2. Python data structures and algorithms

This branch develops problem-solving skills and helps you reason about how data is stored, searched, and reorganized. Learn the ideas first, then implement a few examples and compare them with Python’s built-in tools.

- Arrays and linked lists\*\* — compare indexed, contiguous-style sequences with nodes connected by references; in everyday Python, lists are dynamic arrays.
- **Hash tables** — understand key-value lookup and how dictionaries and sets use hashing.
- **Heaps, stacks, and queues** — learn common ways of ordering or processing items; Python’s `heapq` and `collections.deque` are useful standard-library tools.
- **Binary search trees** — explore ordered tree structures and how their shape affects lookup and insertion.
- **Recursion** — solve a problem by reducing it to smaller instances, while paying attention to base cases and call-stack depth.
- **Sorting algorithms** — understand comparison-based sorting and complexity; Python’s `sorted()` and `.sort()` are the practical defaults.

**Practice milestone:** implement a simple search or sorting exercise, explain its expected time complexity, and then compare it with the relevant built-in operation.

## 3. Object-oriented programming

Use this branch when a program benefits from representing related state and behavior together. Classes are a design tool, not a requirement for every Python program.

- **Classes** — define a new kind of object and initialize instances.
- **Inheritance** — reuse or specialize behavior through a parent-child relationship; prefer simpler composition when inheritance does not express a genuine relationship.
- **Methods and special (dunder) methods** — define instance behavior and Python protocols such as `__init__`, `__repr__`, and `__len__`.

**Practice milestone:** model one small domain, such as a book or bank account, and give the class a clear public interface.

Reference: [Python tutorial — classes](https://docs.python.org/3/tutorial/classes.html).

## 4. Modules and Python language features

These topics help organize code and express reusable behavior. They can be studied alongside the basics and OOP branch.

- **Modules** — split code into importable files and understand how imports locate names.
- **Lambdas** — use small anonymous functions where a short callback is clearer than a named function; avoid making them complex.
- **Decorators** — wrap or extend functions and methods, often to add reusable behavior such as logging or registration.
- **Iterators** — understand the protocol behind objects that produce values one at a time.
- **Regular expressions** — search and transform text with patterns; use them when the problem is genuinely pattern-based, not as a substitute for simpler string methods.
- **List comprehensions** — build a list from an iterable with a concise expression and optional filter.
- **Generator expressions** — produce values lazily when you want to avoid constructing a full intermediate list.
- **Programming paradigms** — recognize procedural, object-oriented, and functional styles and choose a style that keeps the solution understandable.
- **Context managers** — manage setup and cleanup reliably with `with`, commonly for files, locks, and other resources.

References: [modules](https://docs.python.org/3/tutorial/modules.html), [iterators and generators](https://docs.python.org/3/howto/functional.html#iterators), [regular expressions](https://docs.python.org/3/library/re.html), and [context managers](https://docs.python.org/3/library/contextlib.html).

## 5. Package managers and project setup

### ~~PyPI~~

- the Python Package Index, where many third-party packages are published.

### ~~Pip~~

- install and manage packages from package indexes.

### ~~Conda~~

— manage packages and environments, including packages outside the Python-only ecosystem.

### [uv](#uv---an-extremely-fast-python-package-and-project-manager-written-in-rust)

— a fast tool for Python package and project workflows.

### ~~Poetry~~

— manage project dependencies, environments, and packaging.

### Common packages

— learn to evaluate a dependency’s purpose, maintenance, documentation, and compatibility before adopting it. ###`pyproject.toml` and configuration
— use the standard project configuration file to declare metadata and configure tools.

### ~~Pipenv, `virtualenv`, and `pyenv`~~

— related tools for dependency environments or Python interpreter versions; their responsibilities overlap only partly.

### Environments — isolate project dependencies so one project’s package versions do not unexpectedly affect another.

References: [Python Packaging User Guide](https://packaging.python.org/), [PyPI](https://pypi.org/), and [the `pyproject.toml` specification](https://packaging.python.org/en/latest/specifications/pyproject-toml/).

## 6. Static typing

Type annotations describe the values a program expects. They improve readability and help tools find mistakes, but ordinary annotations do not validate incoming data at runtime.

- **`typing`** — describe function parameters, return values, collections, and structured data.
- **Pydantic** — validate and parse data at runtime using declared models; useful at application boundaries such as API requests.
- **Type checkers: mypy, pyright, and pyre** — analyze annotated code and report type inconsistencies. Pick one and learn its configuration instead of running all of them without a reason.

References: [Python typing documentation](https://docs.python.org/3/library/typing.html) and [Pydantic documentation](https://docs.pydantic.dev/).

## 7. Concurrency

Concurrency is useful when a program must make progress on multiple tasks. Choose a model based on the workload: waiting for I/O differs from doing CPU-intensive computation.

- **GIL** — understand the Global Interpreter Lock in standard CPython and how it affects parallel execution of Python bytecode.
- **Threading** — commonly useful for overlapping I/O-bound tasks that use blocking libraries.
- **Multiprocessing** — run work in separate processes; it can use multiple CPU cores but has process and data-transfer overhead.
- **Asynchrony** — use `async`/`await` and an event loop for many concurrent I/O operations when the libraries involved support asynchronous use.
- **Related ecosystem tools** — the roadmap also names `gevent`, which provides cooperative concurrency; understand the model and library compatibility before choosing it.

**Practice milestone:** build a small I/O-bound example, then explain why threads or asynchronous I/O suit it better than multiprocessing—or why they do not.

References: [threading](https://docs.python.org/3/library/threading.html), [multiprocessing](https://docs.python.org/3/library/multiprocessing.html), and [asyncio](https://docs.python.org/3/library/asyncio.html).

## 8. Learn a framework

Choose a framework based on the application you want to build. This branch includes Plotly Dash, `gevent`, `aiohttp`, Pyramid, Tornado, Sanic, FastAPI, Django, and Flask, and displays synchronous, asynchronous, and combined programming-model labels. Treat these as choices to explore, not a checklist or a fixed ranking; check each framework’s current documentation for its supported features.

For your chosen framework, learn routing, request and response handling, configuration, testing, and deployment; compare another only if your project needs it.

References: [Flask](https://flask.palletsprojects.com/), [Django](https://docs.djangoproject.com/), [FastAPI](https://fastapi.tiangolo.com/), [aiohttp](https://docs.aiohttp.org/), [Tornado](https://www.tornadoweb.org/), [Sanic](https://sanic.dev/), [Pyramid](https://trypyramid.com/), and [Plotly Dash](https://dash.plotly.com/).

## 9. Code quality: formatting, documentation, and testing

These practices make code easier to review and maintain. They become more important as a project grows or is used by others.

### Code formatting

The roadmap lists **Ruff**, **Black**, and **YAPF**. These tools format code consistently; Ruff also provides linting features. Select a formatter and apply it consistently rather than manually debating whitespace.

### Documentation

**Sphinx** generates project documentation from reStructuredText and Python docstrings; Markdown is available through an extension such as MyST. Begin with a useful README and clear docstrings, then add generated documentation when the project warrants it.

### Testing

The roadmap lists **`unittest` / `pyUnit`**, **doctest**, **pytest**, **nose**, and **tox**. Tests check expected behavior and protect against regressions; `tox` helps automate checks across environments. `nose` is a legacy option, so for a new project prefer the standard library’s `unittest` or the widely used `pytest` ecosystem.

**Practice milestone:** write tests for normal behavior and an important failure case, run them automatically, and keep the README’s setup instructions accurate.

References: [Ruff](https://docs.astral.sh/ruff/), [Sphinx](https://www.sphinx-doc.org/), [unittest](https://docs.python.org/3/library/unittest.html), [doctest](https://docs.python.org/3/library/doctest.html), [pytest](https://docs.pytest.org/), and [tox](https://tox.wiki/).

---

---

---

#### 1. Basic Syntax

:link: :point_up:

Python 3.15 was released on **October 1, 2026** (PEP 790). It is the latest stable release, featuring a mix of language changes, standard library improvements, and performance enhancements. Below is a comprehensive guide covering basic syntax, new features, and PEP 8 style guidelines

##### 1.1. Keywords (Reserved Words)

Python 3.15 has **35 reserved keywords** that cannot be used as variable names:

```
False, None, True, and, as, assert, async, await, break, class, continue,
def, del, elif, else, except, finally, for, from, global, if, import, in,
is, lambda, nonlocal, not, or, pass, raise, return, try, while, with, yield
```

**New in 3.15:** `lazy` is added as a **soft keyword** (only has special meaning in import statements).

You can always check the current keywords:

```python
import keyword
print(keyword.kwlist)
```

##### 1.2. Identifiers (Names)

- **Rules:** Must start with a letter (a–z, A–Z) or underscore `_`, followed by letters, digits, or underscores.
- **Case-sensitive:** `myVar` and `myvar` are different.
- **Non-ASCII:** Unicode characters are allowed (PEP 3131), e.g., `π = 3.14`.
- **Reserved patterns:** Names starting and ending with double underscores (like `__init__`) are reserved for Python internals.

##### 1.3. Data Types

:link: :point_up:

| Category      | Types                          | Examples                       |
| ------------- | ------------------------------ | ------------------------------ |
| **Numbers**   | `int`, `float`, `complex`      | `42`, `3.14`, `2+3j`           |
| **Text**      | `str`                          | `"hello"`, `'world'`           |
| **Boolean**   | `bool`                         | `True`, `False`                |
| **None**      | `NoneType`                     | `None`                         |
| **Sequences** | `list`, `tuple`, `range`       | `[1,2,3]`, `(1,2)`, `range(5)` |
| **Mappings**  | `dict`, **`frozendict`** (new) | `{"a": 1}`, `frozendict(a=1)`  |
| **Sets**      | `set`, `frozenset`             | `{1,2,3}`, `frozenset([1,2])`  |
| **Sentinel**  | **`sentinel`** (new)           | `sentinel("MISSING")`          |

##### 1.4. Literals

**Numeric literals:**

```python
42              # Integer
3.14            # Float
0xFF            # Hexadecimal (255)
0o77            # Octal (63)
0b1010          # Binary (10)
1_000_000       # Underscores for readability (1000000)
2+3j            # Complex number
```

**String literals:**

```python
"Hello"         # Double quotes
'World'         # Single quotes
"""Multi-line""" # Triple quotes
'''Also multi''' # Triple single quotes
f"Value: {x}"   # f-string (formatted)
r"C:\path"      # Raw string (no escape processing)
b"bytes"        # Bytes literal
```

**New in 3.15: t-strings** (translation strings, introduced in 3.14, still relevant):

```python
t"Hello {name}" # Translation-aware string
```

##### 1.5. Operators

**Arithmetic:**

```python
+   # Addition
-   # Subtraction
*   # Multiplication
/   # Division (always returns float)
//  # Floor division
%   # Modulo
**  # Exponentiation
```

**Comparison:**

```python
==  # Equal
!=  # Not equal
<   # Less than
>   # Greater than
<=  # Less than or equal
>=  # Greater than or equal
is  # Identity comparison
is not  # Negative identity
in    # Membership test
not in # Negative membership
```

**Logical:**

```python
and   # Logical AND
or    # Logical OR
not   # Logical NOT
```

**Assignment:**

```python
=     # Simple assignment
+=, -=, *=, /=, //=, %=, **=  # Augmented assignment
:=    # Walrus operator (assignment expression)
```

**Bitwise:**

```python
&   # AND
|   # OR
^   # XOR
~   # NOT
<<  # Left shift
>>  # Right shift
```

**Operator precedence** (highest to lowest):

1. `**` (exponentiation)
2. `~`, `+`, `-` (unary)
3. `*`, `/`, `//`, `%`
4. `+`, `-` (binary)
5. `<<`, `>>`
6. `&`
7. `^`
8. `|`
9. Comparison operators (`==`, `!=`, `<`, `>`, `is`, `in`, etc.)
10. `not`
11. `and`
12. `or`

##### 1.6. Control Flow

:link: :point_up:

**Conditional statements:**

```python
if condition:
    # code block
elif another_condition:
    # code block
else:
    # code block
```

```python
def calculate_discount(price, customer):
    if not isinstance(price, (int, float)) or price < 0:
        raise ValueError("price must be a non-negative number")
    if customer is None or not customer.get("active", False):
        return 0
    return price * 0.10 if customer.get("member", False) else 0
```

```python
denominator = 4
numerator = 20

if denominator != 0 and numerator / denominator > 3:
    print("The quotient is greater than 3")
```

```python
score = 87

if 0 <= score < 60:
    grade = "F"
elif 60 <= score < 70:
    grade = "D"
elif 70 <= score < 80:
    grade = "C"
elif 80 <= score <= 100:
    grade = "B"
else:
    grade = "Invalid score"
```

```python
command = "restart"

if command in {"start", "restart"}:
    print("Starting service")
elif command in {"stop", "shutdown"}:
    print("Stopping service")
else:
    print("Unknown command")
```

**Operador condicional ternario**

```python
temperature = 29

message = "Hot" if temperature >= 25 else "Comfortable"
```

```python
username = ""

display_name = username.strip() if username and username.strip() else "Guest"
```

```python
measurements = [-3, 0, 5, -1, 8]

non_negative = [value if value >= 0 else 0 for value in measurements]
```

```python
score = 76

result = "pass" if score >= 60 else ("borderline" if score >= 50 else "fail")
```

**For loop:**

```python
for item in iterable:
    # code block
else:
    # runs if loop completes without break
```

**While loop:**

```python
while condition:
    # code block
else:
    # runs if loop completes without break
```

**Match statement** (structural pattern matching, from 3.10):

```python
match value:
    case 1:
        print("One")
    case str(s):
        print(f"String: {s}")
    case _:
        print("Default")
```

**Loop control:**

```python
break      # Exit loop immediately
continue   # Skip to next iteration
pass       # Do nothing (placeholder)
```

##### 1.7. Functions

```python
def function_name(positional, /, positional_or_keyword, *, keyword_only, **kwargs):
    """Docstring describing the function."""
    return value
```

**Parameter types:**

- `/` — Everything before it is **positional-only**
- `*` — Everything after it is **keyword-only**
- `*args` — Arbitrary positional arguments (tuple)
- `**kwargs` — Arbitrary keyword arguments (dict)

**Lambda expressions:**

```python
square = lambda x: x ** 2
```

##### 1.8. Classes

```python
class MyClass(BaseClass):
    class_attribute = "value"

    def __init__(self, param):
        self.instance_attribute = param

    def method(self):
        return self.instance_attribute

    @classmethod
    def class_method(cls):
        return cls.class_attribute

    @staticmethod
    def static_method():
        return "static"

    @property
    def prop(self):
        return self.instance_attribute
```

##### 1.9. Exception Handling

```python
try:
    # risky code
except SpecificError as e:
    # handle specific error
except (Error1, Error2):
    # handle multiple errors
except Exception as e:
    # catch-all for exceptions
else:
    # runs if no exception occurred
finally:
    # always runs
```

**Raising exceptions:**

```python
raise ValueError("Invalid value")
raise  # Re-raise current exception
```

##### 1.10. Context Managers

```python
with open("file.txt", "r") as f:
    content = f.read()
```

#### 2. New Features in Python 3.15

##### 2.1. PEP 810: Explicit Lazy Imports

The `lazy` keyword defers module loading until first use, improving startup time:

```python
lazy import json
lazy from pathlib import Path

print("Application started")  # json and pathlib NOT loaded yet

payload = json.loads('{"status": "ok"}')  # json loaded here
path = Path("/tmp/report.json")            # pathlib loaded here
```

**Key points:**

- Module is NOT loaded at import time
- Module is loaded on first access of the imported name
- Loaded only once (subsequent accesses reuse the module)
- Wildcard imports (`lazy from module import *`) are always eager
- For backward compatibility, use `__lazy_modules__ = ["module_name"]` before a regular import

**Before/After comparison:**

```python
# Before: Inline import (repeated overhead)
def process_data(data):
    import json  # Re-resolved on every call
    return json.dumps(data)

# After: Lazy import at module level
lazy import json
def process_data(data):
    return json.dumps(data)  # Loaded once on first call
```

##### 2.2. PEP 814: `frozendict` Built-in Type

An immutable, hashable dictionary type:

```python
# Creating a frozendict
version_info = frozendict({"major": 3, "minor": 15, "patch": 0})
print(version_info)  # frozendict({'major': 3, 'minor': 15, 'patch': 0})

# Can be used as dictionary keys
cache = {}
options = frozendict(language="en", format="json")
cache[options] = "cached result"

# Can be used in sets
variants = {
    frozendict(region="eu", debug=False),
    frozendict(region="us", debug=False),
}

# Immutable — modifications raise TypeError
try:
    version_info["next_minor"] = 16  # TypeError!
except TypeError as e:
    print(e)  # 'frozendict' object does not support item assignment
```

**Use cases:**

- Safe configuration objects that cannot be mutated
- Dictionary keys (since frozendict is hashable)
- API boundaries where immutability is desired

##### 2.3. PEP 661: `sentinel` Built-in Type

Creates named placeholder values for distinguishing "no value provided" from `None`:

```python
MISSING = sentinel("MISSING")

def update_name(name: str | None | MISSING = MISSING):
    if name is MISSING:
        return  # No value was provided
    # name is either a string or None

# Clean representation
print(MISSING)  # MISSING (not <object object at 0x...>)

# Type-safe usage
def get_timeout(value: float | None | MISSING = MISSING) -> float:
    if value is MISSING:
        return 30.0
    return value
```

```python
import pickle

MISSING = sentinel("MISSING")


def display_name(name: str | None | MISSING = MISSING) -> str:
    if name is MISSING:
        return "No se proporcionó ningún nombre."
    if name is None:
        return "Se proporcionó None explícitamente."
    return f"Nombre: {name}"


def main() -> None:
    print(f"Argumento omitido: {display_name()}")
    print(f"None explícito: {display_name(None)}")
    print(f"Nombre recibido: {display_name('Ada')}")
    print(f"Representación legible: {MISSING!r}")
    preserves_identity = pickle.loads(pickle.dumps(MISSING)) is MISSING
    print(f"¿pickle conserva la identidad?: {preserves_identity}")


if __name__ == "__main__":
    main()
```

```python
"""PEP 661: make an explicit 'argument was not provided' value."""

import pickle


MISSING = sentinel("MISSING")


def display_name(name: str | MISSING = MISSING) -> str:
    if name is MISSING:
        return "Anonymous developer"
    return name


def main() -> None:
    print(display_name())
    print(display_name("Arjan"))
    print(f"readable repr: {MISSING!r}")
    print(f"pickle keeps identity? {pickle.loads(pickle.dumps(MISSING)) is MISSING}")


if __name__ == "__main__":
    main()
```

**Advantages over `object()`:**

- Clean string representation (`MISSING` vs `<object object at 0x...>`)
- Preserves identity when copied or pickled
- Works directly in type annotations
- Clearer intent in function signatures

##### 2.4. PEP 798: Unpacking in Comprehensions

The `*` and `**` unpacking operators now work inside comprehensions:

```python
# Unpacking iterables in list comprehensions
nested = [[1, 2, 3], [4, 5], [6], [7, 8, 9]]
flat = [*sub for sub in nested]
print(flat)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Unpacking in set comprehensions
pairs = [("1", 4), ("2", 5), ("3", 6)]
flat_set = {*pair for pair in pairs}
print(flat_set)  # {'1', 4, '2', 5, '3', 6}

# Unpacking dicts in dict comprehensions
configs = [{"lr": 0.1}, {"epochs": 5}, {"lr": 0.01}]
merged = {**c for c in configs}
print(merged)  # {'lr': 0.01, 'epochs': 5} (last value wins)

# Generator expressions
gen = (*it for it in its)  # Equivalent to itertools.chain.from_iterable()
```

```python
"""PEP 798: flatten iterables and merge mappings directly in a comprehension."""


def main() -> None:
    weekly_scores = [[8, 9], [10], [7, 8]]
    all_scores = [*scores for scores in weekly_scores]
    # all_scores = [scores for scores in weekly_scores for score in scores]

    feature_flags = [
        {"dark_mode": False, "beta_search": True},
        {"dark_mode": True, "new_editor": True},
    ]
    merged_flags = {**flags for flags in feature_flags}

    print(f"flattened scores: {all_scores}")
    print(f"merged flags: {merged_flags}")


if __name__ == "__main__":
    main()
```

```python
"""Ejemplos de desempaquetado en comprensiones según PEP 798 (Python 3.15).

El operador * expande los elementos de un iterable y ** expande las claves y
valores de un diccionario dentro de la expresión de salida de la comprensión.
"""


def main() -> None:
    # Lista: combina los elementos de listas, tuplas y rangos.
    lotes = [[1, 2], (3, 4), range(5, 7)]
    numeros = [*lote for lote in lotes]
    print(f"Lista aplanada: {numeros}")

    # Cadena: al ser iterable, cada palabra se expande en sus caracteres.
    palabras = ("sol", "luna")
    letras = [*palabra for palabra in palabras]
    print(f"Caracteres de las palabras: {letras}")

    # Conjunto: une los elementos y elimina automáticamente los duplicados.
    grupos = ({1, 2, 3}, [3, 4], (4, 5))
    numeros_unicos = {*grupo for grupo in grupos}
    print(f"Unión de grupos: {sorted(numeros_unicos)}")

    # Diccionario: combina mapas; si una clave se repite, gana el valor posterior.
    configuraciones = (
        {"region": "eu", "debug": False},
        {"region": "us", "debug": True, "timeout": 30},
    )
    configuracion = {**opciones for opciones in configuraciones}
    print(f"Configuración combinada: {configuracion}")

    # Generador: produce los elementos de forma perezosa, al consumirlos.
    bloques = ((10, 11), [12, 13], range(14, 16))
    valores = (*bloque for bloque in bloques)
    print(f"¿Es un generador?: {iter(valores) is valores}")
    print(f"Primer valor: {next(valores)}")
    print(f"Valores restantes: {list(valores)}")


if __name__ == "__main__":
    main()
```

```
Lista aplanada: [1, 2, 3, 4, 5, 6]
Caracteres de las palabras: ['s', 'o', 'l', 'l', 'u', 'n', 'a']
Unión de grupos: [1, 2, 3, 4, 5]
Configuración combinada: {'region': 'us', 'debug': True, 'timeout': 30}
¿Es un generador?: True
Primer valor: 10
Valores restantes: [11, 12, 13, 14, 15]
```

**Replaces:**

- `itertools.chain()` and `itertools.chain.from_iterable()`
- Nested comprehensions for flattening
- `functools.reduce()` for merging

##### 2.5. PEP 686: UTF-8 as Default Encoding

Python now uses **UTF-8 as the default text encoding** regardless of system locale:

```python
"""PEP 686: omitted text-file encodings now default to UTF-8."""

from pathlib import Path
from tempfile import TemporaryDirectory


def main() -> None:
    message = "Python 3.15 says: café, 你好, 🚀"

    with TemporaryDirectory() as directory:
        path = Path(directory) / "greeting.txt"
        # No encoding= argument: Python 3.15 uses UTF-8 regardless of locale.
        path.write_text(message)
        print(path.read_text())

    print("For reusable applications, still specify encoding='utf-8' explicitly.")


if __name__ == "__main__":
    main()
```

```python
# Before 3.15: encoding depended on system locale (problematic on Windows)
# Python 3.15: always UTF-8

with open("tmp.txt", "w") as f:
    print(f.encoding)  # utf-8 (always)
```

**Impact:**

- Most significant on Windows, where locale-dependent encoding caused issues
- Code that opens files without explicit `encoding=` argument may behave differently
- Audit code that relies on non-UTF-8 encodings before upgrading

##### 2.6. PEP 799: Profiling Package

A new `profiling` package with the **Tachyon** high-frequency statistical sampling profiler:

Profiling (perfilado) es medir cómo se comporta un programa mientras se ejecuta para encontrar qué funciones o partes consumen más tiempo. Sirve para decidir dónde optimizar, no para comprobar si el programa es correcto.
En Python 3.15, el PEP 799 organiza estas herramientas bajo profiling. Para empezar, puedes usar profiling.sampling —también conocido como Tachyon—, que toma muestras de las llamadas activas del programa periódicamente. Por defecto, toma aproximadamente 1.000 muestras por segundo y estima dónde se fue el tiempo; no cronometra cada llamada con exactitud.

```python
#  ejemplo_perfil.py

def sumar_cuadrados(cantidad: int) -> int:
    total = 0
    for numero in range(cantidad):
        total += numero * numero
    return total


def procesar() -> int:
    resultado = 0
    for _ in range(30):
        resultado += sumar_cuadrados(100_000)
    return resultado


if __name__ == "__main__":
    print(procesar())
```

Desde la terminal, ejecútalo bajo el perfilador:

```bash
python -m profiling.sampling ejemplo_perfil.py
```

El perfilador ejecuta el programa y muestra un informe. Si sumar_cuadrados aparece con muchas muestras, significa que el programa pasaba una parte importante del tiempo dentro de esa función; ahí sería un buen lugar para investigar posibles mejoras. Los valores son estimaciones estadísticas, así que pueden variar entre ejecuciones.  
También puedes pedir un gráfico interactivo:

```bash
python -m profiling.sampling run --flamegraph ejemplo_perfil.py
```

**Diferencia rápida**

- `profiling.sampling`: toma muestras de forma periódica; útil para detectar los puntos calientes con bajo impacto.
- `profiling.tracing`: registra eventos de llamadas y retornos; ofrece conteos precisos, pero suele añadir más sobrecarga.

_Aclaración_: el uso documentado de `profiling.sampling` es mediante comandos como los anteriores; no necesitas importar una función `start()` / `stop()` para este ejemplo. La herramienta requiere Python 3.15 o posterior.

```python
import profiling.sampling

# Profile a running process without restarting
profiling.sampling.start()
# ... run code ...
profiling.sampling.stop()
profiling.sampling.print_stats()
```

**Features:**

- Attaches to running processes without restarting
- Async-aware profiling with task-based stack reconstruction
- Opcode-level profiling for instruction-level analysis
- Multiple output formats

##### 2.7. PEP 831: Frame Pointers Enabled by Default

CPython is now built with frame pointers enabled by default, improving profiling and debugging performance.

##### 2.8. PEP 803: Stable ABI for Free-Threaded Builds

The stable ABI now supports free-threaded (no GIL) builds, enabling C extensions to work with free-threaded Python.

##### 2.9. PEP 829: Package Startup Configuration Files

New mechanism for package startup configuration via `pystartup.cfg` files.

##### 2.10. JIT Compiler Improvements

The experimental JIT compiler has been significantly upgraded:

- **7–8%** geometric mean performance improvement on x86-64 Linux
- **11–12%** speedup on AArch64 macOS

#### 3. PEP 8 — Style Guide for Python Code

PEP 8 is the official style guide. Key rules:

##### 3.1. Code Layout

**Indentation:** Use **4 spaces** per indentation level.

```python
# Correct
def my_function():
    if condition:
        do_something()

# Wrong (tabs)
def my_function():
→   if condition:
→→→   do_something()
```

**Line length:** Maximum **79 characters** for code, **72 characters** for docstrings and comments.

**Blank lines:**

- Two blank lines before top-level function and class definitions
- One blank line before method definitions inside classes

##### 3.2. Imports

```python
# Correct: separate lines
import os
import sys

# Correct: from imports
from subprocess import Popen, PIPE

# Wrong: multiple imports on one line
import sys, os
```

**Order:** Standard library → related third-party → local application.

##### 3.3. Naming Conventions

:link: :point_up:

| Type      | Convention              | Example         |
| --------- | ----------------------- | --------------- |
| Variables | `snake_case`            | `my_variable`   |
| Functions | `snake_case`            | `my_function()` |
| Classes   | `PascalCase`            | `MyClass`       |
| Constants | `UPPER_SNAKE_CASE`      | `MAX_SIZE`      |
| Modules   | `snake_case`            | `my_module.py`  |
| Private   | `_leading_underscore`   | `_internal_var` |
| Dunder    | `__double_underscore__` | `__init__`      |

##### 3.4. Whitespace

```python
# Correct
x = 1
y = 2
long_variable = x + y
result = my_function(x, y)

# Wrong
x=1
y =2
long_variable = x  +  y
result = my_function( x , y )
```

##### 3.5. Comments

```python
# Good: concise, explains why
x = x + 1  # Compensate for border

# Bad: obvious
x = x + 1  # Add 1 to x
```

##### 3.6. Type Hints (Modern Python)

```python
def greet(name: str, age: int = 0) -> str:
    """Return a greeting string."""
    return f"Hello {name}, age {age}"

# Union types
def process(value: str | int | None) -> bool:
    ...

# Generic types
from typing import List, Dict, Optional
items: List[str] = []
mapping: Dict[str, int] = {}
optional: Optional[str] = None
```

#### 4. Summary of Python 3.15 Changes

| Feature                     | PEP | Description                         |
| --------------------------- | --- | ----------------------------------- |
| Lazy imports                | 810 | `lazy import` defers module loading |
| `frozendict`                | 814 | Immutable, hashable dict type       |
| `sentinel`                  | 661 | Named placeholder values            |
| Unpacking in comprehensions | 798 | `*` and `**` in comprehensions      |
| UTF-8 default encoding      | 686 | UTF-8 regardless of locale          |
| Profiling package           | 799 | Tachyon sampling profiler           |
| Frame pointers              | 831 | Enabled by default                  |
| Stable ABI free-threaded    | 803 | C extensions for no-GIL builds      |
| Package startup config      | 829 | `pystartup.cfg` files               |
| JIT improvements            | —   | 7–12% performance gains             |
| TypedDict extra items       | 728 | TypedDict with typed extra items    |
| TypeForm annotation         | 747 | Annotating type forms               |
| Disjoint bases              | 800 | Disjoint bases in type system       |

Python 3.15 will receive bugfix updates for **2 years** and security updates for **5 years** (until approximately October 2031).

---

#### Tipos de datos

:link: :point_up:

1. **Numeric Types**: int, float, complex
2. **Sequence Types**: list, tuple, range
3. **Text Sequence** Type: str
4. **Binary Sequence** Types: bytes, bytearray, memoryview
5. **Set Types**: set, frozenset
6. **Mapping Type**: dict
7. **Boolean Type**: bool
8. **None Type**: None (This is a special type representing the absence of a value or a null value)

##### Formatos & f-strings

- :link: [pyformat.info](https://pyformat.info/)
- :link: [Python 3.15 Format String Syntax](https://docs.python.org/3.15/library/string.html#format-string-syntax)
- :link: [bairesdev.com/tools/strftime](https://bairesdev.com/tools/strftime)

###### String Literals and Formatting

Quotes and escape sequences are interpreted when Python creates a string literal. String formatting is a separate step: `.format()` fills replacement fields with values, while f-strings (covered below) evaluate expressions inside a string literal.

- `#` starts a comment in Python code when it is outside a string; it is ordinary text inside a string.
- `\n` inserts a newline and `\t` inserts a tab. For example, `"one\ntwo"` contains two lines.
- `\\` represents a literal backslash. A forward slash (`/`) does not need escaping; `//` is also Python's floor-division operator.
- Use matching quote styles or escape a quote: `'She said "hello".'` and `"She said \"hello\"."` both contain double quotes.
- A raw string such as `r"C:\Users\Mina\notes.txt"` keeps backslashes literal, which is convenient for Windows paths and regular expressions.
- A backslash at the end of a physical source line joins it to the next line without adding a newline. Triple-quoted strings preserve line breaks:

```py
joined = "first line \
continued on the same line"
multiline = """first line
second line"""
```

The source spelling `{{` and `}}` produces literal braces in `.format()` strings and f-strings. Single braces mark replacement fields:

```py
"{{status}}: {}".format("ready")
# '{status}: ready'
```

###### The `.format()` method

Call `.format()` on a string to fill its replacement fields. A field has the general shape `{field_name!conversion:format_spec}`; the field name can be empty, as in `{}`. The field identifies a value, the optional conversion changes how it is converted to text, and the optional format specification controls its display. The `!conversion` and `:format_spec` parts can be used independently or together.

**Automatic positional fields** are filled from arguments in order:

```py
"Hello, {}! You have {} new messages.".format("Mina", 3)
# 'Hello, Mina! You have 3 new messages.'
```

**Numbered fields** can select and repeat positional arguments:

```py
"{1}, {0}, {1}".format("tea", "coffee")
# 'coffee, tea, coffee'
```

**Named fields** use keyword arguments. Positional and named fields can also be combined:

```py
"{name} has {count:03d} messages".format(name="Ada", count=7)
# 'Ada has 007 messages'

"{} scored {score:.1f}".format("Mina", score=98.75)
# 'Mina scored 98.8'
```

Fields can access an argument's attribute or an item by key or index. For example, `{user[name]}` looks up the key `name` in the `user` mapping:

```py
"{user[name]} chose {0[1]}".format(["tea", "coffee"], user={"name": "Ada"})
# 'Ada chose coffee'
```

Use `!s`, `!r`, or `!a` before `:` to request `str()`, `repr()`, or `ascii()` conversion. `!r` is especially useful when debugging because it shows a value's representation:

```py
"Value: {!r}".format("hello")
# "Value: 'hello'"
```

The format specification follows `:`. Common options control alignment, fill, width, precision, grouping, and type:

```py
"|{:<8}|{:^8}|{:>8}|".format("left", "center", "right")
# '|left    | center |   right|'

"{:*^9}".format("cat")
# '***cat***'

"${:,.2f}".format(12345.678)
# '$12,345.68'

"{:08.2f}".format(12.5)
# '00012.50'

"{:.1%}".format(0.256)
# '25.6%'
```

Here `<`, `^`, and `>` mean left, center, and right alignment; `*` is the fill character; `08.2f` requests a width of 8, zero padding, and two digits after the decimal point; and `.1%` displays a percentage with one decimal place. The comma groups thousands, while `f` selects fixed-point notation.

Nested fields in a format specification are useful for values such as a width that is known only at runtime:

```py
"{value:>{width}.2f}".format(value=12.5, width=8)
# '   12.50'
```

To include literal braces in the result, double them as `{{` and `}}`; a single pair is a replacement field. Automatic numbering (`{}`) and manual positional numbering (`{0}`) cannot be mixed in the same format string. For the complete syntax and the full format-specification mini-language, see the [Python 3.15 documentation](https://docs.python.org/3.15/library/string.html#format-string-syntax).

###### Más conceptos y ejemplos de `.format()`

Una cadena de formato es una plantilla: el texto fuera de las llaves se copia tal cual y cada campo entre llaves selecciona un valor para insertar. El campo puede referirse a un argumento posicional (`{0}`), uno nombrado (`{nombre}`), un atributo (`{0.real}`) o un elemento (`{participantes[0]}`). A diferencia de un f-string, `.format()` no evalúa expresiones arbitrarias dentro de las llaves; calcula primero el resultado y pásalo como argumento.

**Acceder a atributos e índices:** después del argumento se puede usar un punto para obtener un atributo y corchetes para obtener un elemento:

```py
numero = 3 + 2j
'Parte real: {0.real:.1f}; parte imaginaria: {0.imag:.1f}'.format(numero)
# 'Parte real: 3.0; parte imaginaria: 2.0'

'Primer participante: {participantes[0]}'.format(participantes=['Ana', 'Luis'])
# 'Primer participante: Ana'
```

**Desempaquetar un diccionario:** `**` pasa sus pares clave-valor como argumentos nombrados, cuyos nombres deben coincidir con los campos:

```py
coordenadas = {'latitud': '37.24N', 'longitud': '-115.81W'}
'Coordenadas: {latitud}, {longitud}'.format(**coordenadas)
# 'Coordenadas: 37.24N, -115.81W'
```

**Mostrar números en distintas bases:** el signo `#` agrega el prefijo de la base, como `0x` para hexadecimal o `0b` para binario:

```py
'Decimal: {0:d}; hexadecimal: {0:#x}; binario: {0:#b}'.format(42)
# 'Decimal: 42; hexadecimal: 0x2a; binario: 0b101010'
```

**Elegir el ancho en tiempo de ejecución:** los campos anidados permiten construir parte de la especificación de formato con otro argumento. Se sustituyen antes de interpretar el formato exterior; solo se admite un nivel de anidamiento:

```py
'{valor:>{ancho}.2f}'.format(valor=12.5, ancho=8)
# '   12.50'
```

**Usar una conversión para depurar:** `!r` aplica `repr()` al valor antes de formatearlo, por lo que las comillas y caracteres especiales quedan visibles:

```py
'Nombre: {!r}'.format('Ana\nLuis')
# "Nombre: 'Ana\\nLuis'"
```

**Formato específico de un tipo:** los objetos `datetime` interpretan directivas de fecha y hora en la especificación de formato:

```py
from datetime import datetime

instante = datetime(2010, 7, 4, 12, 15, 58)
'{:%Y-%m-%d %H:%M:%S}'.format(instante)
# '2010-07-04 12:15:58'
```

Consulta la [documentación oficial de Python sobre la sintaxis de cadenas de formato](https://docs.python.org/3/library/string.html#format-string-syntax) para ver la gramática completa y las opciones de la mini-lengua de formato.

###### `%` formatting (legacy style)

The `%` operator is an older formatting style. New code will usually be clearer with `.format()` or f-strings.

_Positional - Strings or Numbers_

```py
"%s %s %s %s" % ("Hello", 12, 131.312, {'hello': 'sup'})
```

_Keyword / Dictionary_

```py
"%(first)s %(second)s" % {"first":"Hello", "second":"World"}
```

_Keywords_ (Also known as named placeholders)

```py
data = {'name': 'Hodor', 'email': 'holdthe@door.com'}
txt = 'Name: %(name)s\nEmail: %(email)s' % data
print(txt)
```

_Numbers, Floats & Decimals_

Number

```py
"%d" % (32)
```

or

```py
"%s" % (32)
```

Float

```py
"%f" % (32)
```

```py
pi = 3.14159265359
"%f" % (pi)
```

Limit to `n` decimal places. Replace `2` below with the number of decimal places to round to.

```py
pi = 3.14159265359
"%.2f" % (pi)
```

###### `f` Strings (aka `f-string`)

Prefix a string literal with `f` to evaluate expressions inside `{}`. Like `.format()`, f-strings support format specifications after `:`; for example, `:.2f` rounds a number for display to two decimal places.

_Strings or Number variables_

```py
first = "Hello"
second = "World"
third = 32.3122
f"{first} {second} {first.upper()} {third:.2f}"
```

_Dictionary_

```py
data = {'name': 'Hodor', 'email': 'holdthe@door.com'}
txt = f'Name: {data["name"]}\nEmail: {data["email"]}'
print(txt)
```

_Inline Math_

```py
hours = 21
seconds = 32
f"{hours} {seconds * 10} {seconds}"
```

_Inline Formatting_

```py
pi = 3.14159265359
f"{format(pi, '.2f')}"
```

Llamar a una función dentro de un `f-string`

```py
def greet(name):
    return f"Hello, {name}"

print(f"{greet('John')}, Welcome!")
```

Obtener los valores de un diccionario dentro de un `f-string`

```py
person = {'name': 'John', 'age': 30}
print(f"Name: {person['name']}, Age: {person['age']}")
```

Obtener los atributos de una clase dentro de un `f-string`

```py
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person('John', 30)
print(f"Name: {p.name}, Age: {p.age}")
```

Especificadores de formato en `f-string`

```py
from math import pi
print(f"Pi to two decimal places: {pi:.2f}")
```

Multiples lineas.

```py
name = "John"
age = 30
s = f"""
Name: {name}
Age: {age}
"""
print(s)
```

Campos anidados: puede anidar campos dentro de campos de reemplazo.

```py
import decimal

width = 10
precision = 4
value = decimal.Decimal("12.34567")
print(f"result: {value:{width}.{precision}}")

# result:      12.35
```

Formato de fechas.

```py
from datetime import datetime
now = datetime.now()
print(f"Current date and time: {now:%Y-%m-%d %H:%M:%S}")
```

#### @ Operador de multiplicación de matrices

:link: :point_up:

El operador `@` en Python representa la **multiplicación matricial**. Para entenderlo, conviene distinguirlo de la multiplicación normal.

**`*` frente a `@`**

En bibliotecas como NumPy, `*` multiplica los valores que están en las mismas posiciones. En cambio, `@` **combina filas de la primera matriz con columnas de la segunda y suma los productos**.

Por ejemplo, con estas matrices:

```python
A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]
```

El primer valor del resultado se calcula usando la primera fila de `A` y la primera columna de `B`:

```text
1 × 5 + 2 × 7 = 19
```

El resultado completo de `A @ B` sería:

```text
[[19, 22],
 [43, 50]]
```

No se calcula simplemente multiplicando cada casilla de `A` por la casilla correspondiente de `B`; eso es lo que hace `*` con arreglos de NumPy.

**¿Cuándo se puede multiplicar?**

El número de columnas de la primera matriz debe coincidir con el número de filas de la segunda. Por ejemplo, una matriz de tamaño `2 × 3` puede multiplicarse por una de tamaño `3 × 4`. El resultado tendrá tamaño `2 × 4`.

**Ejemplo con NumPy**

Las listas normales de Python no permiten usar `@` directamente. Con NumPy, sí:

```python
import numpy as np

A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

print(A @ B)
```

Esto imprime:

```text
[[19 22]
 [43 50]]
```

En cambio, `A * B` daría `[[5, 12], [21, 32]]`, porque multiplica los elementos correspondientes.

**¿Por qué existe `@`?**

Antes de Python 3.5 no había un operador dedicado a la multiplicación matricial. Se añadió en Python 3.5 para que expresiones matemáticas y científicas fueran más claras. El lenguaje define el operador, pero el tipo de dato debe implementarlo: por eso se usa habitualmente con NumPy u otras bibliotecas. En una clase propia, se puede definir mediante el método `__matmul__`.

**<ins>Como regla rápida: si quieres multiplicar matrices o arreglos con la operación de álgebra lineal, usa `@`; si quieres multiplicar valores elemento por elemento en NumPy, usa `*`.</ins>**

Ejemplo paso a paso: multiplicar matrices con `@`

Usaremos estas matrices:

```text
A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]
```

El resultado tendrá 2 filas y 2 columnas. Para calcular cada elemento, multiplicamos una fila de `A` por una columna de `B` y sumamos los productos.

1. **Primera fila, primera columna**: `1 × 5 + 2 × 7 = 19`
2. **Primera fila, segunda columna**: `1 × 6 + 2 × 8 = 22`
3. **Segunda fila, primera columna**: `3 × 5 + 4 × 7 = 43`
4. **Segunda fila, segunda columna**: `3 × 6 + 4 × 8 = 50`

Por tanto:

```text
A @ B = [[19, 22],
         [43, 50]]
```

```python
A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

resultado = [[0, 0],
             [0, 0]]

for fila in range(len(A)):
    for columna in range(len(B[0])):
        for k in range(len(B)):
            resultado[fila][columna] += A[fila][k] * B[k][columna]

print(resultado)
```

:point_down:

```bash
[[19, 22], [43, 50]]
```

**En Python con NumPy**

```python
import numpy as np

A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

resultado = A @ B
print(resultado)
```

La salida será:

```text
[[19 22]
 [43 50]]
```

Las listas normales de Python no implementan `@` por sí solas; en este ejemplo usamos arreglos de NumPy. En NumPy, `A * B` multiplicaría los valores correspondientes posición por posición, mientras que `A @ B` realiza la multiplicación matricial.

**Idea para recordar**

- `@`: combina filas y columnas, multiplicando y sumando.
- `*`: en NumPy, multiplica elemento por elemento.
- Para poder multiplicar dos matrices, el número de columnas de la primera debe coincidir con el número de filas de la segunda.

##### Uso de listas

Python y todos los lenguajes nos ofrecen constructos mucho más poderoso, haciendo que el desarrollo de nuestro software sea:

- Más sofisticado
- Más legible
- Más fácil de implementar
- Estos constructos se llaman Estructuras de Datos que nos permiten agrupar de distintas manera varios valores y elementos para poderlos manipular con mayor facilidad.

Las listas las vas a utilizar durante toda tu carrera dentro de la programación e ingeniería de Software.

Las listas son una secuencia de valores. A diferencia de los strings, las listas pueden tener cualquier tipo de valor. También, a diferencia de los strings, son mutables, podemos agregar y eliminar elementos.

En Python, las listas son referenciales. Una lista no guarda en memoria los objetos, solo guarda la referencia hacia donde viven los objetos en memoria

Se inician con `[]` o con la `built-in function list`.

Para copiar una lista a otra variable

```py
import copy

pais = ['Mexico', 'USA', 'Canada']
countries = None
countries = copy.copy(pais)

for country in countries:
    print(country)
```

23

#### Operadores con listas

Ahora que ya entiendes cómo funcionan las listas, podemos ver qué tipo de operaciones y métodos podemos utilizar para modificarlas, manipularlas y realizar diferentes tipos de cómputos con esta Estructura de Datos.

- El operador +(suma) concatena dos o más listas.
- El operador \*(multiplicación) repite los elementos de la misma lista tantas veces los queramos multiplicar

Solo podemos utilizar +(suma) y \*(multiplicación).

Las listas tienen varios métodos que podemos utilizar.

1. `append(x)`: nos permite añadir elementos a listas. Cambia el tamaño de la lista.
2. `buffer_info()`: Returns a tuple representing the address in which array is stored and number of elements in it.
3. `byteswap()`: Byteswap all the items of the array.
4. `count(x)`: Returns the number of occurrences of x in the array.
5. `extend(iterable)`: Appends items from iterable to the end of the array.
6. `frombytes(s)`: Appends items from the string, interpreting the string as an array of machine values.
7. `fromfile(f, n)`: Reads n items (as machine values) from the file object f and appends them to the end of the array.
8. `fromlist(list)`: Appends items from the list.
9. `fromunicode(s)`: Extends this array with data from the given unicode string.
10. `index(x)` / `index(x[, start[, end]])`: Returns the smallest i such that i is the index of the first occurrence of x in the array.
11. `insert(i, x)`: Inserts a new item x into the array before position i.
12. `pop([i])`: nos permite sacar el último elemento de la lista. También recibe un índice y esto nos permite elegir qué elemento queremos eliminar.
13. `remove(x)`: nos permite es pasarle un valor para que Python compare internamente los valores y determina cuál de ellos hace match o son iguales para eliminarlos.
14. `reverse()`: Reverse the order of the items in the array.
15. `tofile(f)`: Write all items (as machine values) to the file object f.
16. `tolist()`: Convert the array to an ordinary list with the same items.
17. `tounicode()`: Convert the array to a unicode string. The array must be a unicode type array; otherwise a ValueError is raised.
18. `sort()` / `sort(key=None, reverse=False)`: modifica la propia lista y ordenarla de mayor a menor. Existe otro método llamado `sorted`, que también ordena la lista, _pero genera una nueva instancia de la lista_.
19. `del list[index]`: nos permite eliminar elementos vía índices, funciona con slices
20. `clear()`: Removes all items from the list.
21. `copy()`: Returns a copy of the list

Ejemplos de **append** y como unir dos listas

```py
list1 = [1,2,3]
list2 = [4,5,6]
list1.append(list2)
list1
Out: [1, 2, 3, [4, 5, 6]]
```

```py
list1 = [1,2,3]
list2 = [4,5,6]
list1.extend(list2)
list1
Out: [1, 2, 3, 4, 5, 6]
```

```py
list1 = [1,2,3]
list2 = [4,5,6]
list1 += list2
list1
Out: [1, 2, 3, 4, 5, 6]
```

```py
list1 = [1,2,3]
list2 = [4,5,6]
list3 = [*list1, *list2]
list3
Out: [1, 2, 3, 4, 5, 6]
```

```py
# append
import array

arr = array.array('i', [1, 2, 3])
arr.append(4)
print(arr)  # array('i', [1, 2, 3, 4])

# buffer_info()
print(arr.buffer_info())  # Returns a tuple (address, length)
# (140118562803088, 3)

# byteswap()
arr.byteswap()
print(arr)  # array('i', [16777216, 33554432, 50331648, 67108864])

# count(x)
print(arr.count(16777216))  # 1

# extend(iterable)
arr.extend([5, 6, 7])
print(arr)  # array('i', [16777216, 33554432, 50331648, 67108864, 5, 6, 7])

# frombytes(s)
arr.frombytes(b'\x08\x00\x00\x00')
print(arr)  # array('i', [16777216, 33554432, 50331648, 67108864, 5, 6, 7, 8])

# fromfile(f, n) - Reads from a file
# fromlist(list)
arr.fromlist([9, 10])
print(arr)  # array('i', [16777216, 33554432, 50331648, 67108864, 5, 6, 7, 8, 9, 10])

# fromunicode(s) - Only applicable for unicode arrays
# index(x)
print(arr.index(16777216))  # 0

# insert(i, x)
arr.insert(0, 0)
print(arr)  # array('i', [0, 16777216, 33554432, 50331648, 67108864, 5, 6, 7, 8, 9, 10])

# pop([i])
print(arr.pop())  # 10
print(arr)  # array('i', [0, 16777216, 33554432, 50331648, 67108864, 5, 6, 7, 8, 9])

# remove(x)
arr.remove(0)
print(arr)  # array('i', [16777216, 33554432, 50331648, 67108864, 5, 6, 7, 8, 9])

# reverse()
arr.reverse()
print(arr)  # array('i', [9, 8, 7, 6, 5, 67108864, 50331648, 33554432, 16777216])

# tofile(f) - Escribe a un archivo
# tolist()
print(arr.tolist())  # [9, 8, 7, 6, 5, 67108864, 50331648, 33554432, 16777216]

# tounicode() - Solo se aplica a arreglos unicode
# sort() - Not a method of array, but can use sorted function
print(sorted(arr))  # [5, 6, 7, 8, 9, 16777216, 33554432, 50331648, 67108864]

# del list[index]
del arr[0]
print(arr)  # array('i', [8, 7, 6, 5, 67108864, 50331648, 33554432, 16777216])

# clear() - No es un método de arrays, pero se puede usar slicing para limpiar el array
del arr[:]
print(arr)  # array('i')

# copy() - No es un método de arrays, pero se puede usar slicing para copiar el array
arr = array.array('i', [1, 2, 3])
arr_copy = arr[:]
print(arr_copy)  # array('i', [1, 2, 3])
```

24

#### Diccionarios

Los diccionarios se conocen con diferentes nombres a lo largo de los lenguajes de programación como HashMaps, Mapas, Objetos, etc. En Python se conocen como Diccionarios.

Un diccionario es similar a una lista sabiendo que podemos acceder a través de un indice, pero en el caso de las listas este índice debe ser un número entero. Con los diccionarios puede ser cualquier objeto, normalmente los verán con strings para ser más explícitos, pero funcionan con muchos tipos de llaves…

Un diccionario es una asociación entre llaves(keys) y valores(values) y la referencia en Python es muy precisa. Si abres un diccionario verás muchas palabras y cada palabra tiene su definición.

Para iniciar un diccionario se usa `{}` o con la función `dict`

Estos también tienen varios métodos. Siempre puedes usar la función dir para saber todos los métodos que puedes usar con un objeto.

Si queremos ciclar a lo largo de un diccionario tenemos las opciones:

- `keys`: nos imprime una lista de las llaves
- `values` nos imprime una lista de los valores
- `items`. nos manda una lista de tuplas de los valores

1. `clear()`: Elimina todos los elementos del diccionario.
2. `copy()`: Devuelve una copia superficial del diccionario.
3. `fromkeys(seq[, v])`: Devuelve un nuevo diccionario con claves de seq y valor igual a v (por defecto es None).
4. `get(key[,d])`: Devuelve el valor de la clave. Si la clave no existe, devuelve d (por defecto es None).
5. `items()`: Devuelve un nuevo objeto de los elementos del diccionario en formato (clave, valor).
6. `keys()`: Devuelve un nuevo objeto de las claves del diccionario.
7. `pop(key[,d])`: Elimina el elemento con la clave y devuelve su valor o d si la clave no se encuentra. Si d no se proporciona y la clave no se encuentra, se genera un KeyError.
8. `popitem()`: Elimina y devuelve un elemento arbitrario (clave, valor). Genera KeyError si el diccionario está vacío.
9. `setdefault(key[,d])`: Devuelve el valor correspondiente si la clave está en el diccionario. Si no, inserta la clave con un valor de d y devuelve d (por defecto es None).
10. `update([other])`: Actualiza el diccionario con los pares clave/valor de other, sobrescribiendo las claves existentes.
11. `values()`: Devuelve un nuevo objeto de los valores del diccionario.

Los diccionarios en Python no tienen atributos específicos, pero sí tienen algunos atributos especiales disponibles para todos los objetos de Python:

- `__doc__`: La cadena de documentación de la clase, o None si no está definida.
- `__class__`: El tipo del objeto.
- `__dict__`: El espacio de nombres que soporta atributos de función arbitrarios.
- `__dir__()`: Devuelve una lista de atributos válidos para el objeto.
- `__sizeof__()`: Devuelve el tamaño del objeto en memoria, en bytes.

Aquí tienes un ejemplo de cómo usar algunos de estos métodos:

```py
# Crear un diccionario
dict1 = {"name": "John", "age": 30, "city": "New York"}

# Usar el método get
print(dict1.get("name", "Valor_si_no_se_encuentra"))  # Salida: John

# Usar el método keys
print(dict1.keys())  # Salida: dict_keys(['name', 'age', 'city'])

# Usar el método values
print(dict1.values())  # Salida: dict_values(['John', 30, 'New York'])

# Usar el método items
print(dict1.items())  # Salida: dict_items([('name', 'John'), ('age', 30), ('city', 'New York')])

# Usar el método update
dict1.update({"country": "USA"})
print(dict1)  # Salida: {'name': 'John', 'age': 30, 'city': 'New York', 'country': 'USA'}

# Usar el método pop
dict1.pop("city")
print(dict1)  # Salida: {'name': 'John', 'age': 30, 'country': 'USA'}

# Usar el método clear
dict1.clear()
print(dict1)  # Salida: {}
```

#### JSON

|      Method       |          Description           |
| :---------------: | :----------------------------: |
|  JSONDecodeError  |                                |
|    JSONDecoder    |                                |
|    JSONEncoder    |                                |
|     `__all__`     |                                |
|   `__author__`    |                                |
|  `__builtins__`   |                                |
|   `__cached__`    |                                |
|     `__doc__`     |                                |
|    `__file__`     |                                |
|   `__loader__`    |                                |
|    `__name__`     |                                |
|   `__package__`   |                                |
|    `__path__`     |                                |
|    `__spec__`     |                                |
|   `__version__`   |                                |
| \_default_decoder |                                |
| \_default_encoder |                                |
|      codecs       |                                |
|      decoder      |                                |
|  detect_encoding  |                                |
|       dumps       | encoded string writing on file |
|       dumps       |    encoding to JSON objects    |
|      encoder      |                                |
|       load        |  Decode while JSON file read   |
|       loads       |     Decode the JSON string     |
|      scanne       |                                |

**Python to JSON (Encoding)**  
La librería `json` de python realiza las siguientes traducciones de python a objetos de`json` de manera predeterminada.

|       Python       |     JSON      |
| :----------------: | :-----------: |
|        dict        |    Object     |
|        list        |     Array     |
|      unicode       |    String     |
| number – int, long | number – int  |
|       float        | number – real |
|        True        |     True      |
|        None        |     Null      |

**JSON dumps() en Python**  
El método `json.dumps()` convierte un diccionario de python a `json` formato de cadena(string)

Sintaxis `json.dumps()`

```py
json.dumps(
    obj,
    *,
    skipkeys=False,
    ensure_ascii=True,
    check_circular=True,
    allow_nan=True,
    cls=None,
    indent=None,
    separators=None,
    default=None,
    sort_keys=False
)
```

- `obj`: The Python object that you want to convert to a JSON string.
- `skipkeys`: _optional_ A boolean indicating whether to skip keys that are not JSON serializable (default False).
- `ensure_ascii`: _optional_ A boolean indicating whether to encode non-ASCII characters as UTF-8 (default True).
- `check_circular`: _optional_ A boolean indicating whether to check for circular references (default True).
- `allow_nan`: _optional_ A boolean indicating whether to allow NaN, Infinity, and -Infinity values (default True).
- `cls`: _optional_ A class used to serialize objects that are not JSON serializable (default None).
- `indent`: _optional_ The number of spaces to use for indentation (default None).
- `separators`: _optional_ A tuple specifying the separators to use for the JSON string (default (',', ':')).
- `default`: _optional_ A function used to convert non-serializable objects to a serializable object (default None).
- `sort_keys`: _optional_ A boolean indicating whether to sort the keys of the dictionary (default False).

```py
x = {
  "name": "Ken",
  "age": 45,
  "married": True,
  "children": ("Alice","Bob"),
  "pets": ['Dog'],
  "cars": [
    {"model": "Audi A1", "mpg": 15.1},
    {"model": "Zeep Compass", "mpg": 18.1}
  ]
}
```

Ocupando `json.dumps()`

```py
x_json = json.dumps(x, sort_keys=True)
```

👇

```py
'{"age": 45, "cars": [{"model": "Audi A1", "mpg": 15.1}, {"model": "Zeep Compass", "mpg": 18.1}], "children": ["Alice", "Bob"], "married": true, "name": "Ken", "pets": ["Dog"]}'
```

**JSON to Python (Decoding)**

La decodificación(decoding) de cadenas JSON se hacen con los métodos incorporados `json.loads()` y `json.load()`.  
La siguiente tabla muestra la traducción de los objetos de _JSON_ a python que ayudan a realizar la decodificación.

|     JSON      |       Python       |
| :-----------: | :----------------: |
|    Object     |        dict        |
|     Array     |        list        |
|    String     |      unicode       |
| number – int  | number – int, long |
| number – real |       float        |
|     True      |        True        |
|     False     |       False        |
|     Null      |        None        |

Por ejemplo `json.loads()` y `json.load()`

Sintaxis `json.loads()`

```py
json.loads(
    json_string, *,
    cls=None,
    object_hook=None,
    parse_float=None,
    parse_int=None,
    parse_constant=None,
    object_pairs_hook=None,
    **kw
)
```

- `json_string`: The JSON string that you want to parse and convert into a Python object.
- `cls`: _An optional_ argument that can be used to specify a custom class for JSON decoding. If specified, it must be a subclass of json.JSONDecoder.
- `object_hook`: _An optional_ function that can be used to modify the Python object generated from the JSON data. The function takes a dictionary as its argument and returns a modified dictionary. The modified dictionary is then used to create the Python object. This can be useful if you want to convert JSON objects to custom Python objects.
- `parse_float`: _An optional_ function that can be used to parse floating-point numbers. If specified, it must take a string as its argument and return a floating-point number.
- `parse_int`: _An optional_ function that can be used to parse integer numbers. If specified, it must take a string as its argument and return an integer number.
- `parse_constant`: _An optional_ function that can be used to parse constant values (true, false, and null) in the JSON data. If specified, it must take a string as its argument and return a Python object.
- `object_pairs_hook`: _An optional_ function that can be used to modify the Python object generated from the JSON data. The function takes a list of (key, value) pairs as its argument and returns a modified dictionary. The modified dictionary is then used to create the Python object. This can be useful if you want to convert JSON objects to custom Python objects.
- `**`kw: Any additional keyword arguments that are passed to json.loads() are forwarded to the json.JSONDecoder constructor.

👀 Serialización de clases de Python hacia y desde JSON directamente(_Serializing Python Classes To and From JSON Directly_)

```py
import json

class Restaurant:
    """demonstrates adding to_json and from_json methods to a custom class"""

    def __init__(self, name: str, distance: float, favorite: bool):
        self.name = name
        self.distance = distance
        self.favorite = favorite

    def __repr__(self):
        return f'Restaurant(name="{self.name}", distance={self.distance}, favorite={self.favorite})'

    def to_json(self):
        return json.dumps({
            'name': self.name,
            'distance': self.distance,
            'favorite': self.favorite,
        })

    @classmethod
    def from_json(cls, json_str: str):
        dct = json.loads(json_str)
        return cls(**dct)

# Basic test
bean = Restaurant("Bean Vegan Cuisine", 9.1, True)
print(f"Object:  {bean}")  # 👉 Object:  Restaurant(name="Bean Vegan Cuisine", distance=9.1, favorite=True)
print(f"JSON version: {bean.to_json()}")   # 👉 JSON version: {"name": "Bean Vegan Cuisine", "distance": 9.1, "favorite": true}
bean2 = Restaurant.from_json(bean.to_json())
print(f"Reloaded Object:  {bean2}")  # 👉 Reloaded Object:  Restaurant(name="Bean Vegan Cuisine", distance=9.1, favorite=True)
```

Sintaxis `json.load()`

```py
json.load(
    fp,
    *,
    cls=None,
    object_hook=None,
    parse_float=None,
    parse_int=None,
    parse_constant=None,
    object_pairs_hook=None,
    **kw
)
```

- `fp`: The file object that contains the JSON data that you want to parse and convert into a Python object.
- `cls`: _An optional_ argument that can be used to specify a custom class for JSON decoding. If specified, it must be a subclass of json.JSONDecoder.
- `object_hook`: _An optional_ function that can be used to modify the Python object generated from the JSON data. The function takes a dictionary as its argument and returns a modified dictionary. The modified dictionary is then used to create the Python object. This can be useful if you want to convert JSON objects to custom Python objects.
- `parse_float`: _An optional_ function that can be used to parse floating-point numbers. If specified, it must take a string as its argument and return a floating-point number.
- `parse_int`: _An optional_ function that can be used to parse integer numbers. If specified, it must take a string as its argument and return an integer number.
- `parse_constant`: _An optional_ function that can be used to parse constant values (true, false, and null)

Example

Archivo `json.data`

```py
{
    "name": "John Doe",
    "age": 35,
    "email": "johndoe@example.com"
}
```

Se lee el archivo con `json.load()` en un diccionario de python

```py
import json

with open('data.json') as f:
    data = json.load(f)

print(data) # 👉 {'name': 'John Doe', 'age': 35, 'email': 'johndoe@example.com'}
```

Asi es como se accesa a los datos del diccionario.

```py
print(data['name'])  # 👉 'John Doe'
print(data['age'])   # 👉 35
print(data['email']) # 👉 'johndoe@example.com'
```

```py
import json

# Example JSON data as a string
json_string = '{"name": "John Smith", "age": 35, "is_student": false}'

# Using json.loads() to load the JSON string into a Python dictionary
json_dict = json.loads(json_string)
# 👉 {"name": "John Smith", "age": 35, "is_student": false}

# Accessing the data in the dictionary
print(json_dict['name'])        # 👉 John Smith
print(json_dict['age'])         # 👉 35
print(json_dict['is_student'])  # 👉 False

# Example JSON data in a file
with open('example.json', 'r') as f:
    # Using json.load() to load the JSON data from the file into a Python dictionary
    json_dict_from_file = json.load(f)

# Accessing the data in the dictionary
print(json_dict_from_file['name'])        # 👉 John Smith
print(json_dict_from_file['age'])         # 👉 35
print(json_dict_from_file['is_student'])  # 👉 False
```

26

#### Tuplas y conjuntos

Tuplas(tuples) son iguales a las listas, la única diferencia es que son _inmutables_, la diferencia con los strings es que pueden recibir muchos tipos valores. Son una serie de valores separados por comas, casi siempre se le agregan paréntesis para que sea mucho más legible.

Para poderla inicializar utilizamos la función tuple.

Uno de sus usos muy comunes es que cuando queremos regresar más de un valor en nuestra función.

```py
return (students, teachers)
```

Una de las características de las Estructuras de Datos es que cada una de ellas nos sirve para algo especifico. No existe en programación una navaja suiza que nos sirva para todos. Los mejores programas son aquellos que utilizan la herramienta correcta para el trabajo correcto.

Conjuntos(_sets_) nacen de la teoría de conjuntos. Son una de las Estructuras más importantes y se parecen a las listas, podemos añadir varios elementos a los conjuntos, _pero no pueden existir elementos duplicados_. _A diferencia de los_tuples_podemos agregar y eliminar, son mutables_.

Los sets se pueden inicializar con la función `set`. Una recomendación es inicializarlos con esta función para no causar confusión con los diccionarios.

- `add` nos sirve añadir elementos.
- `remove` nos permite eliminar elementos.

27

### Módulo Collections

- :link: [collections — Container datatypes](https://docs.python.org/3/library/collections.html)

El módulo collections nos brinda un conjunto de objetos primitivos que nos permiten extender el comportamiento de las built-in collections que poseé Python y nos otorga estructuras de datos adicionales. Por ejemplo, si queremos extender el comportamiento de un diccionario, podemos extender la clase UserDict; para el caso de una lista, extendemos UserList; y para el caso de strings, utilizamos UserString.

1. `namedtuple()` factory function for creating tuple subclasses with named fields
   - Los métodos adicionales para una namedtuple son los mismos que para una tupla regular, incluyendo pero no limitado a `count()` y `index()`.
2. `deque` list-like container with fast appends and pops on either end
   - Los métodos adicionales incluyen `append()`, `appendleft()`, `clear()`, `copy()`, `count()`, `extend()`, `extendleft()`, `pop()`, `popleft()`, `remove()`, `reverse()` y `rotate()`.
3. `ChainMap` dict-like class for creating a single view of multiple mappings
   - Los métodos adicionales incluyen `new_child()`, `parents()`, `maps()`, `keys()`, `values()`, `items()`, `pop()`, `popitem()`, `clear()`, `update()` y `get()`.
4. `Counter` dict subclass for counting hashable objects
   - Los métodos adicionales incluyen `elements()`, `most_common()`, `subtract()`, `update()`, `items()`, `keys()`, `values()`, `get()`, `pop()`, `popitem()`, `clear()` y `copy()`.
5. `OrderedDict` dict subclass that remembers the order entries were added
   - Los métodos adicionales incluyen `popitem()`, `move_to_end()`, `update()`, `keys()`, `values()`, `items()`, `get()`, `pop()`, `clear()` y `copy()`.
6. `defaultdict` dict subclass that calls a factory function to supply missing values
   - Los métodos adicionales son los mismos que para un diccionario regular, incluyendo pero no limitado a `update()`, `keys()`, `values()`, `items()`, `get()`, `pop()`, `popitem()`, `clear()`, `copy()`
7. `UserDict` wrapper around dictionary objects for easier dict subclassing
8. `UserList` wrapper around list objects for easier list subclassing
9. `UserString` wrapper around string objects for easier string subclassing

a. `namedtuple()`: Se utiliza cuando quieres crear una tupla con campos nombrados. Esto puede hacer que tu código sea más auto-documentado. Se pueden utilizar donde se utilizan las tuplas regulares, y añaden la capacidad de acceder a los campos por nombre en lugar de por posición de índice.  
b. `deque`: Se utiliza cuando necesitas una estructura de cola, es decir, quieres añadir y eliminar elementos de manera eficiente desde ambos extremos del contenedor. Es ideal para mantener una 'ventana deslizante' de los últimos N elementos.  
c. `ChainMap`: Se utiliza para combinar varios diccionarios o mapeos. Devuelve una lista de diccionarios. Es ideal cuando quieres buscar a través de varios diccionarios como un solo mapeo.  
d. `Counter`: Es una subclase de diccionario para contar objetos hashables. Es una colección donde los elementos se almacenan como claves de diccionario y sus recuentos se almacenan como valores de diccionario.  
e. `OrderedDict`: Es una subclase de diccionario que recuerda el orden en que se añadieron las entradas. Si necesitas mantener el orden de inserción de las claves, esta es la herramienta ideal.  
f. `defaultdict`: Es una subclase de diccionario que llama a una función de fábrica para suministrar valores faltantes. Se utiliza cuando el valor de cada elemento debe empezar con un valor predeterminado.  
g. `UserDict`: Es un envoltorio alrededor de los objetos de diccionario para facilitar la subclasificación de diccionarios. Es útil cuando quieres crear tu propio diccionario con alguna funcionalidad modificada o adicional.  
h. `UserList`: Es un envoltorio alrededor de los objetos de lista para facilitar la subclasificación de listas. Es útil cuando quieres crear tu propia lista con alguna funcionalidad modificada o adicional.  
i. `UserString`: Es un envoltorio alrededor de los objetos de cadena para facilitar la subclasificación de cadenas. Es útil cuando quieres crear tu propia cadena con alguna funcionalidad modificada o adicional.

##### UserDict

```py
from collections import UserDict

# Define a custom dictionary by extending UserDict
class MyDict(UserDict):
    def __missing__(self, key):
        return f"{key} not found"

# Create an instance of MyDict
my_dict = MyDict({'a': 1, 'b': 2})

# Access keys
print(my_dict['a'])  # Output: 1
print(my_dict['c'])  # Output: c not found
```

##### UserList

```py
from collections import UserList

# Define a custom list by extending UserList
class MyList(UserList):
    def __len__(self):
        return f"Custom length: {super().__len__()}"

# Create an instance of MyList
my_list = MyList([1, 2, 3])

# Get length
print(len(my_list))  # Output: Custom length: 3
```

##### UserString

```py
from collections import UserString

# Define a custom string by extending UserString
class MyString(UserString):
    def upper(self):
        return f"Custom upper: {super().upper()}"

# Create an instance of MyString
my_string = MyString("hello")

# Call upper method
print(my_string.upper())  # Output: Custom upper: HELLO
```

##### Counter

```py
from collections import Counter

# Create a Counter
c = Counter(['a', 'b', 'c', 'a', 'b', 'b'])

# Access counts
print(c['a'])  # 2
print(c['b'])  # 3
print(c['c'])  # 1
```

```py
from collections import Counter

list = [1,2,3,4,1,2,6,7,3,8,1]
Counter(list)
Counter({1: 3, 2: 2, 3: 2, 4: 1, 6: 1, 7: 1, 8: 1})
```

```py
from collections import Counter

list = [1,2,3,4,1,2,6,7,3,8,1]
cnt = Counter(list)
print(cnt[1])

# 3
```

Counter tiene tres funciones adicionales.

1. Elements
2. Most_common([n])
3. Subtract([interable-or-mapping])

_elements()_

```py
from collections import Counter

cnt = Counter({1:3,2:4})
print(list(cnt.elements()))

# [1, 1, 1, 2, 2, 2, 2]
```

_most_common()_

```py
from collections import Counter

list = [1,2,3,4,1,2,6,7,3,8,1]
cnt = Counter(list)
print(cnt.most_common())

# [(1, 3), (2, 2), (3, 2), (4, 1), (6, 1), (7, 1), (8, 1)]
```

_subtract_

```py
from collections import Counter

cnt = Counter({1:3,2:4})
deduct = {1:1, 2:2}
cnt.subtract(deduct)
print(cnt)
# Output:
Counter({1: 2, 2: 2})
```

##### defaultdict

Crear diccionarios con el constructor `defaultdict()`

```py
from collections import defaultdict

# Create a defaultdict with list as default factory
dd = defaultdict(list)
# dd = defaultdict(list)

# Access a non-existent key
print(dd['a'])  # Output: []

# Add a value to 'a'
dd['a'].append(1)
print(dd['a'])  # Output: [1]
```

```py
from collections import defaultdict

nums = defaultdict(int)
nums['one'] = 1
# -
print(nums)
# Output:
defaultdict(<class 'int'>, {'one': 1, 'two': 2})
# -
print(nums['two'])
# Output:
2
```

```py
from collections import defaultdict

count = defaultdict(int)
names_list = "Mike John Mike Anna Mike John John Mike Mike Britney Smith Anna Smith".split()
for names in names_list:
    count[names] +=1
print(count)
# Output:
defaultdict(<class 'int'>, {'Mike': 5, 'Britney': 1, 'John': 3, 'Smith': 2, 'Anna': 2})
```

##### OrderedDict

Ordenar diccionario(s)

```py
from collections import OrderedDict

# Create an OrderedDict
od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3

# Print items in order
for key, value in od.items():
    print(key, value)
# Output:
# a 1
# b 2
# c 3
```

```py
from collections import OrderedDict

od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3
print(od)
# Output:
OrderedDict([('a', 1), ('b', 2), ('c', 3)])
```

```py
for key, value in od.items():
    print(key, value)
# Output
a 1
b 2
c 3
```

##### deque

```py
from collections import deque

# Create a deque
d = deque([1,2,3,4,5])
# d = deque([1,2,3,4,5])

# Append to the right
d.append(6)
print(d)  # Output: deque([1, 2, 3, 4, 5, 6])

# Append to the left
d.appendleft(0)
print(d)  # Output: deque([0, 1, 2, 3, 4, 5, 6])
```

```py
from collections import deque

list = ["a","b","c"]
deq = deque(list)
print(deq)
# Output
deque(['a', 'b', 'c'])
```

```py
deq.append("d")
deq.appendleft("e")
print(deq)deque
# Output
deque(['e', 'a', 'b', 'c', 'd'])
```

```py
deq.pop()
deq.popleft()
print(deq)
# Output
deque(['a', 'b', 'c'])
```

```py
from collections import deque

list = ["a","b","c"]
deq = deque(list)
print(deq)
print(deq.clear())
# Output
deque(['a', 'b', 'c'])
None
```

```py
from collections import deque

list = ["a","b","c"]
deq = deque(list)
print(deq.count("a"))
# Output
1
```

##### ChainMap

```py
from collections import ChainMap

dict1 = { 'a' : 1, 'b' : 2 }
dict2 = { 'c' : 3, 'b' : 4 }
chain_map = ChainMap(dict1, dict2)
print(chain_map.maps)
# Output
[{'b': 2, 'a': 1}, {'c': 3, 'b': 4}]
```

```py
dict2['c'] = 5
print(chain_map.maps)
# Output
[{'a': 1, 'b': 2}, {'c': 5, 'b': 4}]
```

```py
from collections import ChainMap

dict1 = { 'a' : 1, 'b' : 2 }
dict2 = { 'c' : 3, 'b' : 4 }
chain_map = ChainMap(dict1, dict2)
print (list(chain_map.keys()))
print (list(chain_map.values()))
# Output
['b', 'a', 'c']
[2, 1, 3]
```

```py
from collections import ChainMap

dict3 = {'e' : 5, 'f' : 6}
new_chain_map = chain_map.new_child(dict3)
print(new_chain_map)
# Output
ChainMap({'f': 6, 'e': 5}, {'a': 1, 'b': 2}, {'b': 4, 'c': 3})
```

##### `namedtuple()`

Con `namedtuple()` es posible generar clases, los atributos del objeto son de lectura.

```py
from collections import namedtuple

# Define a namedtuple type 'Person' with fields 'name' and 'age'
Person = namedtuple('Person', ['name', 'age'])

# Create an instance of Person
bob = Person(name="Bob", age=30)

# Access the fields
print(bob.name)  # Output: Bob
print(bob.age)   # Output: 30
```

```py
from collections import namedtuple

Student = namedtuple('Student', 'fname, lname, age')
s1 = Student('John', 'Clarke', '13')
print(s1)
print(s1.fname)
```

```py
# Output
Jhon
Student(fname='John', lname='Clarke', age='13')
```

```py
from collections import namedtuple

Setting = namedtuple("Setting", ['port', 'name', 'alias'])
setting = Setting(3000, 'Rails', 'RoR')
print(setting)
# Output
Setting(port=3000, name='Rails', alias='RoR')
```

Valores por default con `namedtuple()`, en Python los valores por default se asignan de izquierda a derecha.

```py
from collections import namedtuple

Setting = namedtuple("Setting", ['port', 'name', 'alias'], defaults=('No Name', 'No Alias'))
```

Se asigna al parámetro `port` un valor.

```py
setting = Setting(port=3000)
print(setting.port)
# Output
3000
print(setting.name)
# Output
'No Name'
print(setting.alias)
# Output
'No Name'
```

Clase `Setting` definida.

```py
print(setting)
# Output
Setting(port=3000, name='No Name', alias='No Alias')
```

Creando `namedtuple` usando una lista.

```py
s2 = Student._make(['Adam','joe','18'])
print(s2)
# Output
Student(fname='Adam', lname='joe', age='18')
```

**Métodos y atributos del objeto**  
Por ejemplo, si queremos conocer todos los _atributos_ que posee un objeto

```py
from collections import namedtuple

Setting = namedtuple("Setting", ['port', 'name', 'alias'], defaults=('No Name', 'No Alias'))

Setting._fields
# Output
('port', 'name', 'alias')

Retornar una tupla de strings con cada uno de los atributos que posee dicho objeto.
```

Si lo que deseamos es convertir nuestro objeto a un diccionario, y después se puede serializar como un objeto JSON.

```py
from collections import namedtuple

Doctor = namedtuple("Medico", ['Nombre', 'Especialidad', 'Telefono'])
doctor = Doctor("Nombre Doc", "Corazon", 4359876432)
# --
Doctor._fields
('Nombre', 'Especialidad', 'Telefono')
# --
doctor.Nombre
'Nombre Doc'

doctor.Especialidad
'Corazon'

doctor.Telefono
4359876432
# --
doctor._asdict()
{'Nombre': 'Nombre Doc', 'Especialidad': 'Corazon', 'Telefono': 4359876432}
# --

```

Con el método `_replace()` se crea una nueva instancia a partir del objeto original con la posibilidad de modificar algunos de sus atributos.

```py
doctor_1 = doctor._replace(Especialidad="Pulmones")
print(doctor_1)
# Output
Medico(Nombre='Nombre Doc', Especialidad='Pulmones', Telefono=4359876432)
# --
doctor_1._asdict()
# Output
{'Nombre': 'Nombre Doc', 'Especialidad': 'Pulmones', 'Telefono': 4359876432}
```

Creando una nueva instancia usando una instancia existente

```py
s2 = s1._asdict()
print(s2)
# Output
OrderedDict([('fname', 'John'), ('lname', 'Clarke'), ('age', '13')])
```

Cambiando valores con la funcion \_replace()

```py
s2 = s1._replace(age='14')
print(s1)
print(s2)
# Output
Student(fname='John', lname='Clarke', age='13')
Student(fname='John', lname='Clarke', age='14')
```

29

### List comprenhensions

- :link: :snake: [Data Structures](https://docs.python.org/3/tutorial/datastructures.html)

![List comprehension](imgs/list_comprenhensions_0.png "List comprehension")

![List comprehension](imgs/list_comprenhensions_1.png "Explanation of a simple list comprehension that output square of each input variable")

![List comprehension](imgs/list_comprenhensions_2.png "List Comprehension with Filtering Condition")

List
[_element_ `for` _element_ `in` element_list `if` _element_meets_conditions_]

```py
[element for element in element_list if element_meets_conditions]

[element for element in range(20) if element % 3 == 0]
# Output:
[0, 3, 6, 9, 12, 15, 18]
```

Dictionary
{_key: element_ `for` _element_ `in` element*list `if` \_element_meets_conditions*}

```py
{key: element for element in element_list if element_meets_conditions}

names = ['name_one', 'name_two', 'name_three']
numbers = [1, 2, 3]
{uid: names for uid, names in zip(numbers, names)}
# Output:
{1: 'name_one', 2: 'name_two', 3: 'name_three'}
```

Set
{_element_ `for` _element_ `in` element*list `if` \_element_meets_conditions*}

```py
{element for element in element_list if element_meets_conditions}

{x for x in 'abracadabra' if x not in 'abc'}
# Output:
{'d', 'r'}
```

30

### Funciones anónimas: lambda

Python Lambda Function

![Python Lambda Function](imgs/python_lambda_function_00.png "Python Lambda Function")

Calcular el cuadrado de los números la lista

```py
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))
print(squares)  # Output: [1, 4, 9, 16, 25]
```

Filtrar la lista de números para obtener solo los números pares

```py
numbers = [1, 2, 3, 4, 5]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [2, 4]
```

Concatenar la lista de string para que formen una sola cadena

```py
import functools

strings = ['Hello', 'World']
result = functools.reduce(lambda x, y: x + y, strings)
print(result)  # Output: 'HelloWorld'
```

Ordenar una lista de tuplas por el segundo elemento de cada tupla

```py
tuples = [(1, 'b'), (2, 'a'), (3, 'c')]
sorted_tuples = sorted(tuples, key=lambda x: x[1])
print(sorted_tuples)  # Output: [(2, 'a'), (1, 'b'), (3, 'c')]
```

Multiplicar cada elemento de una lista por 5

```py
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 5, numbers))
print(result)  # Output: [5, 10, 15, 20, 25]
```

Filtrar una lista de strings para obtener solo aquellos que empiezan con la letra 'a'

```py
words = ['apple', 'banana', 'cherry', 'date']
filtered_words = list(filter(lambda x: x[0] == 'a', words))
print(filtered_words)  # Output: ['apple']
```

Crear una lista de booleanos que indiquen si el número correspondiente en otra lista es mayor que 3

```py
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x > 3, numbers))
print(result)  # Output: [False, False, False, True, True]
```

Encontrar el máximo de una lista de números.

```py
numbers = [1, 2, 3, 4, 5]
max_number = reduce(lambda x, y: x if x > y else y, numbers)
print(max_number)  # Output: 5
```

Calcula el factorial de un número

```py
from functools import reduce

n = 5
factorial = reduce(lambda x, y: x * y, range(1, n+1))
print(factorial)  # Output: 120
```

Crear una lista con el largo de cada palabra en una lista de strings

```py
words = ['Hello', 'World', 'Python', 'Lambda']
lengths = list(map(lambda x: len(x), words))
print(lengths)  # Output: [5, 5, 6, 6]
```

Obtener todas las claves de un diccionario:

```py
diccionario = {'a': 1, 'b': 2, 'c': 3}
claves = list(map(lambda x: x, diccionario.keys()))
print(claves)  # Salida: ['a', 'b', 'c']
```

Obtener todos los valores de un diccionario:

```py
diccionario = {'a': 1, 'b': 2, 'c': 3}
valores = list(map(lambda x: x, diccionario.values()))
print(valores)  # Salida: [1, 2, 3]
```

Filtrar un diccionario por valores mayores a un número:

```py
diccionario = {'a': 1, 'b': 2, 'c': 3}
filtrado = dict(filter(lambda x: x[1] > 1, diccionario.items()))
print(filtrado)  # Salida: {'b': 2, 'c': 3}
```

Crear un nuevo diccionario con las claves y valores intercambiados:

```py
diccionario = {'a': 1, 'b': 2, 'c': 3}
invertido = dict(map(lambda x: (x[1], x[0]), diccionario.items()))
print(invertido)  # Salida: {1: 'a', 2: 'b', 3: 'c'}
```

Crear un nuevo diccionario con los valores al cuadrado:

```py
diccionario = {'a': 1, 'b': 2, 'c': 3}
cuadrado = dict(map(lambda x: (x[0], x[1]**2), diccionario.items()))
print(cuadrado)  # Salida: {'a': 1, 'b': 4, 'c': 9}
```

Obtener la suma de todos los valores de un diccionario:

```py
from functools import reduce

diccionario = {'a': 1, 'b': 2, 'c': 3}
suma = reduce(lambda x, y: x + y, diccionario.values())
print(suma)  # Salida: 6
```

Crear un nuevo diccionario con las claves en mayúsculas:

```py
diccionario = {'a': 1, 'b': 2, 'c': 3}
mayusculas = dict(map(lambda x: (x[0].upper(), x[1]), diccionario.items()))
print(mayusculas)  # Salida: {'A': 1, 'B': 2, 'C': 3}
```

Filtrar un diccionario por claves que sean letras minúsculas:

```py
diccionario = {'a': 1, 'B': 2, 'c': 3, 'D': 4}
filtrado = dict(filter(lambda x: x[0].islower(), diccionario.items()))
print(filtrado)  # Salida: {'a': 1, 'c': 3}
```

Crear un nuevo diccionario con los valores incrementados en uno:

```py
diccionario = {'a': 1, 'b': 2, 'c': 3}
incrementado = dict(map(lambda x: (x[0], x[1] + 1), diccionario.items()))
print(incrementado)  # Salida: {'a': 2, 'b': 3, 'c': 4}
```

Obtener el valor máximo de un diccionario:

```py
from functools import reduce

diccionario = {'a': 1, 'b': 2, 'c': 3}
maximo = reduce(lambda x, y: x if x > y else y, diccionario.values())
print(maximo)  # Salida: 3
```

Por favor, ten en cuenta que en algunos de estos ejemplos, he utilizado las funciones `map`, `filter` y `reduce` junto con las funciones lambda. Estas son funciones de orden superior que toman una función y iterable(s) como entradas, y aplican la función a los elementos del iterable(s) de una manera específica.

38

### Click

- [Click](https://click.palletsprojects.com/en/7.x/)

_Click_ es un pequeño framework que nos permite crear aplicaciones de Línea de comandos. Tiene cuatro decoradores básicos:

`@click_group`: Agrupa una serie de comandos
`@click_command`: Aca definiremos todos los comandos de nuestra apliacion
`@click_argument`: Son parámetros necesarios
`@click_option`: Son parámetros opcionales
Click también realiza las conversiones de tipo por nosotros. Esta basado muy fuerte en decoradores.

45

### Manejo de errores y jerarquía de errores en Python

- [Built-in Exceptions - 3.12.3](https://docs.python.org/3/library/exceptions.html#exception-hierarchy)
- [https://realpython.com/python-exceptions/](https://realpython.com/python-exceptions/)
- [Errores y excepciones](http://docs.python.org.ar/tutorial/2/errors.html)

Python tiene una jerarquía rica de errores que nos da posibilidades para definir errores por si no se puede leer un archivo, dividir entre cero, si existen problemas en general en nuestro código Python tirará un error. El problema con esto es que nuestro programa termina, es diferente a los errores de sintaxis donde nuestro programa nunca inicia.

Para _aventar_ un error en Python utilizamos la palabra raise. Aunque Python nos ofrece muchos errores es _buena práctica_ definir errores específicos de nuestra aplicación y usar los de Python para extenderlos.

Podemos generar nuestros propios errores creando una clase que extienda de `BaseException`.

Si queremos _evitar_ que termine nuestro programa cuando ocurra un error, debemos tener un estrategia. Debemos utilizar `try / except` cuando tenemos la posibilidad de que un pedazo de nuestro código falle

1. `try`: significa ejecuta este código y si podemos solo colocamos una sola línea de código ahí como buena práctica
2. `except`: es nuestro manejo del error, es lo que haremos si ocurre el error. Debemos ser específicos con el tipo de error que vamos a atrapar.
3. `else`: Es código que se ejecuta cuando no ocurre ningún error.
4. `finally`: Nos permite obtener un bloque de código que se va a ejecutar no importa lo que pase.

#### 3.12.3

```
BaseException
 ├── BaseExceptionGroup
 ├── GeneratorExit
 ├── KeyboardInterrupt
 ├── SystemExit
 └── Exception
      ├── ArithmeticError
      │    ├── FloatingPointError
      │    ├── OverflowError
      │    └── ZeroDivisionError
      ├── AssertionError
      ├── AttributeError
      ├── BufferError
      ├── EOFError
      ├── ExceptionGroup [BaseExceptionGroup]
      ├── ImportError
      │    └── ModuleNotFoundError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── MemoryError
      ├── NameError
      │    └── UnboundLocalError
      ├── OSError
      │    ├── BlockingIOError
      │    ├── ChildProcessError
      │    ├── ConnectionError
      │    │    ├── BrokenPipeError
      │    │    ├── ConnectionAbortedError
      │    │    ├── ConnectionRefusedError
      │    │    └── ConnectionResetError
      │    ├── FileExistsError
      │    ├── FileNotFoundError
      │    ├── InterruptedError
      │    ├── IsADirectoryError
      │    ├── NotADirectoryError
      │    ├── PermissionError
      │    ├── ProcessLookupError
      │    └── TimeoutError
      ├── ReferenceError
      ├── RuntimeError
      │    ├── NotImplementedError
      │    └── RecursionError
      ├── StopAsyncIteration
      ├── StopIteration
      ├── SyntaxError
      │    └── IndentationError
      │         └── TabError
      ├── SystemError
      ├── TypeError
      ├── ValueError
      │    └── UnicodeError
      │         ├── UnicodeDecodeError
      │         ├── UnicodeEncodeError
      │         └── UnicodeTranslateError
      └── Warning
           ├── BytesWarning
           ├── DeprecationWarning
           ├── EncodingWarning
           ├── FutureWarning
           ├── ImportWarning
           ├── PendingDeprecationWarning
           ├── ResourceWarning
           ├── RuntimeWarning
           ├── SyntaxWarning
           ├── UnicodeWarning
           └── UserWarning
```

```py
def validate_username(username):

    if username == "jose":
        raise Exception("El username no puede ser jose")

    if len(username) < 6:
        raise Exception("El username debe tener al menos 6 caracteres")
    else:
        return True

try:
    result = validate_username("jose")
    print(result)
except Exception as error:
    print(error)

# 👇
# El username no puede ser jose
# No se puede completar la operació
```

#### Errores personalizados por clases

```py
class UsernameJoseException(Exception):
    pass

class UsernameLengthException(Exception):
    pass


def validate_username(username):

    if username == "jose":
        raise UsernameJoseException()

    if len(username) < 6:
        raise UsernameLengthException()
    else:
        return True

try:
    result = validate_username("jose")
    print(result)

except UsernameJoseException as error:
    print("El nombre no puede ser jose")
except UsernameLengthException as error:
    print("El nombre debe tener al menos 6 caracteres")

except Exception as error:
    print(error)
    print("No se puede completar la operación")

# 👇
# El nombre no puede ser jose
```

```py
class UsernameJoseException(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        self.message = ("El nombre no puede ser jose")
        super().__init__(self.message)  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE

class UsernameLengthException(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self, username):
        self.message = f"El nombre {username} tener al menos 6 caracteres"
        super().__init__(self.message)  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE


def validate_username(username):

    if username == "joseeee":
        raise UsernameJoseException()

    if len(username) < 6:
        raise UsernameLengthException(username)
    else:
        return True

try:
    result = validate_username("jose")
    print(result)

except UsernameJoseException as error:
    print(error)
except UsernameLengthException as error:
    print(error)

except Exception as error:
    print(error)
    print("No se puede completar la operación")

# 👇
# El nombre jose tener al menos 6 caracteres

```

#### Grupo de excepciones

```py
class CustomError1(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 1")  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE

class CustomError2(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 2")

class CustomError3(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 3")


raise ExceptionGroup(
    "Grupo de excepciones personalizadas",
    [CustomError1(), CustomError2(), CustomError3()]
)
```

```bash
+ Exception Group Traceback (most recent call last):
  |   File "/home/mack/venv_python/jupyter-notebook-play-ground/lib/python3.12/site-packages/IPython/core/interactiveshell.py", line 3577, in run_code
  |     exec(code_obj, self.user_global_ns, self.user_ns)
  |   File "/tmp/ipykernel_8557/4112726906.py", line 26, in <module>
  |     raise ExceptionGroup(
  | ExceptionGroup: Grupo de excepciones personalizadas (3 sub-exceptions)
  +-+---------------- 1 ----------------
    | CustomError1: Error número 1
    +---------------- 2 ----------------
    | CustomError2: Error número 2
    +---------------- 3 ----------------
    | CustomError3: Error número 3
    +------------------------------------
```

```py
class CustomError1(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 1")  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE

class CustomError2(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 2")

class CustomError3(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 3")

try:
    raise ExceptionGroup(
        "Grupo de excepciones personalizadas",
        [CustomError1(), CustomError2(), CustomError3()]
    )
except ExceptionGroup as group:
    print(group)
```

```bash
Grupo de excepciones personalizadas (3 sub-exceptions)
```

Se pueden mandar un grupo de excepciones para funcionar con un grupo de errores en el sistema como por ejemplo
errores al conectarse a una base de datos, errores al conectarse a un servidor, errores al conectarse a una API, etc.

```py
class CustomError1(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 1")  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE

class CustomError2(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 2")

class CustomError3(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("Error número 3")

try:
    # py 3.11 and above
    raise ExceptionGroup(
        "Grupo de excepciones personalizadas",
        [CustomError1(), CustomError2(), CustomError3()]
    )
except *CustomError1:
    print("Error de tipo 1")
except *CustomError2:
    print("Error de tipo 2")
except *CustomError3:
    print("Error de tipo 3")
```

```bash
Error de tipo 1
Error de tipo 2
Error de tipo 3
```

#### Notas en los errores

```PY
class UsernameException(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("El username no es valido")  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE

    def is_valid_to_raise(self):
        return len(self.__notes__) > 0  # SI EL ERROR POSEE POR LO MENOS UNA NOTA (METODO)

def username_validator(username):

    username_error = UsernameException()

    if len(username) <= 5:
        username_error.add_note("La longitud del username debe ser mayor a 5")

    if username.lower() == "jose":
        username_error.add_note("El username no puede ser jose")

    if "@" in username:
        username_error.add_note("El username no puede contener el carácter @")

    if username_error.is_valid_to_raise():  # SI EL ERROR POSEE POR LO MENOS UNA NOTA
        raise username_error

    return True

username = "jose"
username_validator(username)

```

👇

```bash
---------------------------------------------------------------------------
UsernameException                         Traceback (most recent call last)
Cell In[23], line 31
     28     return True
     30 username = "jose"
---> 31 username_validator(username)

Cell In[23], line 26
     23     username_error.add_note("El username no puede contener el carácter @")
     25 if username_error.is_valid_to_raise():  # SI EL ERROR POSEE POR LO MENOS UNA NOTA
---> 26     raise username_error
     28 return True

UsernameException: El username no es valido
La longitud del username debe ser mayor a 5
El username no puede ser jose
```

```PY
class UsernameException(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("El username no es valido")  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE

    def is_valid_to_raise(self):
        return len(self.__notes__) > 0  # SI EL ERROR POSEE POR LO MENOS UNA NOTA (METODO)

    def show_notes(self):
        for note in self.__notes__:
            print(f">>> {note}")

def username_validator(username):

    username_error = UsernameException()

    if len(username) <= 5:
        username_error.add_note("La longitud del username debe ser mayor a 5")

    if username.lower() == "jose":
        username_error.add_note("El username no puede ser jose")

    if "@" in username:
        username_error.add_note("El username no puede contener el carácter @")

    if username_error.is_valid_to_raise():  # SI EL ERROR POSEE POR LO MENOS UNA NOTA
        raise username_error

    return True
try:
    username = "jose"
    username_validator(username)
except UsernameException as error:
    print(error)
    error.show_notes()
```

👇

```PY
class UsernameException(Exception):
    """
    RECOMENDABLE QUE LAS EXCEPCIONES HEREDEN DE LA CLASE EXCEPTION
    Y QUE SE IMPORTEN DE OTRO ARCHIVO
    """
    def __init__(self):
        super().__init__("El username no es valido")  # LLAMA AL CONSTRUCTOR DE LA CLASE PADRE

    def is_valid_to_raise(self):
        return len(self.__notes__) > 0  # SI EL ERROR POSEE POR LO MENOS UNA NOTA (METODO)

    def show_notes(self):
        for note in self.__notes__:
            print(f">>> {note}")

def username_validator(username):

    username_error = UsernameException()

    if len(username) <= 5:
        username_error.add_note("La longitud del username debe ser mayor a 5")

    if username.lower() == "jose":
        username_error.add_note("El username no puede ser jose")

    if "@" in username:
        username_error.add_note("El username no puede contener el carácter @")

    if username_error.is_valid_to_raise():  # SI EL ERROR POSEE POR LO MENOS UNA NOTA
        raise username_error

    return True
try:
    username = "jose"
    username_validator(username)
except UsernameException as error:
    print(error)
    error.show_notes()
```

```bash
El username no es valido
>>> La longitud del username debe ser mayor a 5
>>> El username no puede ser jose
```

#### Log de errores

Loggin es una técnica que nos permite guardar información de lo que está pasando en nuestro programa. Es una técnica muy utilizada en el desarrollo de software.

```py
import logging
```

1. INFO = 10
2. DEBUG = 20
3. WARNING = 30
4. ERROR = 40
5. CRITICAL = 50

```PY
import logging

logging.info("Hola, este es un mensaje informativo")
logging.debug("Hola, este es un mensaje para debug")
logging.warning("Hola, este es un mensaje de advertencia")
logging.error("Hola, este es un mensaje de error")
logging.critical("Hola, este es un mensaje critico")
```

```bash
WARNING:root:Hola, este es un mensaje de advertencia
ERROR:root:Hola, este es un mensaje de error
CRITICAL:root:Hola, este es un mensaje critico
```

```PY
import logging

logging.basicConfig(level=logging.INFO)

logging.info("Hola, este es un mensaje informativo")
logging.debug("Hola, este es un mensaje para debug")
logging.warning("Hola, este es un mensaje de advertencia")
logging.error("Hola, este es un mensaje de error")
logging.critical("Hola, este es un mensaje critico")
```

👇

```bash
INFO:root:Hola, este es un mensaje informativo
DEBUG:root:Hola, este es un mensaje para debug
WARNING:root:Hola, este es un mensaje de advertencia
ERROR:root:Hola, este es un mensaje de error
CRITICAL:root:Hola, este es un mensaje critico
```

Guardar errores en un archivo

```PY
import logging

logging.basicConfig(
    filename='error.log',  # ARCHIVO DE LOGS SE ACTUALIZA CADA VEZ QUE SE EJECUTA EL PROGRAMA, GUARDA AL FINAL DE CADA EJECUCIÓN
    encoding='utf-8',
    level=logging.INFO
)

try:
    10 / 0

except Exception as error:
    logging.error("Ha ocurrido un error")
```

Guardar con formato los errores en el archivo.

```PY
import logging
import traceback

logging.basicConfig(
    filename='error.log',  # ARCHIVO DE LOGS SE ACTUALIZA CADA VEZ QUE SE EJECUTA EL PROGRAMA, GUARDA AL FINAL DE CADA EJECUCIÓN
    encoding='utf-8',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

try:
    10 / 0

except Exception as error:
    exception_info = {
        "message": str(error),
        "detail": traceback.format_exc()  # DISPARAR EL TRACEBACK DE FORMA MANUAL
    }
    logging.error(exception_info)  # SE PASA EL OBJETO COMO ARGUMENTO
```

👇

```bash
2024-05-07 15:16:12,701 - root - ERROR - {'message': 'division by zero', 'detail': 'Traceback (most recent call last):\n  File "/home/mack/test.py", line 12, in <module>\n    10 / 0\nZeroDi    visionError: division by zero\n'}
```

Pasar a función el mecanismo para guardar el error a un archivo.

```PY
import logging
import traceback

def write_on_log_error(error):
    exception_info = {
        "message": str(error),
        "detail": traceback.format_exc()  # DISPARAR EL TRACEBACK DE FORMA MANUAL
    }
    logging.error(exception_info)  # SE PASA EL OBJETO COMO ARGUMENTO


logging.basicConfig(
    filename='error.log',  # ARCHIVO DE LOGS SE ACTUALIZA CADA VEZ QUE SE EJECUTA EL PROGRAMA, GUARDA AL FINAL DE CADA EJECUCIÓN
    encoding='utf-8',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

try:
    10 / 0

except Exception as error:
    write_on_log_error(error)
```

Manejar los errores en un archivo de log mediante un contexto(_context manager_).

```PY
import logging
import traceback
import contextlib


logging.basicConfig(
    filename='error.log',  # ARCHIVO DE LOGS SE ACTUALIZA CADA VEZ QUE SE EJECUTA EL PROGRAMA, GUARDA AL FINAL DE CADA EJECUCIÓN
    encoding='utf-8',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

@contextlib.contextmanager  # DECORADOR PARA CREAR UN MANEJADOR DE CONTEXTO, MEDIANTE EL BLOQUE WITH
def write_on_log_error():
    try:
        yield  # ACTUA COMO PLACEHOLDER DE TODO LO QUE SENCUENTRE EN EL BLOQUE`with write_on_log_error():`

    except Exception as error:
        exception_info = {
            "message": str(error),
            "detail": traceback.format_exc()  # DISPARAR EL TRACEBACK DE FORMA MANUAL
        }
        logging.error(exception_info)  # SE PASA EL OBJETO COMO ARGUMENTO


with write_on_log_error():
    result = 10 / 0

    print(result)
```

### 45

### Context managers

Los **context managers** son objetos de Python que proveen información contextual adicional al bloque de código. Esta información consiste en correr una función (o cualquier callable) cuando se inicia el contexto con el keyword `with`; al igual que correr otra función cuando el código dentro del bloque with concluye. Por ejemplo:

```py
with open(‘some_file.txt’) as f:
    lines = f.readlines()
```

Si estás familiarizado con este patrón, sabes que llamar la función `open` de esta manera, garantiza que el archivo se cierre con posterioridad. Esto disminuye la cantidad de información que el programador debe manejar directamente y facilita la lectura del código.

Existen dos formas de implementar un `context manager`: con una _clase_ o con un _generador_. Vamos a implementar la funcionalidad anterior para ilustrar el punto:

```py
class CustomOpen(object):
    def __init__(self, filename):
        self.file = open(filename)

    def __enter__(self):
        return self.file

    def __exit__(self, ctx_type, ctx_value, ctx_traceback):
        self.file.close()

with CustomOpen('file') as f:
    contents = f.read()
```

Esta es simplemente una clase de Python con dos métodos adicionales: `enter` y `exit`. Estos métodos son utilizados por el keyword `with` para determinar las acciones de inicialización, entrada y salida del contexto.

El mismo código puede implementarse utilizando el módulo `contextlib` que forma parte de la librería estándar de Python.

```py
from contextlib import contextmanager

@contextmanager
def custom_open(filename):
    f = open(filename)
    try:
        yield f
    finally:
        f.close()

with custom_open('file') as f:
    contents = f.read()
```

El código anterior funciona exactamente igual que cuando lo escribimos con una clase. La diferencia es que el código se ejecuta al inicializarse el contexto y retorna el control cuando el keyword `yield` regresa un valor. Una vez que termina el bloque `with`, el context manager toma de nueva cuenta el control y ejecuta el código de limpieza.

### yield

`yield` es una palabra clave que se utiliza en las funciones generadoras. **Una función generadora es** _un tipo especial de función que devuelve un iterador. En lugar de devolver todos los valores a la vez (como haría una lista, por ejemplo), una función generadora "produce" los valores uno a uno, en demanda._

Cuando una función generadora se llama, devuelve un objeto generador, pero no comienza a ejecutar la función. Cuando se llama a la función `next()` en el objeto generador (o cuando se itera sobre él, como en un bucle for), la función se ejecuta hasta que encuentra una declaración `yield`. En ese punto, devuelve el valor especificado en la declaración `yield`, y la función se pausa. La próxima vez que se llama a `next()`, la función continúa desde donde se detuvo, ejecutándose hasta que encuentra la siguiente declaración `yield` (o hasta que se agotan las declaraciones `yield`, en cuyo caso la función termina).

```py
def generador():
    yield 1
    yield 2
    yield 3

g = generador()
print(next(g))  # 1
print(next(g))  # 2
print(next(g))  # 3
```

Aplanar una lista anidada

```py
def flatten(nested_list):
    for i in nested_list:
        if isinstance(i, list):
            for j in flatten(i):
                yield j
        else:
            yield i

nested_list = [1, [2, [3, 4], 5], 6, [7, 8]]
# Print the flattened list
for num in flatten(nested_list):
    print(num)

# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
```

- [What does the “yield” keyword do?](https://stackoverflow.com/questions/231767/what-does-the-yield-keyword-do#231855)

```py
def f():
    yield 1
    yield 2
    yield 3
...
g = f()
for i in g:
    print i

# 1
# 2
# 3

for i in g:
   print i

# NOTA QUE NO SE IMPRIME NADA
```

_Iterables_

When you create a list, you can read its items one by one. Reading its items one by one is called iteration:

```py
>>> mylist = [1, 2, 3]
>>> for i in mylist:
...    print(i)
1
2
3
```

`mylist` is an iterable. When you use a list comprehension, you create a list, and so an iterable:

```py
>>> mylist = [x*x for x in range(3)]
>>> for i in mylist:
...    print(i)
0
1
4
```

Everything you can use `for... in...` on is an iterable; `lists`, `strings`, files...

These iterables are handy because you can read them as much as you wish, but you store all the values in memory and this is not always what you want when you have a lot of values.

_Generators_
Generators are iterators, a kind of iterable _you can only iterate over once_. Generators do not store all the values in memory, _they generate the values on the fly_:

```py
>>> mygenerator = (x*x for x in range(3))
>>> for i in mygenerator:
...    print(i)
0
1
4
```

It is just the same except you used `()` instead of `[]`. BUT, you _cannot_ perform `for i in mygenerator` a second time since generators can only be used once: they calculate 0, then forget about it and calculate 1, and end calculating 4, one by one.

_Yield_
`yield` _is a keyword that is used like_ `return`, except the function will return a generator.

```py
def createGenerator():
    mylist = range(3)
    for i in mylist:
        yield i*i

mygenerator = createGenerator() # create a generator
print(mygenerator) # mygenerator is an object!

<generator object createGenerator at 0xb7555c34>

for i in mygenerator:
     print(i)

0
1
4
```

Here it's a useless example, but it's handy when you know your function will return a huge set of values that you will only need to read once.

To master yield, you must understand that _when you call the function, the code you have written in the function body does not run._ The function only returns the generator object, this is a bit tricky :-)

Then, your code will continue from where it left off each time `for` uses the generator.

Now the hard part:

The first time the for calls the generator object created from your function, it will run the code in your function from the beginning until it hits yield, then it'll return the first value of the loop. Then, each other call will run the loop you have written in the function one more time, and return the next value until there is no value to return.

The generator is considered empty once the function runs, but does not hit `yield` anymore. It can be because the loop had come to an end, or because you do not satisfy an "`if/else`" anymore.

### 47

Aplicaciones de Python en el mundo real

Python tiene muchas aplicaciones:

En las _ciencias_ tiene muchas librerías que puedes utilizar como analisis de las estrellas y astrofisica; si te interesa la medicina puedes utilizar _Tomopy_ para analizar tomografías. También están las librerías más fuertes para la ciencia de datos _numpy_, _Pandas_ y _Matplotlib_

En _CLI_ por si te gusta trabajar en la nube y con datacenters, para sincronizar miles de computadoras:

- aws
- gocloud
- rebound
- geeknote

Aplicaciones Web:

- Django
- Flask
- Bottle
- Chalice
- Webapp2
- Gunicorn
- Tornado

### 48

Python 2 vs 3
No es recomendable empezar con Python 2 porque tiene fecha de vencimiento para el próximo año.

_PEP_ = Python Enhancement Proposals

Los `PEP` son la forma en la que se define como avanza el lenguaje. Existen tres PEPs que debes saber.

- _PEP8_ es la guía de estilo de cómo escribir programas de Python.Es importante escribir de manera similiar para que nuestro software sea legible para el resto de la comunidad
- _PEP257_ nos explica cómo generar buena documentación en nuestro código
- _PEP20_

```bash
import this

The Zen of Python, by Tim Peters

Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way to do it.
Although that way may not be obvious at first unless you're Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea.
Namespaces are one honking great idea -- let's do more of those!
```

### Guion bajo en Python

De esta manera no se crea una variable que no se ocupa, haciendo el código más eficiente.

```py
for _ in range(0, 10):
    print('Hola')
```

Desempaquetar tuplas

```py
first, second, *_, last = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print(first)
1
print(second)
2
```

Como **placeholder**, cuando se esta trabajando con el shell de python.

```py
10 + 20
>>> 30
_ + 1
>>> 31
```

**Namespace**, se evitan conflictos con el interprete y el namespace podemos hacer uso el sufijo guion bajo (`_`) y se evita el uso de palabras reservadas.

```py
type_ = 'String'
class_ = 'User'
```

Representación de números grandes, para que tengan una mejor legibilidad.

```py
>>> 1000000000000
```

```py
>>> 1_000_000_000_000
```

Para saber las palabras reservadas en python se puede hacer lo siguiente.

```py
from keyword import kwlist
print(kwlist)

[
'False', 'None', 'True', '__peg_parser__', 'and', 'as', 'assert', 'async', 'await', 'break',
'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global',
 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try',
 'while', 'with', 'yield'
]
```

**Atributos privados**  
**Atributos privados** con doble guion bajo `__`.
En la clase `User` se declara el atributo `password` pero con doble guion bajo, _para que se trate como privado._

Python implementa el mecanismo **name mangling** para poder simular crear atributos privados.

```py
class User:
    def __init__(self):
        self.__password = ''
```

Por lo tanto, si se intenta acceder a dicho atributo obtendremos un error.

```py
>>> user = User()
>>> user.password
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'User' object has no attribute 'password'
```

Otro ejemplo.

```py
class User:

    def __init__(self, username):
        self.__username = username


    def __private_method(self):
        print('Este es un método privado')
```

👇

```py
user = User("mack")
user.__username
# --
AttributeError                            Traceback (most recent call last)
Cell In [3], line 1
----> 1 user.__username

AttributeError: 'User' object has no attribute '__username'

In [4]: user.__private_method
```

👆 Se indica que el atributo/método no se encuentra definido.

Pero si se utiliza un atributo y metodos privados en un método publico **dentro de la clase** no presenta errores. Y es un tipo de encapsulamiento.

```py
class User:

    def __init__(self, username):
        self.__username = username


    def __private_method(self):
        print('Este es un método privado')


    def public_method(self):
        print(self.__username)
        self.__private_method()
```

👇

```py
user = User("mack")
user.public_method()
# --
mack
Este es un método privado
```

El interprete de 🐍 cambia el nombre de los **atributos del objeto** que tienen doble guión bajo (`__`) como prefijo

```py
user = User("mack")
# --
user.__dict__
{'_User__username': 'mack'}
```

Internamente es almacenado con la estructura `_<Clase>__<Atributo>`  
Y se puede acceder a los atributos y métodos de esta forma.

```py
user._User__username
'mack'
# --
user._User__private_method()
Este es un método privado
```

Se puede modificar los atributos privados de un objeto

```py
user._User__username = "OTRO NOMBRE"
# --
user._User__username
'OTRO NOMBRE'
```

### Función `sum`

No es tan eficiente y se puede hacer mejor :point_down:

```py
total = 0
for element in range(0, 1_000_000):
    total += element

print(total)
```

Es mejor con la función `sum`

```py
total = sum(range(0, 1_000_000))
print(total)
```

### Callables

Python es un método especial que permite que una instancia de una clase sea "llamada" como si fuera una función. Cuando defines el método `call` en una clase, los objetos de esa clase se vuelven "**llamables**" (callable).

```py
class MyClass:
    def __init__(self, x: int):
        self.x = x

    def __call__(self):
        return self.x


def main():
    obj = MyClass(12)
    print(f"obj.x -> {obj.x}")
    print(f"El método __call__ llama al objeto obj() -> {obj()}")

    # IMPRIME EL TIPO DE DATO DE LOS OBJETOS, DOS ES UN ENTERO Y ES UN OBJETO
    print((2).__class__)

    # IMPRIME LA CLASE DE MAIN QUE ES UNA FUNCIÓN
    print(main.__class__)


if __name__ == "__main__":
    main()

# 👇
# obj.x -> 12
# El método __call__ llama al objeto obj() -> 12
# El método __call__ llama al objeto obj.__call__() 2 -> 12
# <class 'int'>
# <class 'function'>
```

### Higher Order Functions(funciones de orden superior)

- En Python, las funciones de orden superior (higher-order functions) son aquellas que cumplen con una o ambas de las siguientes condiciones:
  1. Reciben una o más funciones como argumentos: Esto significa que las funciones de orden superior pueden tomar otras funciones como entradas.
  2. Devuelven una función como resultado: Esto significa que las funciones de orden superior pueden generar y devolver otras funciones.

```py
# EJEPLO DE FUNCIONES DE ORDEN SUPERIOR

from dataclasses import dataclass
from typing import Callable


@dataclass
class Customer:
    """
    CLASE QUE REPRESENTA UN CLIENTE CON UN NOMBRE Y UNA EDAD
    """
    name: str
    age: int


def send_email_promotion(customers: list[Customer], is_eligible: Callable[[Customer], bool]) -> None:
    """
    FUNCIÓN DE ORDEN SUPERIOR QUE RECIBE UNA LISTA DE CLIENTES Y UNA FUNCIÓN QUE DETERMINA SI EL CLIENTE ES ELEGIBLE
    """
    for customer in customers:
        print(f"Checking ... {customer.name}")
        if is_eligible(customer):
            print(f"{customer.name} is eligible for promotion")
        else:
            print(f"{customer.name} is not eligible for promotion")


def is_eligible_for_promotion(customer: Customer) -> bool:
    """
    FUNCIÓN QUE DETERMINA SI UN CLIENTE ES ELEGIBLE PARA UNA PROMOCIÓN
    """
    return customer.age > 50


def main() -> None:
    customers = [
        Customer("Alice", 25),
        Customer("Bob", 30),
        Customer("Charlie", 35),
        Customer("David", 40),
        Customer("Eve", 45),
        Customer("Frank", 50),
        Customer("Grace", 55),
        Customer("Holly", 60),
        Customer("Iris", 65),
    ]
    send_email_promotion(customers, is_eligible_for_promotion)
    # send_email_promotion(customers, lambda customer: customer.age > 50)  # 👈


if __name__ == "__main__":
    main()


# 👇
# Checking Alice
# Alice is not eligible for promotion
# Checking Bob
# Bob is not eligible for promotion
# Checking Charlie
# Charlie is not eligible for promotion
# Checking David
# David is not eligible for promotion
# Checking Eve
# Eve is not eligible for promotion
# Checking Frank
# Frank is not eligible for promotion
# Checking Grace
# Grace is eligible for promotion
# Checking Holly
# Holly is eligible for promotion
# Checking Iris
# Iris is eligible for promotion
```

```py
# EJEPLO DE FUNCIONES DE ORDEN SUPERIOR

def cuadrado(x):
    """
    FUNCIÓN QUE DEVUELVE EL CUADRADO DE UN NÚMERO
    """
    return x * x


numeros = [1, 2, 3, 4, 5]
resultados = map(cuadrado, numeros)  # DEVUELVE UN OBJETO MAP

print(list(resultados))  # [1, 4, 9, 16, 25]
```

En el siguiente ejemplo se ejecuta primero la función `multiplicar_por` con el valor de `2` y el valor que retorna es la función `multiplicar_por` con el valor de `2`, después se ejecuta la función `doblar` con el valor de `5` que toma el valor de `x` y se asigna a la función `multiplicar` que toma el valor de `n` y lo multiplica por `x`.

```py
# EJEMPLO DE FUNCIONES DE ORDEN SUPERIOR

def multiplicar_por(n):
    """
    Crea una función de cierre que multiplica su entrada por un factor especificado.

    Argumentos:
        n (int): El factor por el cual multiplicar.

    Devuelve:
        function: Una función que toma un entero x y devuelve x multiplicado por n.
    """
    def multiplicar(x):
        """
        Multiplica un número dado por el factor de la función externa.

        Argumentos:
            x (int): El número a multiplicar.

        Devuelve:
            int: El resultado de multiplicar x por el factor de la función externa.
        """
        return x * n
    return multiplicar


# Uso del ejemplo
doblar = multiplicar_por(2)  # Crea una función que duplica la entrada
print(doblar(5))  # Salida: 10
```

### Closures en funciones con `partial` de `functools`

```py
from dataclasses import dataclass
from functools import partial
from typing import Callable


@dataclass
class Customer:
    name: str
    age: int


def send_email_promotion(customers: list[Customer], is_eligible: Callable[[Customer], bool]) -> None:
    for customer in customers:
        print(f"Checking {customer.name}")
        if is_eligible(customer):
            print(f"{customer.name} is eligible for promotion")
        else:
            print(f"{customer.name} is not eligible for promotion")


def is_eligible_for_promotion(customer: Customer, cutoff_age: int) -> bool:
    return customer.age > cutoff_age


def is_eligible_closure(cutoff_age: int) -> Callable[[Customer], bool]:
    def is_eligible(customer: Customer) -> bool:
        return customer.age > cutoff_age

    return is_eligible


def main() -> None:
    customers = [
        Customer("Alice", 25),
        Customer("Bob", 30),
        Customer("Charlie", 35),
        Customer("David", 40),
        Customer("Eve", 45),
        Customer("Frank", 50),
        Customer("Grace", 55),
        Customer("Holly", 60),
        Customer("Iris", 65),
    ]

    send_email_promotion(customers, is_eligible_closure(50))

    is_eligible_partial = partial(is_eligible_for_promotion, cutoff_age=50)

    send_email_promotion(customers, is_eligible_partial)
    # send_email_promotion(customers, lambda customer: customer.age > 50)


if __name__ == "__main__":
    main()

👇
# Checking Alice
# Alice is not eligible for promotion
# Checking Bob
# Bob is not eligible for promotion
# Checking Charlie
# Charlie is not eligible for promotion
# Checking David
# David is not eligible for promotion
# Checking Eve
# Eve is not eligible for promotion
# Checking Frank
# Frank is not eligible for promotion
# Checking Grace
# Grace is eligible for promotion
# Checking Holly
# Holly is eligible for promotion
# Checking Iris
# Iris is eligible for promotion
# Checking Alice
# Alice is not eligible for promotion
# Checking Bob
# Bob is not eligible for promotion
# Checking Charlie
# Charlie is not eligible for promotion
# Checking David
# David is not eligible for promotion
# Checking Eve
# Eve is not eligible for promotion
# Checking Frank
# Frank is not eligible for promotion
# Checking Grace
# Grace is eligible for promotion
# Checking Holly
# Holly is eligible for promotion
# Checking Iris
# Iris is eligible for promotion
```

### Agrupar funciones

```py
from dataclasses import dataclass
from typing import Callable, Iterable


@dataclass
class Customer:
    name: str
    age: int


class PaymentProcessor:
    def process_payment(self, amount: int, customer: Customer) -> None:
        print(f"Processing payment of {amount} for {customer.name}.")

    def refund_payment(self, amount: int, customer: Customer) -> None:
        print(f"Refunding payment of {amount} for {customer.name}.")


def process_payment_paypal(amount: int, customer: Customer) -> None:
    print(f"Processing payment of {amount} for {customer.name} using PayPal.")


def process_payment_stripe(amount: int, customer: Customer) -> None:
    print(f"Processing payment of {amount} for {customer.name} using Stripe.")


# Payment post-processing functions


def send_email_to_support(amount: int, customer: Customer) -> None:
    print(f"Sending email to team about payment of {amount} by {customer.name}.")


def store_analytics(amount: int, customer: Customer) -> None:
    print(f"Storing analytics about payment of {amount} by {customer.name}.")


def update_stock_levels(amount: int, customer: Customer) -> None:
    print(f"Updating stock levels for payment of {amount} by {customer.name}.")


def subscribe_to_newsletter(_: int, customer: Customer) -> None:
    print(f"Subscribing {customer.name} to newsletter.")


PostProcessingFunction = Callable[[int, Customer], None]

PAYMENT_POST_PROCESSORS_LIST = [
    send_email_to_support,
    store_analytics,
    update_stock_levels,
    subscribe_to_newsletter,
]
PAYMENT_POST_PROCESSORS_SET = {
    send_email_to_support,
    store_analytics,
    update_stock_levels,
    subscribe_to_newsletter,
}
PAYMENT_POST_PROCESSORS_TUPLE = (
    send_email_to_support,
    store_analytics,
    update_stock_levels,
    subscribe_to_newsletter,
)


def handle_payment_post_processors(amount: int, customer: Customer, post_processors: Iterable[PostProcessingFunction]) -> None:
    for post_processor in post_processors:
        post_processor(amount, customer)


def main() -> None:
    alice = Customer("Alice", 25)
    processor = PaymentProcessor()
    processor.process_payment(100, alice)
    handle_payment_post_processors(100, alice, PAYMENT_POST_PROCESSORS_TUPLE)


if __name__ == "__main__":
    main()

# 👇
# Processing payment of 100 for Alice.
# Sending email to team about payment of 100 by Alice.
# Storing analytics about payment of 100 by Alice.
# Updating stock levels for payment of 100 by Alice.
# Subscribing Alice to newsletter.
```

```py

```

---

#### uv - An extremely fast Python package and project manager, written in Rust

[uv web](https://docs.astral.sh/uv/) :link: :arrow_upper_right:

- [Instalación](#linux--macos)
- [Gestión de Proyectos](#gestión-de-proyectos)
- [Gestión de Dependencias](#gestión-de-dependencias)
- [Entornos Virtuales](#entornos-virtuales)
- [Gestión de Versiones de Python](#gestión-de-versiones-de-python)
- [Herramientas Globales (uv tool)](#herramientas-globales-uv-tool)
- [Comandos de pip compatibles](#comandos-de-pip-compatibles)
- [Ejecutar Scripts](#ejecutar-scripts)
- [Árbol de Dependencias](#árbol-de-dependencias)
- [Archivo de Configuración](#archivo-de-configuración)
- [Referencia rápida de comandos](#referencia-rápida-de-comandos)

##### Linux / macOS

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

##### Windows (PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

##### Con pip (alternativa)

```bash
pip install uv
```

##### Verificar instalación

```bash
uv --version
```

##### Actualizar uv

```bash
uv self update
```

##### Desinstalar uv

```bash
uv self uninstall
```

##### Gestión de Proyectos

`uv` maneja proyectos Python completos usando `pyproject.toml`.

##### Crear un proyecto nuevo

```bash
uv init mi-proyecto
cd mi-proyecto
```

Esto genera la siguiente estructura:

```
mi-proyecto/
├── pyproject.toml   ← configuración del proyecto
├── README.md
├── .python-version  ← versión de Python a usar
└── src/
    └── main.py
```

##### Crear proyecto en el directorio actual

```bash
uv init .
```

##### Crear proyecto tipo librería

```bash
uv init --lib mi-libreria
```

##### Crear proyecto tipo aplicación

```bash
uv init --app mi-app
```

- `uv` init: inicializa un proyecto nuevo.
- `--app`: indica que el proyecto es una aplicación (un programa que ejecutas), no una librería. Es el valor por defecto, así que uv init mi-app hace lo mismo.
- `mi-app`: nombre del proyecto. Como lo pasas como argumento, uv crea una carpeta con ese nombre y el proyecto dentro.

```bash
mi-app/
├── .git/               (repositorio git inicializado)
├── .gitignore
├── .python-version     (versión de Python del proyecto)
├── README.md
├── main.py             (script de ejemplo)
└── pyproject.toml      (configuración y dependencias)
```

Diferencia con `--lib`: si usaras `uv init --lib mi-libreria`, crearía una estructura pensada para publicar un paquete (con carpeta `src/mi_libreria/` y un sistema de build configurado), en lugar de un simple `main.py`.

Después puedes entrar y ejecutar:

```bash
cd mi-app
uv run main.py
```

##### Sincronizar el proyecto (instalar dependencias)

```bash
uv sync
```

##### Sincronizar incluyendo dependencias de desarrollo

```bash
uv sync --dev
```

Esto crea (o actualiza) el archivo .python-version en el directorio actual con el contenido 3.12.  
Ejemplos:

```bash
uv python pin 3.12
```

```bash
uv python pin 3.12.4      # versión exacta
uv python pin 3.11        # solo versión minor
uv python pin pypy@3.10   # otra implementación
uv python pin --global 3.12   # crea el archivo global (en ~/.config/uv/.python-version)C
```

##### Gestión de Dependencias

###### Agregar una dependencia

```bash
uv add requests
uv add pandas numpy matplotlib
```

###### Agregar con versión específica

```bash
uv add "django>=4.2"
uv add "fastapi==0.110.0"
```

###### Agregar dependencia de desarrollo

```bash
uv add --dev pytest black ruff
```

###### Agregar dependencia opcional

```bash
uv add --optional nombre-grupo paquete
```

###### Eliminar una dependencia

```bash
uv remove requests
```

###### Actualizar una dependencia

```bash
uv add paquete --upgrade
```

###### Actualizar todas las dependencias

```bash
uv lock --upgrade
```

###### Ver dependencias del proyecto

```bash
uv tree
```

##### Entornos Virtuales

###### Crear un entorno virtual

```bash
uv venv
```

Crea `.venv/` en el directorio actual.

###### Crear con nombre personalizado

```bash
uv venv mi-entorno
```

###### Crear con versión de Python específica

```bash
uv venv --python 3.11
uv venv --python 3.12
```

###### Activar el entorno virtual

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows (CMD):**

```cmd
.venv\Scripts\activate
```

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

###### Desactivar el entorno virtual

```bash
deactivate
```

###### Ejecutar sin activar el entorno (recomendado con uv)

```bash
uv run python script.py
uv run pytest
uv run flask run
```

---

##### Gestión de Versiones de Python

`uv` puede instalar y gestionar versiones de Python sin necesidad de `pyenv`.

###### Ver versiones de Python disponibles

```bash
uv python list
```

###### Instalar una versión de Python

```bash
uv python install 3.11
uv python install 3.12
uv python install 3.13
```

###### Instalar múltiples versiones

```bash
uv python install 3.11 3.12 3.13
```

###### Ver versiones instaladas

```bash
uv python list --only-installed
```

###### Establecer versión de Python para el proyecto

```bash
uv python pin 3.14.10 --global
```

🔗 [Python version files](https://docs.astral.sh/uv/concepts/python-versions/#python-version-files)

A global `python-version` file can be created in the user configuration directory with the uv python pin `--global command`.

###### Establecer versión de Python globalmente

```bash
uv python pin 3.11
```

Esto crea o actualiza el archivo `.python-version`.

###### Encontrar ruta de Python

```bash
uv python find
uv python find 3.11
```

##### Herramientas Globales (uv tool)

Permite instalar herramientas de línea de comandos de forma global, aisladas del sistema.

###### Instalar una herramienta global

```bash
uv tool install black
uv tool install ruff
uv tool install httpie
uv tool install yt-dlp
uv tool install cookiecutter
```

La forma recomendada de agregar Ruff a un proyecto es como una dependencia de desarrollo:

🔗 [Managing dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/) ↗️

```bash
uv add --dev ruff
```

Confirmar la instalación:

```bash
uv ruff --version
```

Linting con `ruff check`

```bash
# Revisa todos los archivos en el directorio actual
uv run ruff check .

# Revisa un archivo específico
uv run ruff check src/main.py

# Revisa un directorio específico
uv run ruff check src/

# Arreglar automáticamente los problemas encontrados en el directorio actual
uv run ruff check --fix .

# Arreglar automáticamente los problemas encontrados en el directorio actual, solo los problemas de tipo I001
uv run ruff check --fix --select I001 .

# Arreglar automáticamente los problemas encontrados en un archivo específico
# solo los problemas de tipo E501 en el archivo especificado
uv run ruff check --fix --select E501 folder/main.py

# Arreglar automáticamente los problemas encontrados en el directorio actual, solo los problemas de tipo I
uv run ruff check --select I --fix .
```

Formatting con `ruff check`

```bash
# Formatee todos los archivos Python
uv run ruff format .

# Revisar si los archivos están formateados correctamente sin modificarlos
uv run ruff format --check .

# Mostrar un diff de lo que cambiaría
uv run ruff format --diff .
```

##### Ejecutar herramienta sin instalar (temporal)

```bash
uvx black mi_archivo.py
uvx ruff check .
uvx pytest
```

> `uvx` es un atajo de `uv tool run`

##### Actualizar una herramienta

```bash
uv tool upgrade black
```

##### Actualizar todas las herramientas

```bash
uv tool upgrade --all
```

##### Ver herramientas instaladas

```bash
uv tool list
```

##### Desinstalar una herramienta

```bash
uv tool uninstall black
```

###### Comandos de pip compatibles

`uv` incluye una interfaz compatible con `pip` para facilitar la migración.

###### Instalar paquetes

```bash
uv pip install requests
uv pip install -r requirements.txt
uv pip install "django>=4.2,<5.0"
```

###### Desinstalar paquetes

```bash
uv pip uninstall requests
uv pip uninstall -y requests   # sin confirmación
```

###### Listar paquetes instalados

```bash
uv pip list
uv pip list --outdated         # paquetes con actualizaciones disponibles
```

###### Ver info de un paquete

```bash
uv pip show requests
```

###### Verificar dependencias rotas

```bash
uv pip check
```

###### Exportar dependencias

```bash
uv pip freeze > requirements.txt
```

###### Instalar en modo editable (desarrollo)

```bash
uv pip install -e .
```

###### Forzar reinstalación

```bash
uv pip install --force-reinstall requests
```

##### Ejecutar Scripts

###### Ejecutar un script Python

```bash
uv run script.py
uv run python script.py
```

###### Ejecutar con dependencias inline (PEP 723)

Puedes declarar dependencias directamente en el script:

```python
# script.py
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests",
#   "rich",
# ]
# ///

import requests
from rich import print
print(requests.get("https://api.github.com").json())
```

```bash
uv run script.py   # instala dependencias automáticamente
```

###### Ejecutar módulos

```bash
uv run -m pytest
uv run -m http.server 8080
```

###### Ejecutar comandos del entorno

```bash
uv run flask run
uv run uvicorn main:app --reload
uv run manage.py runserver
```

##### Árbol de Dependencias

###### Ver árbol completo del proyecto

```bash
uv tree
```

###### Ver árbol de un paquete específico

```bash
uv tree --package requests
```

###### Ver dependencias inversas (qué usa este paquete)

```bash
uv tree --invert --package urllib3
```

###### Ver árbol con profundidad limitada

```bash
uv tree --depth 2
```

Ejemplo de salida:

```
mi-proyecto v0.1.0
├── requests v2.31.0
│   ├── certifi v2024.2.2
│   ├── charset-normalizer v3.3.2
│   ├── idna v3.6
│   └── urllib3 v2.2.1
└── fastapi v0.110.0
    ├── pydantic v2.6.4
    └── starlette v0.36.3
```

##### Archivo de Configuración

`uv` usa `pyproject.toml` como archivo principal de configuración.

Ejemplo de `pyproject.toml`

```toml
[project]
name = "mi-proyecto"
version = "0.1.0"
description = "Mi proyecto Python"
requires-python = ">=3.11"
dependencies = [
    "requests>=2.31.0",
    "fastapi>=0.110.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0",
    "black>=24.0",
    "ruff>=0.3.0",
]

[tool.uv]
dev-dependencies = [
    "pytest>=7.0",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

##### Configuración global de uv

En Linux/macOS: `~/.config/uv/uv.toml`

```toml
# Índice de paquetes alternativo
index-url = "https://pypi.org/simple"

# No crear entornos virtuales automáticamente
no-venv = false

# Cache
cache-dir = "~/.cache/uv"
```

##### Referencia rápida de comandos

###### Proyectos

| Comando          | Descripción                        |
| ---------------- | ---------------------------------- |
| `uv init nombre` | Crear proyecto nuevo               |
| `uv sync`        | Instalar dependencias del proyecto |
| `uv lock`        | Generar/actualizar lock file       |
| `uv build`       | Construir paquete distribuible     |
| `uv publish`     | Publicar en PyPI                   |

###### Dependencias

| Comando                | Descripción                       |
| ---------------------- | --------------------------------- |
| `uv add paquete`       | Agregar dependencia               |
| `uv add --dev paquete` | Agregar dependencia de desarrollo |
| `uv remove paquete`    | Eliminar dependencia              |
| `uv tree`              | Ver árbol de dependencias         |

###### Entornos

| Comando                 | Descripción                  |
| ----------------------- | ---------------------------- |
| `uv venv`               | Crear entorno virtual        |
| `uv venv --python 3.11` | Crear con versión específica |
| `uv run comando`        | Ejecutar en el entorno       |

###### Python

| Comando                  | Descripción                |
| ------------------------ | -------------------------- |
| `uv python list`         | Ver versiones disponibles  |
| `uv python install 3.12` | Instalar versión de Python |
| `uv python pin 3.11`     | Fijar versión del proyecto |

###### Herramientas globales

| Comando                   | Descripción                       |
| ------------------------- | --------------------------------- |
| `uv tool install paquete` | Instalar herramienta global       |
| `uv tool upgrade --all`   | Actualizar todas las herramientas |
| `uv tool list`            | Ver herramientas instaladas       |
| `uvx paquete`             | Ejecutar sin instalar             |

###### pip compatible

| Comando                    | Descripción           |
| -------------------------- | --------------------- |
| `uv pip install paquete`   | Instalar paquete      |
| `uv pip uninstall paquete` | Desinstalar paquete   |
| `uv pip list`              | Listar paquetes       |
| `uv pip freeze`            | Exportar dependencias |
| `uv pip check`             | Verificar conflictos  |

---
