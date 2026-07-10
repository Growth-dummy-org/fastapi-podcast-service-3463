from pydantic import BaseModel


class Podcast(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
