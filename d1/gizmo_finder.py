with open('d1/input.txt', 'r') as f:
    s: str = f.readlines()
    s = [int(a.strip('\n')) for a in s]

count = {}
for v in s:
    count[v] = count.get(v, 0) + 1

x = sorted(count.items(), key=lambda item: item[1], reverse=True)

print(f"Highest occuring values are: {x[0][0]}:{x[0][1]}, {x[1][0]}:{x[1][1]}, {x[2][0]}:{x[2][1]}, result is {x[0][0]*x[1][0]*x[2][0]}")
print(f"Least occuring values are: {x[-1][0]}:{x[-1][1]}, {x[-2][0]}:{x[-2][1]}, {x[-3][0]}:{x[-3][1]}, result is {x[-1][0]*x[-2][0]*x[-3][0]}")
