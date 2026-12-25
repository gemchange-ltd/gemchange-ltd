<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/activity.png">
  <img src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/activity.webp" width="100%" alt="gemchanger — a year of GitHub contributions. The red line shows weekly contributions.">
</picture>

I write about markets and build small experiments in Python. I’m especially interested in what machine learning can add to the simpler models we use to price options and manage risk.

Right now I’m asking how long a volatility forecast should remember a bad week.

<p>
  <a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md"><img alt="Research note" height="36" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/note.png"></a>&nbsp;
  <a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.py"><img alt="Python code" height="36" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/code.png"></a>&nbsp;
  <a href="https://github.com/gemchange-ltd/gemchange-ltd/blob/main/chart.md"><img alt="About the chart" height="36" src="https://raw.githubusercontent.com/gemchange-ltd/gemchange-ltd/main/assets/chart.png"></a>
</p>

**Research interests**

- **Volatility** — How quickly should a forecast adjust when markets calm down?
- **Options** — When do option prices imply more volatility than we end up seeing?
- **Portfolio construction** — How much does a small forecasting error change the positions we take?

**Latest experiment** · [How long does a shock linger?](https://github.com/gemchange-ltd/gemchange-ltd/blob/main/volatility.md)

Across **1,000 simulated markets**, volatility jumped from 10% to 40% for ten sessions. Giving recent returns more weight cut the average forecast error by **16%** compared with a 30-day window. The 30-day forecast stayed almost flat for another 20 sessions after the shock ended.

**Next up** · Can a neural network beat both forecasts on historical data it hasn’t seen?
