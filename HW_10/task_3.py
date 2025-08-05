def mergeRanges(ranges):
    '''
    Merge overlapping or adjacent numeric intervals.
    Sort intervals by start. Use a list (heap) to keep merged intervals. If the current interval doesn’t
    overlap or touch the last merged interval, append it. Otherwise, merge by extending the end of the last interval.
    '''
    if not ranges:
        return []

    ranges.sort(key=lambda x: x[0])

    heap = [ranges[0]]
    for interval in ranges:
        if interval[0] > heap[-1][1]:
            heap.append(interval)
        else:
            heap[-1][1] = max(heap[-1][1], interval[1])
    return heap

print(mergeRanges([[1, 5], [2, 4], [8, 12], [10, 13]]))
# expected output: [[1, 5], [8, 13]]
print(mergeRanges([[1,5],[2,4]])) # [[1, 5]])
print(mergeRanges([[1,5],[5,6]])) # [[1, 6]])
print(mergeRanges([[1,5],[4,7],[6,8]])) # [[1, 8]])

def merge(intervals):
    '''
    Merge overlapping or adjacent intervals into combined intervals.Sort intervals, start with the first as merged. For each next interval,
    if it overlaps or touches the last merged interval, update the end; else append as a new interval.


    '''
    intervals.sort(key = lambda i : i[0])
    output = [intervals[0]]

    for start, end in intervals[1:]:
        lastEnd = output[-1][1]

        if start <= lastEnd:
            output[-1][1] = max(lastEnd, end)
        else:
            output.append([start, end])
    
    return output

print(merge([[1, 5], [2, 4], [8, 12], [10, 13]]))
# expected output: [[1, 5], [8, 13]]
