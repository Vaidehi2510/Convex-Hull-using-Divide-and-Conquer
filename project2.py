import random
import time

# -------------------------
# Step 1: Orientation utility
# -------------------------
def orientation(p, q, r):
    """Return orientation of ordered triplet (p, q, r)
       -1 --> counterclockwise
        1 --> clockwise
        0 --> collinear
    """
    val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
    if val > 0:
        return 1
    elif val < 0:
        return -1
    else:
        return 0

# -------------------------
# Step 2: Base case function
# -------------------------
def brute_force_hull(points):
    """Find convex hull for <=5 points using simple brute-force method"""
    n = len(points)
    if n <= 1:
        return points

    hull = []
    for i in range(n):
        for j in range(i + 1, n):
            left = right = 0
            for k in range(n):
                if k != i and k != j:
                    val = orientation(points[i], points[j], points[k])
                    if val == -1:
                        left += 1
                    elif val == 1:
                        right += 1
            # If all points are on one side, edge (i, j) is part of the hull
            if left == 0 or right == 0:
                hull.append(points[i])
                hull.append(points[j])

    # Remove duplicates and sort in order of appearance
    hull = sorted(list(set(hull)))
    return hull

# -------------------------
# Step 3: Tangent finding
# -------------------------
def find_upper_tangent(left, right):
    """Find upper tangent between left and right hulls"""
    i = left.index(max(left, key=lambda p: p[0]))   # rightmost point of left hull
    j = right.index(min(right, key=lambda p: p[0])) # leftmost point of right hull

    done = False
    while not done:
        done = True
        while orientation(right[j], left[i], left[(i - 1) % len(left)]) >= 0:
            i = (i - 1) % len(left)
        while orientation(left[i], right[j], right[(j + 1) % len(right)]) <= 0:
            j = (j + 1) % len(right)
            done = False
    return i, j

def find_lower_tangent(left, right):
    """Find lower tangent between left and right hulls"""
    i = left.index(max(left, key=lambda p: p[0]))
    j = right.index(min(right, key=lambda p: p[0]))

    done = False
    while not done:
        done = True
        while orientation(left[i], right[j], right[(j - 1) % len(right)]) >= 0:
            j = (j - 1) % len(right)
        while orientation(right[j], left[i], left[(i + 1) % len(left)]) <= 0:
            i = (i + 1) % len(left)
            done = False
    return i, j

# -------------------------
# Step 4: Merge two hulls
# -------------------------
def merge_hulls(left, right):
    """Merge two convex hulls into one using tangents"""
    upper_left, upper_right = find_upper_tangent(left, right)
    lower_left, lower_right = find_lower_tangent(left, right)

    merged = []

    # Add left hull points from lower_left to upper_left (clockwise)
    i = lower_left
    merged.append(left[i])
    while i != upper_left:
        i = (i + 1) % len(left)
        merged.append(left[i])

    # Add right hull points from upper_right to lower_right (clockwise)
    i = upper_right
    merged.append(right[i])
    while i != lower_right:
        i = (i + 1) % len(right)
        merged.append(right[i])

    return merged

# -------------------------
# Step 5: Divide and Conquer
# -------------------------
def divide_and_conquer(points):
    """Main recursive divide and conquer function"""
    n = len(points)
    if n <= 5:
        return brute_force_hull(points)

    mid = n // 2
    left = divide_and_conquer(points[:mid])
    right = divide_and_conquer(points[mid:])
    return merge_hulls(left, right)

# -------------------------
# Step 6: Main driver to test for various n
# -------------------------
if __name__ == "__main__":
    ns = [10, 100, 500, 1200, 1755, 2200, 100000, 10000000]
    print("n\tExecution Time (seconds)")
    print("--------------------------------")
    for n in ns:
        # Generate n random points
        points = [(random.randint(0, 10000), random.randint(0, 10000)) for _ in range(n)]
        # Step 1: Sort by x then y
        points.sort(key=lambda p: (p[0], p[1]))

        start = time.time()
        hull = divide_and_conquer(points)
        end = time.time()

        print(f"{n}\t{end - start:.5f}")
