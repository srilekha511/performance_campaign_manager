import pandas as pd

def generate_report_html(df: pd.DataFrame, recommendations: list) -> str:
    html = "<h2>Campaign Metrics Overview</h2>"
    html += df.head().to_html(index=False)
    html += "<h3>Recommendations</h3><ul>"
    for rec in recommendations:
        html += f"<li>{rec}</li>"
    html += "</ul>"
    return html