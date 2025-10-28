from typing import Optional

from pydantic import BaseModel, EmailStr, conint
from datetime import datetime


########## USERS ############

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str


##### POSTS ##########
class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass



class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner : UserOut

    class Config:
        orm_mode = True

class PostOut(PostBase):
    post: Post
    votes: int
    class Config:
        orm_mode = True


######## TOKEN ###########
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id : Optional[str] = None


####### Votes ########
class Vote(BaseModel):
    dir: conint(le=1)
    post_id: int