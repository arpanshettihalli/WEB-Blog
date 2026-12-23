from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()
posts = [
{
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
@app.get("/",response_class=HTMLResponse)
@app.get("/posts",response_class=HTMLResponse)
def home():
    return f"<h1>Hello from fastapi-blog!</h1>"

@app.get("/api/posts")
def get_posts():
    return {"posts": posts}