# The Pi Race

How close do four numerical methods get to π with the same number of steps?

This is an AI-assisted reconstruction based on the original portfolio simulator. The original Python file was unavailable. The numbers here are from the reconstruction.

Run `python pi_race.py` with Python 3.9 or newer. No packages are needed. The script regenerates results.csv and error.svg next to itself. Run `python -m unittest` to check the methods.

![Absolute error by step count](error.svg)

Each step contributes one Basel term, one Wallis factor or one midpoint sample. The graph compares accuracy at equal step counts. It does not measure execution time. Both axes use logarithmic scales. Each horizontal grid interval represents a factor of 100 in absolute error.

At 5,000 steps the Gaussian estimate misses π by about 0.000000097. The quarter-circle error is about ten times as large. The Gaussian method squares the integral of exp(−x²) from −4 to 4. Even perfect integration over that interval leaves out the tails. A useful follow-up is to change the bounds and check how the error floor moves.

The browser uses ordinary sums while Python uses math.fsum. The last few digits may differ.
