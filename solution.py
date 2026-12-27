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
