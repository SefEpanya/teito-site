from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from routes.user import user_router

app = FastAPI(
    title="Teito Consulting, Teitohub",
    description="A consulting company specializing in IT solutions and services.",
    version="1.0.0"
)

# Configuration des templates
templates = Jinja2Templates(directory="templates")

# Inclusion des routes API depuis routes/user.py
app.include_router(user_router, prefix="/api/users")

# --- Routes des pages HTML ---

@app.get("/", tags=["Pages"])
def index(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="index.html"
    )

@app.get("/about", tags=["Pages"])
def about(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="about.html",
        context={"title": "About Us"}
    )

@app.get("/services", tags=["Pages"])
def services(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="services.html",
        context={"title": "Services"}
    )

@app.get("/learn", tags=["Pages"])
def learn(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="learn.html",
        context={"title": "Learn"}
    )

@app.get("/deals", tags=["Pages"])
def deals(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="deals.html",
        context={"title": "Deals"}
    )

@app.get("/blog", tags=["Pages"])
def blog(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="blog.html",
        context={"title": "Blog"}
    )

if __name__ == "__main__":
    import uvicorn
    # Attention: le fichier s'appelle maintenant index.py, donc on lance "index:app"
    uvicorn.run("index:app", reload=True)