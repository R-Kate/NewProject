from datetime import datetime

from pydantic import BaseModel, ConfigDict
from datetime import datetime

class Users(BaseModel):
    id: int
    name: str
    age: int

    model_config = ConfigDict(str_max_length=20)


class Posts(BaseModel):
    id: int
    title: str
    user_id: int
    create_at: datetime

    model_config_posts: ConfigDict(str_max_length=20)


class Comments(BaseModel):
    id: int
    user_id: int
    title: str
    post_id: int
    create_at: datetime

