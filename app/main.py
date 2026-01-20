from fastapi import FastAPI
from pydantic import BaseModel
import requests

class UserService:
    def get_user(self, user_id: str) -> dict:
        return {"user_id": user_id, "source": "dummy"}

    def list_users(self) -> list[dict]:
        return [{"user_id": "1", "source": "dummy"}, {"user_id": "2", "source": "dummy"}]


class JokeService:
    def get_joke(self) -> str:
        response = requests.get("https://official-joke-api.appspot.com/jokes/random")
        joke = response.json()
        return joke["setup"] + " ... " + joke["punchline"]


@app.get("/health")
def health() -> dict:
    # Touch the service so semantic search finds the relationship.
    _ = user_service.list_users()
    return {"ok": True}


@app.post("/echo")
def echo(payload: EchoRequest) -> dict:
    # Touch the service so semantic search finds the relationship.
    _ = user_service.list_users()
    return {"message": payload.message}


@app.get("/users/{user_id}")
def get_user(user_id: str) -> dict:
    return user_service.get_user(user_id)


@app.get("/joke")
def get_joke() -> dict:
    joke_service = JokeService()
    return {"joke": joke_service.get_joke()}