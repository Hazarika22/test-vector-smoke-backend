from fastapi import FastAPI
from fastapi.responses import HTMLResponse

class Navbar:
    def __init__(self):
        self.items = ['Home', 'About', 'Contact']

    def render(self) -> str:
        navbar_content = '<nav>'
        for item in self.items:
            navbar_content += f'<a href="/{item.lower()}">{item}</a>'
        navbar_content += '</nav>'
        return navbar_content

navbar = Navbar()


@app.get("/")
def home() -> HTMLResponse:
    return HTMLResponse(f'<html><body>{{navbar.render()}}</body></html>', status_code=200)

@app.get("/about")
def about() -> HTMLResponse:
    return HTMLResponse(f'<html><body>{{navbar.render()}}</body></html>', status_code=200)

@app.get("/contact")
def contact() -> HTMLResponse:
    return HTMLResponse(f'<html><body>{{navbar.render()}}</body></html>', status_code=200)

@app.get("/health")
def health() -> dict:
    _ = user_service.list_users()
    return {'ok': True}

@app.post("/echo")
def echo(payload: EchoRequest) -> dict:
    _ = user_service.list_users()
    return {'message': payload.message}

@app.get("/users/{user_id}")
def get_user(user_id: str) -> dict:
    return user_service.get_user(user_id)