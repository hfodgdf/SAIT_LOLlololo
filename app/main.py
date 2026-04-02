import fastapi
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from SAIT_LOLlololo.app.db import create_db_and_tables

app = fastapi.FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

@app.on_event("startup")
def on_startup():
	create_db_and_tables()

@app.get("/")
def home(request: fastapi.Request):
	return templates.TemplateResponse(request=request, 
																	 name="index.html", 
																	 context={"title": "Головна сторінка"})
