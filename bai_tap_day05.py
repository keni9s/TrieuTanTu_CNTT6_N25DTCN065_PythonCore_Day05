from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI()

# Dữ liệu đầu vào
LIBRARY_INFO = {
    "ten_thu_vien": "Thư viện Rikkei",
    "dia_chi": "123 Nguyễn Văn Cừ, Hà Nội",
    "gio_mo_cua": "08:00 - 21:00"
}

@app.get("/api/v1/health")
def health_check():
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": "library-management-api"
    }

@app.get("/api/v1/library-info")
def get_library_info():
    return LIBRARY_INFO