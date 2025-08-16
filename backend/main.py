from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from services import campaign_service, analysis_service, report_service
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/campaigns")
def get_campaigns():
    return campaign_service.get_all_campaigns()

@app.post("/api/upload")
def upload(file: UploadFile = File(...)):
    campaign = campaign_service.save_campaign(file)
    return campaign

@app.get("/api/analysis/{campaign_id}")
def analyze(campaign_id: str):
    analysis = analysis_service.perform_analysis(campaign_id)
    return analysis

@app.get("/api/report/{campaign_id}/pdf")
def download_pdf(campaign_id: str):
    pdf_path = report_service.generate_pdf(campaign_id)
    return FileResponse(pdf_path, media_type='application/pdf', filename=f"{campaign_id}_report.pdf")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)