from fastapi import FastAPI
import Backend.app.config as config

settings = config.get_settings()
app = FastAPI()


@app.get("/")
async def read_root():
    try:
        return {"Hello": "World"}
    except Exception as e:
        return {"error": str(e)}

@app.get("/health-check")
async def health_check():
    try:
        return {"status": "healthy"}
    except Exception as e:
        return {"error": str(e)}

@app.get("/view-settings")
async def view_settings():
    try:
        return {"app_name": settings.app_name, "debug": settings.debug}
    except Exception as e:
        return {"error": str(e)}