current_loc = 0
waypoints = ['r', 'o', 'y','g', 'b', 'v']
tot_score = 0
part_2 = True

with open('d2/input.txt', 'r') as f:
    colors = list(f.readline())

if part_2:
    worst_waypoints = ['r', 'v', 'b', 'g', 'y', 'o']
    colors = sorted(colors, key=lambda char: worst_waypoints.index(char))

for color in colors:
    for n, p in enumerate(waypoints):
        if color == p:
            if n == current_loc:
                tot_score += len(waypoints)
            else:
                tot_score += (n-current_loc) % len(waypoints)
            current_loc = n
            break
print(f"Total score: {tot_score}")
