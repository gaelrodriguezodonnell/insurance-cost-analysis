import pandas as pd
df = pd.read_csv("insurance.csv")

smoker_avg = df.groupby("smoker")["charges"].mean()
region_avg = df.groupby("region")["charges"].mean()

df["age_group"] = pd.cut(df["age"], bins = [17, 29, 44, 64], labels=["18-29", "30-44", "45-64"])
age_avg = df.groupby("age_group", observed=True)["charges"].mean()

print(smoker_avg)
print(region_avg)
print(age_avg)

import anthropic

client = anthropic.Anthropic()

stats = f"""Average yearly insurance charges by smoker status:
{smoker_avg.round(0).to_string()}

By region:
{region_avg.round(0).to_string()}

By age group:
{age_avg.round(0).to_string()}"""

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1000,
    system="You write short, plain-English summaries of data for a non-technical insurance manager. Use only the numbers provided. Keep it under 150 words. Write in plain text with no markdown formatting. Show money amounts with dollar signs",
    messages=[{"role": "user", "content": f"Summarize the key findings from this insurance data:\n\n{stats}"}],
)

for block in response.content:
    if block.type == "text":
        print(block.text)

print("Input tokens:", response.usage.input_tokens)
print("Output tokens:", response.usage.output_tokens)

