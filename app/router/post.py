from fastapi import FastAPI, Depends, HTTPException, status, APIRouter, Response
from typing import List, Optional
from sqlalchemy import func
from sqlalchemy.orm import Session

from .. import models, schemas, oauth2
from ..database import get_db, engine

router = APIRouter(
    prefix="/posts",
)

@router.get("/", response_model=List[schemas.Post])
def get_posts(
        db: Session = Depends(get_db),
        current_user  = Depends(oauth2.get_current_user),
        limit: int = 10,
        skip: int = 0,
        search: Optional[str] = "",
    ):
    """
    get List of posts
    :return: list of posts
    """
    # cursor.execute("""SELECT * FROM posts""")
    # posts = cursor.fetchall()

    # posts = (db.query(models.Post)
    #          .filter(models.Post.title.contains(search))
    #          .limit(limit)
    #          .offset(skip)
    #          .all())

    posts = (db.query(models.Post, func.count(models.Votes.post_id).label("votes"))
                .join(models.Votes, models.Post.id == models.Votes.post_id, isouter=True)
                .group_by(models.Post.id)

                .filter(models.Post.title.contains(search))
                .limit(limit)
                .offset(skip)

                .all())


    return posts

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_post(
        post : schemas.PostCreate,
        db: Session = Depends(get_db),
        current_user = Depends(oauth2.get_current_user)
):
    """
    create new post
    :param db:
    :param post:
    :return:  created post
    """
    # cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *""",
    #                (post.title, post.content, post.published))
    # post = cursor.fetchone()
    # conn.commit()

    new_post = models.Post(owner_id=current_user.id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


@router.get("/{id}", response_model=schemas.Post)
def get_post(
        id : int,
        db: Session = Depends(get_db),
        current_user  = Depends(oauth2.get_current_user)):
    """
    get post by id
    :param db:
    :param id:
    :return:
    """
    # cursor.execute("""SELECT * FROM posts WHERE id = %s""", (id,))
    # post = cursor.fetchone()
    post_query = (db.query(models.Post, func.count(models.Votes.post_id).label("votes"))
                  .join(models.Votes, models.Post.id == models.Votes.post_id, isouter=True)
                  .group_by(models.Post.id)

                  .filter(models.Post.id == id))

    post = post_query.first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post not found : id =  {id}")

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You are not the owner")

    return post


@router.delete("/{id}")
def delete_post(
        id : int,
        db: Session = Depends(get_db),
        current_user = Depends(oauth2.get_current_user)
):
    """
    delete post by id
    :param db:
    :param id: path variable
    :return: status 204
    """
    # cursor.execute("""DELETE FROM posts WHERE id = %s""", (id,))
    # post = cursor.fetchone()
    # conn.commit()

    post_query = db.query(models.Post).filter(models.Post.id == id)

    post = post_query.first()

    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post id {id} is not found")

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not Authorized to perform requested actions")

    post_query.delete(synchronize_session=False)

    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}", response_model=schemas.Post)
def update_post(id: int,
                updated_post: schemas.PostCreate,
                db: Session = Depends(get_db),
                current_user  = Depends(oauth2.get_current_user)
                ):
    """
    update post
    :param id: update post id
    :param db:
    :param updated_post: updated post data
    :return:
    """
    # cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""",
    #                (post.title, post.content, post.published, id))
    # updated_post = cursor.fetchone()
    # conn.commit()

    post_query = db.query(models.Post).filter(models.Post.id == id)

    post = post_query.first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post id {id} is not found")

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not Authorized to perform requested actions")

    post_query.update(updated_post.dict(), synchronize_session=False)
    db.commit()

    return  post_query.first()