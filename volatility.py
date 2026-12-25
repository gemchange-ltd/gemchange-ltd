"""A volatility shock on a synthetic market. Run with Python 3.9+."""
from math import sqrt
from random import Random
from statistics import mean

PATHS = 1000
WINDOW = 30
DECAY = 0.94
LOW, HIGH = 0.10, 0.40


def trial(seed):
    rng = Random(seed)
    # Squared daily returns in annualized units, assuming a known zero mean.
    variance = [(rng.gauss(0, LOW / sqrt(252)) ** 2) * 252 for _ in range(120)]
    ewma = LOW ** 2
    for observed in variance:
        ewma = DECAY * ewma + (1 - DECAY) * observed
    for day, target in enumerate([HIGH] * 10 + [LOW] * 30, 1):
        # Both predictions use only returns observed before this session.
        yield day, target, sqrt(mean(variance[-WINDOW:])), sqrt(ewma)
        observed = 252 * rng.gauss(0, target / sqrt(252)) ** 2
        variance.append(observed)
        ewma = DECAY * ewma + (1 - DECAY) * observed


if __name__ == '__main__':
    paths = [list(trial(seed)) for seed in range(PATHS)]
    print('Mean absolute error in annualized volatility percentage points')
    print('Phase                   Rolling 30     EWMA')
    for name, start, end in [('Shock', 1, 10), ('Recovery', 11, 40), ('Full period', 1, 40)]:
        rows = [row for path in paths for row in path if start <= row[0] <= end]
        rolling = mean(abs(r - target) for _, target, r, e in rows)
        ewma = mean(abs(e - target) for _, target, r, e in rows)
        print(f'{name:<23} {100*rolling:9.2f} {100*ewma:8.2f}')
