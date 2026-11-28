import duckdb

# Key finding: smoking is the biggest driver of insurance costs (~3.8x), then age (~1.9x). Region matter least (~1.2x).

# Q1: What does the data look like?
duckdb.sql("""
SELECT * FROM 'insurance.csv' LIMIT 5
""").show()
# Results - 1,337 people, 7 columns: age, sex, bmi, children, smoker, region, charges (yearly medical costs in $)

# Q2: What do smokers' records look like?
duckdb.sql("""
SELECT * FROM 'insurance.csv' 
WHERE smoker = 'yes' LIMIT 5 
""").show()
# Results - 5 smokers ranged from 16.8K to 39.6K, much higher than most non-smokers. 
# Still only 5 rows, so not proof

# Q3: How many people in the dataset smoke?
duckdb.sql("""
SELECT COUNT(*) FROM 'insurance.csv' 
WHERE smoker = 'yes' 
""").show()
# Results - 274 people smoke


# Q4: Do smokers pay more?
duckdb.sql("""
SELECT smoker, AVG(charges)
FROM 'insurance.csv'
GROUP BY smoker
""").show()
# Results - The average smoker pays roughly $32K whereas the average non-smoker pays roughly $8.4K


# Q5: Which region has the highest average charges?
duckdb.sql("""
SELECT region, AVG(charges)
FROM 'insurance.csv'
GROUP BY region
ORDER BY AVG(charges) DESC
""").show()
# Results - People from the southeast have the highest average medical costs, but the gap between regions is small. Highest vs lowest is only about $2400.

# Q6: How do insurance charges change with age?
duckdb.sql("""
SELECT CASE 
    WHEN age < 30 THEN '18-29'
    WHEN age < 45 THEN '30-44'
    ELSE '45-64'
    END AS age_group,
    AVG(charges)
FROM 'insurance.csv'
GROUP BY age_group
ORDER BY age_group
""").show()
# Results - Costs rise steadily with age. Those between ages 45-64 had the highest average medical costs per year on average at about $17,000, nearly double what 18-29 year olds paid. 

# Q7: What are the average charges in each regions, shown with
# each region's full name and the states it covers?

duckdb.sql("""
    SELECT r.region_name, r.example_states, AVG(charges) AS avg_charges 
    FROM 'insurance.csv' AS i
    JOIN 'regions.csv' AS r on i.region = r.region
    GROUP BY r.region_name, r.example_states
    ORDER BY avg_charges DESC
""").show()
# Results - same averages as Q5, which confirms the JOIN matched every row correctly