from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
app =FastAPI()
templates = Jinja2Templates(directory="templates")
posts = [{
    "id": 1,
    "title": "First Post",
    "content": "This is the content of the first post.",
},
{
    "id": 2,
    "title": "Second Post",
    "content": "This is the content of the second post.",
}
]
@app.get("/",include_in_schema=False)
@app.get("/posts",include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request,"home.html",{"posts": posts,"title": "Home"})
@app.get("/api/posts")
def get_posts():
    return {"posts": posts}