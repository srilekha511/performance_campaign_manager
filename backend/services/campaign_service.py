import os
import uuid
import pandas as pd
from utils.database import CAMPAIGN_DIR, campaigns_db

os.makedirs(CAMPAIGN_DIR, exist_ok=True)

def save_campaign(file):
    campaign_id = str(uuid.uuid4())
    filename = f"{CAMPAIGN_DIR}/{campaign_id}.xlsx"
    with open(filename, "wb") as f:
        f.write(file.file.read())
    df = pd.read_excel(filename)
    campaign = {
        "id": campaign_id,
        "name": file.filename,
        "path": filename,
        "columns": list(df.columns)
    }
    campaigns_db[campaign_id] = campaign
    return campaign

def get_all_campaigns():
    return list(campaigns_db.values())

def load_campaign_df(campaign_id):
    campaign = campaigns_db.get(campaign_id)
    if not campaign:
        return None
    return pd.read_excel(campaign['path'])