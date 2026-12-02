from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, prod


def build_and_check(sizes):
    vertices = list(product(*(range(size) for size in sizes)))
    order = len(vertices)
    labels = {}
    for left, right in combinations(range(order), 2):
        first = vertices[left]
        second = vertices[right]
        coordinate = next(pos for pos, pair in enumerate(zip(first, second)) if pair[0] != pair[1])
        cycle = sizes[coordinate] == 5
        label = 0 if not cycle or (first[coordinate] - second[coordinate]) % 5 in (1, 4) else 1
        labels[left, right] = coordinate, label

    for left, middle, right in combinations(range(order), 3):
        assert not labels[left, middle] == labels[left, right] == labels[middle, right]

    totals = Counter(labels.values())
    for coordinate in range(len(sizes)):
        prefix_count = prod(sizes[:coordinate])
        fibre_size = order // prefix_count
        same_prefix = sum(
            vertices[left][:coordinate] == vertices[right][:coordinate]
            for left, right in labels
        )
        assert same_prefix == prefix_count * comb(fibre_size, 2)
        fraction = Fraction(same_prefix, comb(order, 2))
        assert fraction == Fraction(order - prefix_count, prefix_count * (order - 1))
        for (palette, _label), count in totals.items():
            if palette == coordinate:
                assert Fraction(count, comb(order, 2)) <= fraction <= Fraction(1, prefix_count)

    print(f'{sizes}: {order} vertices, {comb(order, 2)} edges, {comb(order, 3)} triples, {len(totals)} colour classes')


for sizes in ((2,), (5,), (2, 5), (5, 2, 5), (2, 5, 2, 5)):
    build_and_check(sizes)

for index in range(1, 64):
    ratio = Fraction(index ** index, (index + 1) ** (index + 1))
    assert ratio <= Fraction(1, index + 1) <= Fraction(1, 2)
print('Successive-term ratios of i^(-i): 63 exact checks, i = 1 through 63.')

for palette in (6, 8, 12, 16, 24, 32, 48):
    factorial_bound = Fraction(6 * factorial(palette), (palette + 1) ** (palette + 1))
    assert factorial_bound <= Fraction(6, palette + 1) < 1
print('Factorial-tail comparisons: 7 exact checks at r = 6, 8, 12, 16, 24, 32, 48.')
