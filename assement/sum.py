def find_pairs(arr, target):
    seen = set()
    pairs = set()

    for num in arr:
        complement = target - num

        if complement in seen:
            pair = tuple(sorted((num, complement)))
            pairs.add(pair)

        seen.add(num)

    return [list(pair) for pair in pairs]

print(find_pairs([1, 2, 3, 4, 5], 5))      # [[1, 4], [2, 3]]
print(find_pairs([2, 7, 11, 15], 9))       # [[2, 7]]
print(find_pairs([1, 1, 2, 3], 4))         # [[1, 3]]
print(find_pairs([3, 3, 3], 6))            #[3, 3]
print(find_pairs([1, 2, 3], 10))           