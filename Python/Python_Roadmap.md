# Python Learning Roadmap — in roadmap.sh order

This guide follows the topic groups and progression shown in the [Python roadmap on roadmap.sh](https://roadmap.sh/python). The roadmap is a visual graph: the sections below preserve its topic clusters and related branches, but they are not all a single mandatory sequence. Start with the fundamentals, then work through the branches that fit your goals.

## 1. Basics

Build enough fluency to write small programs and understand how Python code runs. Practice each concept in short scripts rather than only reading about it.

1. **Basic syntax** — statements, indentation, comments, names, expressions, and how Python blocks are delimited.
2. **Variables and data types** — assignment and the core values: numbers, strings, booleans, `None`, and collections.
3. **Conditionals** — use `if`, `elif`, and `else` to select which code runs.
4. **Loops** — repeat work with `for` and `while`, and use loop control such as `break` and `continue` where appropriate.
5. **Type casting** — convert values deliberately, for example from text input to an integer, and handle conversions that can fail.
6. **Exceptions** — understand tracebacks and use `try`/`except` to handle expected errors without hiding unrelated failures.
7. **Functions and built-in functions** — define reusable behavior with parameters and return values; become familiar with built-ins such as `len`, `range`, `enumerate`, and `sum`.
8. **Lists, tuples, sets, and dictionaries** — choose a collection based on whether you need ordering, mutability, uniqueness, or key-based lookup.

**Practice milestone:** write a small command-line program that accepts input, validates it, stores several values in collections, and reports a result using functions.

## 2. Python data structures and algorithms

This branch develops problem-solving skills and helps you reason about how data is stored, searched, and reorganized. Learn the ideas first, then implement a few examples and compare them with Python’s built-in tools.

- **Arrays and linked lists** — compare indexed, contiguous-style sequences with nodes connected by references; in everyday Python, lists are dynamic arrays.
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

This branch is about finding dependencies, installing them, and making projects reproducible. You do not need to master every listed tool; understand the shared concepts, then choose a workflow.

- **PyPI** — the Python Package Index, where many third-party packages are published.
- **Pip** — install and manage packages from package indexes.
- **Conda** — manage packages and environments, including packages outside the Python-only ecosystem.
- **uv** — a fast tool for Python package and project workflows.
- **Poetry** — manage project dependencies, environments, and packaging.
- **Common packages** — learn to evaluate a dependency’s purpose, maintenance, documentation, and compatibility before adopting it.
- **`pyproject.toml` and configuration** — use the standard project configuration file to declare metadata and configure tools.
- **Pipenv, `virtualenv`, and `pyenv`** — related tools for dependency environments or Python interpreter versions; their responsibilities overlap only partly.
- **Environments** — isolate project dependencies so one project’s package versions do not unexpectedly affect another.

**Practice milestone:** create an isolated project environment, add one dependency, record project configuration, and verify that another developer could reproduce the setup.

References: [Python Packaging User Guide](https://packaging.python.org/), [PyPI](https://pypi.org/), and [the `pyproject.toml` specification](https://packaging.python.org/en/latest/specifications/pyproject-toml/).

## 6. Static typing

Type annotations describe the values a program expects. They improve readability and help tools find mistakes, but ordinary annotations do not validate incoming data at runtime.

- **`typing`** — describe function parameters, return values, collections, and structured data.
- **Pydantic** — validate and parse data at runtime using declared models; useful at application boundaries such as API requests.
- **Type checkers: mypy, pyright, and pyre** — analyze annotated code and report type inconsistencies. Pick one and learn its configuration instead of running all of them without a reason.

**Practice milestone:** add annotations to a small module and run a type checker; pay special attention to optional values and data read from files or APIs.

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

## Suggested way to follow the graph

1. Finish **Learn the basics** and write a few small programs.
2. Explore **data structures and algorithms**, **OOP**, and **modules/language features** as related but distinct branches.
3. Learn **project setup and environments** before accumulating dependencies; study **static typing** as you work on larger code.
4. Add **testing, formatting, and documentation** to projects early, then study **concurrency** when a real workload calls for it.
5. Choose **one framework** and build a complete small application; return to other branches when your goals require them.

The [live Python roadmap](https://roadmap.sh/python) is the source for the visual relationships and may change over time. Its [downloadable PDF](https://roadmap.sh/pdfs/roadmaps/python.pdf) shows the topic layout used to organize this guide. This document summarizes the topics in original wording rather than reproducing the roadmap’s full topic text.