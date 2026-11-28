# Insurance Cost Analysis

A project looking at what drives medical insurance costs. I used SQL to explore the data, built a regression model to predict charges, and used the Claude API to write a short summary of the results.

The data is a public, simulated dataset from the book Machine Learning with R. It has 1,337 people with their age, BMI, number of children, smoking status, region, and yearly charges.

## Files

- `queries.py`: SQL queries using DuckDB
- `model.py`: linear regression model using scikit-learn
- `summarize.py`: calculates averages with pandas and sends them to the Claude API for a written summary
- `regions.csv`: small lookup table I made for the SQL join

## Results

SQL:
- 274 people (about 20%) are smokers. They pay about 3.8 times more on average ($32,050 vs $8,436).
- People aged 45 to 64 pay about 1.9 times more than people aged 18 to 29.
- Region makes the smallest difference (about 1.2 times).

Model (tested on 20% of the data held out from training):
- First version: R² of 0.767, average error of $4,202.
- After adding a smoker x BMI interaction: R² of 0.864, average error of $2,807.
- BMI has almost no effect on charges for non-smokers, but for smokers each extra BMI point adds about $1,450.

## How to run

```
pip install pandas duckdb scikit-learn anthropic
python queries.py
python model.py
python summarize.py
```

`summarize.py` needs an Anthropic API key saved as the environment variable `ANTHROPIC_API_KEY`.
