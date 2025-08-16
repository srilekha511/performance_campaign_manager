from .campaign_service import load_campaign_df
from openai import OpenAI
from utils.report_formatter import generate_report_html

# Replace with your OpenAI API key or environment config
import os
os.environ["OPENAI_API_KEY"] = "your-openai-key"

client = OpenAI()

def perform_analysis(campaign_id):
    df = load_campaign_df(campaign_id)
    if df is None:
        return {"error": "Campaign not found"}

    # Simplify the data
    summary = df.describe(include='all').to_string()

    # Prompt for recommendations
    prompt = f"""
    Analyze the following campaign performance metrics and suggest improvements.
    Summary statistics:
    {summary}
    """
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a marketing analyst."},
            {"role": "user", "content": prompt},
        ]
    )

    recommendations = response.choices[0].message.content.strip().split('\n')
    platforms = df['Platform'].unique().tolist() if 'Platform' in df else ['Meta', 'YouTube', 'TikTok']
    cost_data = df['Cost Per Result'].tolist() if 'Cost Per Result' in df else [0]*len(platforms)

    html_report = generate_report_html(df, recommendations)

    return {
        "campaign_id": campaign_id,
        "metrics": {
            "platforms": platforms,
            "cost_per_result": cost_data,
        },
        "recommendations": recommendations,
        "report_html": html_report
    }