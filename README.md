# 14 · Overlapping substrings

Count every starting position of a nonempty search word, including overlaps.

## Worked example

```python
solve('aaaa', 'aa')
```

The function returns `3`.

The matches start at positions 0, 1 and 2. Moving forward one position lets the middle match share letters with both neighbors.

## Walk through the code

[solution.py](solution.py) explains each step in a comment. The example at the bottom runs when you start the file.

```python
# Define a function called solve. Its inputs are text, word.
def solve(text, word):
    # No matches have been found yet.
    count = 0
    # Include the last position where the whole word fits.
    for i in range(len(text) - len(word) + 1):
        # Test whether word begins exactly at index i.
        if text.startswith(word, i):
            # Count the match. The loop still advances by only one.
            count += 1
    # Report all matches.
    return count


# Run the example only when this file is executed directly.
if __name__ == "__main__":
    # Show the answer. Change this input to practice.
    print(solve('aaaa', 'aa'))
```

## Try it yourself

1. What will `solve('cat', 'cats')` return?
2. Where does ana occur in banana?

<details>
<summary>Check your answers</summary>

1. `0`
2. At indices 1 and 3.

</details>

## Run locally

Open a terminal in this folder with Python 3 installed. No extra packages are needed.

```bash
python solution.py
python test_solution.py
```

The first command prints `3`. The second runs [three checks](test_solution.py). In Jupyter, paste the solution into one cell and press **Shift + Enter**. Change the final example to test another input.
