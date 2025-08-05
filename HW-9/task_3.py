class Range:
    """
    A class representing a numeric interval with optional step.

    Methods:
        contains(n): Returns True if n is within the range.
        overlaps(r): Returns True if another range overlaps with this one.
        merge(r): Merges another range if overlapping; returns True if successful.
    """
    def __init__(self, start, end, step=1):
        if end < start:
            raise ValueError("End must be greater than or equal to start.")
        self.start = start
        self.end = end
        self.step = step

    def contains(self, n):
        if self.start <= n <= self.end:
            return (n - self.start) % self.step == 0
        return False

    def overlaps(self, r):
        return not (self.end < r.start or r.end < self.start)

    def merge(self, r):
        if self.overlaps(r):
            new_start = min(self.start, r.start)
            new_end = max(self.end, r.end)
            self.start = new_start
            self.end = new_end

            return True
        return False

    def __str__(self):
        return f"[{self.start}, {self.end}]"

r1 = Range(1, 3)
r2 = Range(2, 5)

print(r1.contains(2))      #expected output -> True
print(r1.overlaps(r2))     #expected output -> True
r1.merge(r2)
print(r1)                  #expected output -> [1, 5]
