# Data Insight Generator — Powered by Claude AI

A GenAI powered command line tool that analyzes any CSV dataset and automatically generates business insights, trend analysis, data quality observations, and actionable recommendations using the Anthropic Claude API.

---

## Demo

Running the tool on a 16,598 row Video Game Sales dataset:

```
====================================================
     DATA INSIGHT GENERATOR — Powered by Claude AI
====================================================

✅ Loaded 'vgsales_1.csv' successfully.
   Rows: 16598 | Columns: 11

📊 Preparing data summary...
⏳ Generating insights with Claude AI...

====================================================
              AI GENERATED INSIGHTS
====================================================

1. OVERVIEW
   This dataset contains 16,598 video game titles spanning 1980–2020
   across four regions with sales data, genre classification, and
   publisher information.

2. KEY FINDINGS
   - Action games dominate with 3,316 titles (20% of catalog)
   - Sports genre shows disproportionate blockbuster potential
   - North America represents ~48% of average global sales
   - Global sales distribution is heavily hits-driven (mean 3.2x median)

3. DATA QUALITY OBSERVATIONS
   - 271 records (1.6%) missing release year — Medium severity
   - 58 records (0.3%) missing publisher data — Low severity
   - Duplicate titles detected across platform releases

4. BUSINESS RECOMMENDATIONS
   - Prioritize Sports genre investment on Nintendo platforms
   - Investigate Japan sales data for collection bias
   - Focus publisher partnerships on DS and PS2 ecosystems
```

---

## Features

- Accepts any CSV file as input with no configuration needed
- Generates a structured data summary including statistics, missing values, and categorical distributions
- Sends context aware prompts to Claude AI for domain specific business insights
- Supports optional focus areas to guide the analysis
- Saves the full report to a text file with a single flag
- Runs entirely from the command line with no UI required

---

## Tech Stack

- Python
- Anthropic Claude API (claude-opus-4-5)
- Pandas for data processing and statistical summarization
- argparse for CLI interface

---

## Installation

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/data-insight-generator.git
cd data-insight-generator
```

**2. Install dependencies**
```bash
pip install anthropic pandas
```

**3. Set your Anthropic API key**
```bash
echo 'export ANTHROPIC_API_KEY=your_api_key_here' >> ~/.zshrc
source ~/.zshrc
```
Get your free API key at platform.anthropic.com

---

## Usage

**Basic usage**
```bash
python data_insight_generator.py --file your_data.csv
```

**With a focus area**
```bash
python data_insight_generator.py --file your_data.csv --focus "revenue trends by region"
```

**Save the report to a file**
```bash
python data_insight_generator.py --file your_data.csv --save
```

---

## What the Tool Analyzes

| Section | Details |
|---|---|
| Overview | Dataset shape, column types, and domain summary |
| Key Findings | Top patterns, trends, and anomalies in the data |
| Data Quality | Missing values, outliers, and integrity issues |
| Recommendations | 3 specific actionable business recommendations |
| Next Steps | Suggested follow up analysis to add more value |

---

## Example Datasets to Try

- Video game sales data (vgsales.csv)
- Sales and revenue reports
- Customer transaction logs
- Inventory and supply chain data
- HR and employee records

---

## Author

Vishnu Vardhan Reddy Dudyala
[LinkedIn](https://www.linkedin.com/in/your-linkedin) | [Email](mailto:vardhanreddy1828@gmail.com)
