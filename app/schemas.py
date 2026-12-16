from pydantic import BaseModel, Field, HttpUrl
class URLCreate(BaseModel):
    url: HttpUrl
    custom_alias: str | None = Field(default=None, min_length=4, max_length=16, pattern=r"^[A-Za-z0-9_-]+$")
class URLCreated(BaseModel):
    code: str
    short_url: str
    original_url: str
