"""Finite counts of increasing-prefix backgammon outcomes."""

from collections import Counter
from itertools import product
from math import comb


def outcome(preferences):
    street = [0] * len(preferences)
    for car, preference in enumerate(preferences, 1):
        displaced = street[preference]
        street[preference] = car
        if displaced:
            street[street.index(0)] = displaced
    return tuple(street)


def walk_histograms(limit):
    state = Counter({(0, 0): 1})
    histograms = []
    for length in range(limit + 1):
        histograms.append({rank: count for (height, rank), count in state.items() if not height})
        if length == limit:
            break
        updated = Counter()
        for (height, rank), count in state.items():
            for change in (-1, 0, 1):
                new_height = height + change
                if new_height >= 0:
                    updated[new_height, rank + (new_height == 0)] += count
        state = updated
    return histograms


def coefficients(limit):
    catalan = [1]
    polynomials = [[1]]
    for degree in range(limit):
        result = [0, 0] + polynomials[degree]
        for index in range(degree + 1):
            for power, coefficient in enumerate(polynomials[degree - index], 1):
                result[power] -= catalan[index] * coefficient
        polynomials.append(result)
        catalan.append(sum(catalan[index] * catalan[degree - index] for index in range(degree + 1)))
    return polynomials, catalan


def verify():
    if not __debug__:
        raise RuntimeError("Run without optimization to enable comparisons.")
    limit = 24
    histograms = walk_histograms(2 * limit)
    motzkin = [sum(histogram.values()) for histogram in histograms]
    polynomials, catalan = coefficients(limit)
    weights = [[1] * (limit + 1)]
    for _ in range(limit):
        previous = weights[-1]
        weights.append([sum(previous[1:rank + 2]) for rank in range(len(previous) - 1)])

    def signed(total, prefix):
        return sum(coefficient * motzkin[total - prefix + degree]
                   for degree, coefficient in enumerate(polynomials[prefix]))

    assert polynomials[3] == [0, -2, 2, -3, 3, -3, 1]
    # Coefficients of successive powers of the Motzkin series.
    powers = [[1] + [0] * limit]
    for _ in range(limit + 1):
        powers.append([sum(motzkin[j] * powers[-1][m-j] for j in range(m+1))
                       for m in range(limit+1)])
    for k in range(1, limit + 1):
        q = polynomials[k]
        assert len(q) == 2*k + 1 and q[0] == 0 and q[-1] == 1
        assert all((-1)**j * q[j] > 0 for j in range(1, 2*k+1))
        for m in range(limit-k+1):
            # Levinstein, Theorem 1, using Catalan's triangle.
            assert signed(k+m, k) == sum(
                ((k-i)*comb(k-1+i, i)//k) * powers[k+1-i][m] for i in range(k))
    for total in range(limit + 1):
        assert signed(total, total) == catalan[total]
        for prefix in range(total + 1):
            histogram = histograms[total - prefix]
            assert signed(total, prefix) == sum(count * weights[prefix][rank] for rank, count in histogram.items())

    words = 0
    for total in range(8):
        counts = Counter(outcome(word) for word in product(range(total), repeat=total))
        words += sum(counts.values())
        for prefix in range(total + 1):
            target = tuple(range(1, prefix + 1)) + tuple(range(total, prefix, -1))
            assert signed(total, prefix) == counts[target], (total, prefix)

    print(f'Parking simulation: {words:,} preference words, all 36 pairs 0 <= k <= n <= 7.')
    print('Motzkin path rank dynamic program: all 325 pairs 0 <= k <= n <= 24.')
    print('Levinstein convolution agrees for all 300 pairs with 1 <= k <= n <= 24.')
    print('Alternating support agrees for 1 <= k <= 24. Catalan diagonal agrees through 24.')


if __name__ == '__main__':
    verify()
