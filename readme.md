# Convex Hull using Divide and Conquer
This Python project implements the **Convex Hull** algorithm using a **Divide and Conquer** approach. The Convex Hull of a set of points is the smallest convex polygon that contains all the points.
---
## **Features**
- Handles small sets of points with a brute-force method.
- Efficiently merges larger point sets using divide and conquer.
- Finds **upper** and **lower tangents** to merge hulls.
- Measures execution time for different sizes of point sets.
---
## **How it works**
1. **Orientation Function**
   - Determines the orientation of three points.
   - Returns:
     - `1` for clockwise
     - `-1` for counterclockwise
     - `0` for collinear points
2. **Brute Force Hull**
   - Finds convex hull directly if points ≤ 5.
3. **Divide and Conquer**
   - Recursively divides points into two halves.
   - Computes convex hull for each half.
- Merges hulls using **upper** and **lower tangents**.
4. **Tangent Finding**
   - `find_upper_tangent` and `find_lower_tangent` find edges connecting left and right hulls.
5. **Merge Hulls**
   - Combines left and right hulls along tangents to form a complete convex hull.
6. **Main Driver**
   - Generates random points for different `n` values.
   - Sorts points.
   - Computes convex hull and prints execution time.
---
## **Usage**
1. Clone the repository.
2. Run the script:
 Py project2.py
