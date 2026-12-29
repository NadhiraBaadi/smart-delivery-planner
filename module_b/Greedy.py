#B1
def interval_scheduling(intervals):
    order = merge_sort(range(len(intervals)), key=lambda i: intervals[i][1])
    result, last_finish = [], 0
    for i in order:
        start, finish = intervals[i]
        if start >= last_finish:
            result.append(i)
            last_finish = finish
    return result

#B3
def fractional_knapsack(weights, values, capacity):
    n = len(weights)
    result = [0.0] * n
    order = merge_sort(range(n), key=lambda i: -(values[i] / weights[i]) if weights[i] > 0 else -INF)
    total = 0.0
    for i in order:
        if capacity <= 0:
            break
        if weights[i] <= capacity:
            result[i] = 1.0
            capacity -= weights[i]
            total += values[i]
        else:
            result[i] = capacity / weights[i]
            total += values[i] * result[i]
            capacity = 0
    return total, result