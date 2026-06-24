# Trailing Zeros of Factorial

A Python utility that calculates the number of trailing zeros in the factorial of a given integer $n$. 

## 📝 Description

This program provides a function `zeros(n)` that finds the number of trailing zeros in $n!$ (n-factorial). 

### How it Works (Current Implementation)
1. **Calculate the Factorial:** It loops from $1$ to $n$, multiplying the numbers together to compute the full factorial value.
2. **String Conversion:** It converts the resulting massive integer into a string.
3. **Reverse and Count:** It reverses the string and counts the consecutive `0` characters until it hits a non-zero digit.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed on your system.

### Installation
1. Clone this repository or copy the script into a local file named `trailing_zeros.py`.
2. No external dependencies are required; it uses standard Python built-in libraries.

### Usage
You can import the function into your own Python scripts or run it via an interactive shell:

```python
from trailing_zeros import zeros

# Example 1: 5! = 120 -> 1 trailing zero
print(zeros(5))  # Output: 1

# Example 2: 10! = 3,628,800 -> 2 trailing zeros
print(zeros(10)) # Output: 2