import numpy as np

m = np.loadtxt('d3/input.txt', dtype=str, comments=None)

w0 = len(m[:])
window_size = len(m[:])
count = 0
rot = True
while window_size > 1:
    x = w0 - window_size
    for i in range(0, x+1):
        for k in range(0, x+1):
            # Part 1: Don't check rotation
            if not rot:
                if m[i][k] == '#' and m[i+window_size-1][k] == '#' and m[i][k+window_size-1] == '#' and m[i+window_size-1][k+window_size-1] == '#':
                    count+=1
            else:
            # Part 2: Check rotation
                for r in range(0, window_size - 1):
                    if m[i][k+r] == '#' and m[i+r][k+window_size-1] == '#' and m[i+window_size-1][k+window_size-1-r] == '#' and m[i+window_size-1-r][k] == '#':
                        count+=1
    window_size = window_size - 1
print(f"Number of square tress are: {count}")