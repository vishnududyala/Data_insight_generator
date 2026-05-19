"""
Data Insight Generator
----------------------
Upload any CSV file and get AI generated business insights,
summaries, trends, and recommendations using the Anthropic Claude API.

Requirements:
    pip install anthropic pandas

Usage:
    python data_insight_generator.py --file vgsales_1.csv
"""

import anthropic
import pandas as pd
import argparse
import sys
import json


def load_csv(filepath: str) -> pd.DataFrame:
    """Load CSV file and return a DataFrame."""
    try:
        df = pd.read_csv(filepath)
        print(f"\n✅ Loaded '{filepath}' successfully.")
        print(f"   Rows: {len(df)} | Columns: {len(df.columns)}")
        return df
    except FileNotFoundError:
        print(f"\n❌ File not found: {filepath}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error loading file: {e}")
        sys.exit(1)


def prepare_data_summary(df: pd.DataFrame) -> dict:
    """Generate a structured summary of the DataFrame for the LLM."""
    summary = {
        "shape": {"rows": len(df), "columns": len(df.columns)},
        "columns": list(df.columns),
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "missing_values": df.isnull().sum().to_dict(),
        "numeric_summary": {},
        "sample_data": df.head(5).to_dict(orient="records"),
    }

    # Add stats for numeric columns
    numeric_cols = df.select_dtypes(include="number").columns
    for col in numeric_cols:
        summary["numeric_summary"][col] = {
            "min": round(float(df[col].min()), 2),
            "max": round(float(df[col].max()), 2),
            "mean": round(float(df[col].mean()), 2),
            "median": round(float(df[col].median()), 2),
            "std": round(float(df[col].std()), 2),
        }

    # Add value counts for categorical columns (top 5)
    cat_cols = df.select_dtypes(include="object").columns
    summary["categorical_summary"] = {}
    for col in cat_cols:
        summary["categorical_summary"][col] = (
            df[col].value_counts().head(5).to_dict()
        )

    return summary


def generate_insights(summary: dict, focus: str = None) -> str:
    """Send data summary to Claude and get business insights."""

    client = anthropic.Anthropic()

    focus_prompt = f"\nFocus area requested by user: {focus}" if focus else ""

    prompt = f"""
You are a senior data analyst. Analyze the following dataset summary and provide clear, 
actionable business insights.

Dataset Summary:
{json.dumps(summary, indent=2)}
{focus_prompt}

Please provide:

1. OVERVIEW
   A brief 2-3 sentence description of what this dataset represents.

2. KEY FINDINGS
   The 3 to 5 most important patterns, trends, or anomalies you observe.

3. DATA QUALITY OBSERVATIONS
   Any missing values, outliers, or data issues that need attention.

4. BUSINESS RECOMMENDATIONS
   3 specific, actionable recommendations based on the data.

5. SUGGESTED NEXT STEPS
   What additional analysis would add the most value.

Be specific, concise, and avoid generic statements. Every insight should reference 
actual values or columns from the data.
"""

    print("\n⏳ Generating insights with Claude AI...\n")

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1500,
        messages=[{"role": "user", "content": prompt}],
    )

    return message.content[0].text


def save_report(insights: str, filepath: str):
    """Save the insights report to a text file."""
    report_path = filepath.replace(".csv", "_insights.txt")
    with open(report_path, "w") as f:
        f.write("DATA INSIGHT REPORT\n")
        f.write("=" * 60 + "\n\n")
        f.write(insights)
    print(f"\n💾 Report saved to: {report_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate AI powered business insights from a CSV file."
    )
    parser.add_argument(
        "--file", required=True, help="Path to the CSV file"
    )
    parser.add_argument(
        "--focus",
        required=False,
        help='Optional focus area e.g. "sales trends" or "customer churn"',
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="Save the insights report to a text file",
    )

    args = parser.parse_args()

    print("\n" + "=" * 60)
    print("       DATA INSIGHT GENERATOR — Powered by Claude AI")
    print("=" * 60)

    # Step 1: Load the CSV
    df = load_csv(args.file)

    # Step 2: Prepare data summary
    print("\n📊 Preparing data summary...")
    summary = prepare_data_summary(df)

    # Step 3: Generate insights
    insights = generate_insights(summary, focus=args.focus)

    # Step 4: Display insights
    print("\n" + "=" * 60)
    print("                    AI GENERATED INSIGHTS")
    print("=" * 60)
    print(insights)

    # Step 5: Optionally save report
    if args.save:
        save_report(insights, args.file)

    print("\n" + "=" * 60)
    print("✅ Done.")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
