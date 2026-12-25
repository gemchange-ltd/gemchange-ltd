<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/activity.png">
  <img src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/activity.webp" width="100%" alt="gemchanger — a year of GitHub contributions. The red line shows weekly contributions.">
</picture>

I’m building a collection of small, reproducible experiments in quantitative finance and machine learning.

I start with a market question, write the simplest model I can, and test what a more complex one adds. The first question is [how long a volatility forecast should remember a shock](https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md).

<p><a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.py"><img src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/nav-code.png" alt="Python source" title="Python source" height="36"></a>&nbsp;<a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/chart.md"><img src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/nav-chart.png" alt="About the activity chart" title="About the activity chart" height="36"></a>&nbsp;<a href="https://github.com/gemchange-ltd/gemchange-ltd/commits/main/"><img src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/history.png" alt="Project history" title="Project history" height="36"></a>&nbsp;<a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md"><img src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/nav-note.png" alt="Read the study" title="Read the study" height="36"></a></p>

**Research interests**

- **Volatility** — How quickly should a forecast adjust when markets calm down?
- **Options** — When do option prices imply more volatility than we end up seeing?
- **Portfolio construction** — How much does a small forecasting error change the positions we take?

**Experiment 01 · How long does a shock linger?**

- **1,000 synthetic market paths** with a jump from 10% to 40% volatility for ten sessions.
- **20 quiet sessions** before the first shock observation dropped out of the 30-day window.
- **16% lower mean absolute error** when recent returns carried more weight, averaged across the shock and recovery.

Next I’ll test whether a neural network can beat both forecasts on historical data it hasn’t seen.

<p><a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md#sample"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-0.png"><img width="20%" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-0.webp" alt="Sample — 1,000 simulated paths" title="Sample — 1,000 simulated paths"></picture></a><a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md#shock"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-1.png"><img width="20%" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-1.webp" alt="Shock — 10 sessions" title="Shock — 10 sessions"></picture></a><a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md#window"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-2.png"><img width="20%" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-2.webp" alt="Window — 30 days" title="Window — 30 days"></picture></a><a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md#decay"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-3.png"><img width="20%" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-3.webp" alt="Decay — 0.94" title="Decay — 0.94"></picture></a><a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md#results"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-4.png"><img width="20%" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/field-4.webp" alt="Result — 16% lower mean absolute error" title="Result — 16% lower mean absolute error"></picture></a></p>
