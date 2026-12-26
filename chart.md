# A year in ink

The red line in my profile header tracks weekly GitHub contributions. Each dot marks a week with activity. The black curves show the same series with progressively more Gaussian smoothing toward the front. The mesh shows how short bursts of activity blend into longer trends.

The chart uses a square-root scale so quiet weeks remain visible alongside large spikes. The number at the top is the unscaled sum of contributions in GitHub’s public calendar, including any anonymized activity GitHub makes visible.

[The renderer](garden.py) reads the public calendar once a day. It draws the chart in Python with Newsreader Regular and exports an animated WebP and a [still image](activity.png) for readers who prefer reduced motion.

[View the update workflow](.github/workflows/garden.yml)
