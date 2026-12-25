# How long does a shock linger?

Imagine ten turbulent trading days followed by a quiet month. A 30-day window keeps all ten turbulent days in the sample for the first 20 quiet days. Each new quiet return just replaces another quiet return. That’s why the black line below barely moves.

## Shock

![Average forecasts over 1,000 simulated paths. After session 10, the red line starts falling while the black line stays near 24% until session 31.](assets/shock.png)

The shaded region marks the shock. Each point is the average forecast made **before** that session. The grey line is the annualized volatility used to generate the returns.

## Sample

Each of 1,000 independent synthetic paths starts with 120 sessions at 10% annualized volatility. Volatility then rises to 40% for ten sessions and returns to 10% for 30 more. Daily returns are independent Gaussian draws with those prescribed scales.

## Window

Give each of the last 30 squared daily returns equal weight. Drop the oldest observation every day.
## Decay

The exponentially weighted moving average (EWMA) uses a decay factor of 0.94. Carry forward 94% of yesterday’s variance estimate and give 6% to the latest squared return. An observation loses half its weight in about 11 sessions.

Both methods assume zero mean returns. I convert variance to annualized volatility by multiplying daily variance by 252 and taking the square root.

## Results

| Forecast period | 30-day window | EWMA |
| --- | ---: | ---: |
| Shock · sessions 1–10 | 22.77 | 20.07 |
| Recovery · sessions 11–40 | 12.21 | 9.87 |
| Full period · sessions 1–40 | 14.85 | 12.42 |

The table reports mean absolute error in annualized volatility percentage points. Each forecast is scored against the known volatility for that day before averaging over paths and sessions.

In this setup, EWMA reduces error by about 16% overall. The ranking flips near the end of the recovery. Once the shock has rolled out of the 30-day window, EWMA still gives it some weight.

The shock length matters here. A different duration, a different decay factor, or real market data could change the result. The next test is to compare both methods with a neural network on a chronological holdout.

## Reproduce the table

Download [volatility.py](volatility.py) and run `python3 volatility.py` with Python 3.9 or later. The script uses the standard library and seeds 0 through 999.
