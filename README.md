This is a python script I wrote to compute B.D Yallop's q-test
from a technical note published in HMNAO in 1997

I used his q-test formula and PyEphem library to create a funtion
that computes q-values for a given location and date

## Run from the terminal

From this directory, pass longitude, latitude (both in decimal degrees), and
the date in `YYYY-MM-DD` format:

```sh
python Researchscript.py -71.06 42.36 2026-03-19
```

The script prints the visibility category and the calculated q-test value.
If you are using the project's virtual environment, run
`venv/bin/python Researchscript.py ...` instead.

This script was written as a part of data analysis part for my final research
question of "What affects visibility of Lunar crescent and can we predict it?" 
that I chose for my final research paper for my SCP101 course.