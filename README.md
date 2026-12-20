# AthenaX

A lightweight, beginner-friendly Python helper module featuring terminal print shortcuts, date and time formatters, a simple Tkinter window helper, a countdown timer, and ASCII-art shape drawing.

> Previously published as `altray`.

## Installation

```bash
pip install athenax
```

## CLI Usage

Check the installed version from your terminal:

```bash
athenax -version
```

`athenax --version` is also supported and prints `athenax 1.0.0`.

## Quick Start

```python
import athenax

athenax.hello()
athenax.greet("Alex")
athenax.date()
athenax.time()
athenax.bar(10, "-")

s = athenax.shape()
s.diamond(4)
s.heart()
```

## Functions & Classes

### Basic Functions

- `hello()` — Prints `"Hello World!"`.
- `greet(name)` — Prints `"Hello <name>!"`.
- `raw_print(text)` — Prints `text` without adding a newline at the end.
- `numput(prompt="")` — Prompts for user input and converts it to a `float`.
- `love(loved_one)` — Prints `"I love you, <loved_one>."`.
- `iloveyou(name)` — Prints `"I love you, <name>."` (if added to your module).

### Calendar Functions

- `date()` — Prints the current local date in `DD-MM-YYYY` format.
- `time()` — Prints the current local time in 24-hour `HH:MM:SS` format.

### Utility Functions

- `bar(length, symbol)` — Prints `symbol` repeated `length` times on one line.
- `window(height, length, name)` — Opens a fixed-size, non-resizable Tkinter window titled `name`.
- `timer(seconds)` — Pauses execution by counting down one second at a time.
- `reverse_text(text)` — Returns `text` in reverse order.

### Shapes (`athenax.shape`)

Create an instance (`s = athenax.shape()`) to draw ASCII-art shapes using `*`:

- `s.triangle(height)` — Centered pyramid.
- `s.inverted_triangle(size)` — Upside-down centered pyramid (`size - 1` rows).
- `s.right_triangle(rows)` — Left-aligned growing triangle.
- `s.inverted_right_triangle(rows)` — Left-aligned shrinking triangle.
- `s.left_triangle(num)` — Right-aligned growing triangle.
- `s.inverted_left_triangle(num)` — Right-aligned shrinking triangle.
- `s.diamond(num)` — Diamond shape.
- `s.square(num)` — `num` x `num` square.
- `s.rectangle(height, length)` — `height` x `length` rectangle.
- `s.circle(radius)` — Filled circle adjusted for terminal character aspect ratio.
- `s.hollow_circle(radius)` — Hollow circle outline.
- `s.heart()` — Fixed 6x7 heart pattern.

## License

Copyright (c) 2026 Pizeltray Studios. All Rights Reserved.
