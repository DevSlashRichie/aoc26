from collections import Counter
import math

def part1(data: str) -> int:
    numbers = list(map(int, filter(lambda val: val.isnumeric(), data.split("\n"))))
    how_much = Counter(numbers)

    buckets = [[] for _ in range(len(how_much) + 1)]


    for k, v in how_much.items():
        buckets[v].append(k)

    ans = []

    for i in range(len(buckets) - 1, -1, -1):
        while len(ans) < 3 and buckets[i]:
            ans.append(buckets[i].pop())

    return math.prod(ans)

def part2(data: str) -> str:
    numbers = list(map(int, filter(lambda val: val.isnumeric(), data.split("\n"))))
    how_much = Counter(numbers)

    buckets = [[] for _ in range(len(how_much) + 1)]


    for k, v in how_much.items():
        buckets[v].append(k)

    ans = []

    for i in range(len(buckets)):
        while len(ans) < 3 and buckets[i]:
            ans.append(buckets[i].pop())

    return math.prod(ans)
