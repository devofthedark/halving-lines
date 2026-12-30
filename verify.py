#!/usr/bin/env python3
"""Count halving lines in exact integer arithmetic. Python 3.8+, standard library only.

    python3 verify.py                check every file in points/ against the count in its name
    python3 verify.py FILE ...       check these files only
    python3 verify.py --self-test    check the counters on sets with a known answer and on bad input

One point per line: x y. A line through two of the n points is halving if the other n-2 points are split
as evenly as possible: (n-2)/2 on each side for even n, (n-3)/2 and (n-1)/2 for odd n.

Two counters that share no code must agree. Both reject three points on a line.
"""
import re
import sys
from functools import cmp_to_key
from itertools import combinations
from pathlib import Path


def by_sides(points):
    """For each pair, find the side of every other point from the sign of a determinant."""
    n, total = len(points), 0
    for i, j in combinations(range(n), 2):
        (ax, ay), (bx, by) = points[i], points[j]
        left = 0
        for k, (cx, cy) in enumerate(points):
            if k != i and k != j:
                det = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
                if det == 0:
                    raise ValueError("three points on a line")
                left += det > 0
        if abs(2 * left - (n - 2)) <= 1:
            total += 1
    return total


def by_rotation(points):
    """For each point p, rotate a line about p through the others in order of slope."""
    def order(u, v):
        cross = u[0] * v[1] - u[1] * v[0]
        return -1 if cross > 0 else 1 if cross < 0 else 0

    twice = 0
    for p in points:
        rays = []
        for q in points:
            if q == p:
                continue
            dx, dy = q[0] - p[0], q[1] - p[1]
            front = dx > 0 or (dx == 0 and dy > 0)
            rays.append((dx, dy, front) if front else (-dx, -dy, front))
        rays.sort(key=cmp_to_key(order))
        if any(order(u, v) == 0 for u, v in zip(rays, rays[1:])):
            raise ValueError("three points on a line")
        # The directed line starts just before the first slope, with exactly the front points on its left.
        left = sum(front for _, _, front in rays)
        for _, _, front in rays:
            others_left = left - 1 if front else left
            others_right = len(rays) - 1 - others_left
            if abs(others_left - others_right) <= 1:
                twice += 1
            left += -1 if front else 1
    if twice % 2:
        raise AssertionError("each line must be met from both of its points")
    return twice // 2


def halving_lines(points):
    if len(points) < 3 or len(set(points)) != len(points):
        raise ValueError("fewer than three points, or a repeated point")
    a, b = by_sides(points), by_rotation(points)
    if a != b:
        raise AssertionError("the two counters disagree: %d and %d" % (a, b))
    return a


def read(path):
    points = []
    for line in Path(path).read_text().splitlines():
        if line.strip():
            x, y = line.split()
            points.append((int(x), int(y)))
    return points


def check(path):
    name = re.fullmatch(r"n(\d+)_h(\d+)\.txt", Path(path).name)
    if not name:
        print("%s: the name must look like n36_h91.txt" % path)
        return False
    n, expected = map(int, name.groups())
    try:
        points = read(path)
        if len(points) != n:
            raise ValueError("%d points, not %d" % (len(points), n))
        found = halving_lines(points)
    except (ValueError, AssertionError) as error:
        print("%s: FAILED, %s" % (Path(path).name, error))
        return False
    print("%s: %d points, no three on a line, %d halving lines, %s"
          % (Path(path).name, n, found, "ok" if found == expected else "FAILED, expected %d" % expected))
    return found == expected


def self_test():
    def convex(n):
        return [(x, x * x) for x in range(n)]

    # Convex position: n/2 halving lines for even n, n for odd n.
    for n in range(3, 16):
        assert halving_lines(convex(n)) == (n if n % 2 else n // 2), n
    # A triangle with a point inside has the known maximum h(4) = 3.
    assert halving_lines([(0, 0), (4, 0), (0, 4), (1, 1)]) == 3
    # A convex quadrilateral with a vertical diagonal.
    assert halving_lines([(0, 0), (0, 5), (3, 2), (-3, 1)]) == 2
    for bad in ([(0, 0), (1, 1), (2, 2), (5, 0)], [(0, 0), (0, 0), (1, 2), (5, 0)], [(3, 0), (3, 1), (3, 7), (0, 0)]):
        for counter in (by_sides, by_rotation, halving_lines):
            if counter is not halving_lines and len(set(bad)) < len(bad):
                continue
            try:
                counter(bad)
            except ValueError:
                continue
            raise AssertionError("%s accepted %s" % (counter.__name__, bad))
    print("self-test: ok")
    return True


def main(arguments):
    if arguments == ["--self-test"]:
        return self_test()
    files = arguments or sorted((Path(__file__).resolve().parent / "points").glob("*.txt"))
    if not files:
        print("no point files found")
        return False
    return all([check(f) for f in files])


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
