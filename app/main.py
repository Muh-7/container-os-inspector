
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.monitor import (
    get_system_info,
    get_resource_usage,
    get_processes,
    get_container_info,
    run_sleep_command,
    get_events,
    get_nginx_logs

)

app = FastAPI(title="Container OS Inspector")

# Static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# HTML templates
templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"title": "Container OS Inspector"}
    )


@app.get("/api/system")
async def system_info():
    return get_system_info()


@app.get("/api/resources")
async def resource_usage():
    return get_resource_usage()


@app.get("/api/processes")
async def processes():
    return get_processes()


@app.get("/api/container")
async def container_info():
    return get_container_info()


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "application": "inspector_app"
    }



@app.post("/api/actions/sleep")
def execute_sleep():
    return run_sleep_command()


@app.get("/api/events")
async def events():
    return {"events": get_events()}




@app.get("/api/nginx-logs")
def nginx_logs():
    return {"logs": get_nginx_logs()}
