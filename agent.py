import anthropic
import pandas as pd
import os
import json
import re
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-haiku-4-5-20251001"

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def build_system_prompt(df: pd.DataFrame) -> str:
    col_info = "\n".join(
        f"- {col} ({df[col].dtype})" for col in df.columns
    )
    sample = df.head(3).to_string(index=False)

    return f"""You are a data analyst assistant. The user has uploaded a CSV dataset.

Dataset structure:
- Shape: {df.shape[0]} rows × {df.shape[1]} columns
- Columns:
{col_info}

Sample data (first 3 rows):
{sample}

Answer the user's questions clearly and concisely.
Always respond in the same language as the user.

When your answer contains ranked or comparative data (top N, by category, over time, etc.),
append a JSON block at the very end of your response using this exact format:

```chart
{{
  "type": "bar",
  "title": "Chart title",
  "x": ["label1", "label2", "label3"],
  "y": [100, 200, 300]
}}
```

Use "bar" for comparisons and rankings, "line" for time series.
Only include the chart block when it genuinely adds value. Never include it for purely textual answers."""


def parse_chart(response_text: str):
    """Extrait le bloc JSON chart de la réponse si présent."""
    pattern = r"```chart\s*(.*?)\s*```"
    match = re.search(pattern, response_text, re.DOTALL)
    if match:
        try:
            chart_data = json.loads(match.group(1))
            clean_text = response_text[:match.start()].strip()
            return clean_text, chart_data
        except json.JSONDecodeError:
            pass
    return response_text, None


def ask_claude(df: pd.DataFrame, question: str, history: list):
    system_prompt = build_system_prompt(df)
    messages = history + [{"role": "user", "content": question}]

    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=system_prompt,
        messages=messages
    )

    raw_text = response.content[0].text
    text, chart = parse_chart(raw_text)
    return text, chart