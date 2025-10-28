
from fastapi import FastAPI

from .router import user, post, auth, votes

from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(swagger_ui_parameters={"syntaxHighlight": False})

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(post.router, tags=["Posts"])
app.include_router(user.router, tags=["Users"])
app.include_router(auth.router, tags=["Auth"])
app.include_router(votes.router, tags=["Vote"])







