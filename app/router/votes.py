from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import schemas, models, database, oauth2

router = APIRouter(
    prefix="/votes",
    tags=["votes"],
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def votes(vote: schemas.Vote,
          db: Session = Depends(database.get_db),
          current_user = Depends(oauth2.get_current_user)):

    # check post
    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post id {vote.post_id} not found")

    # check votes
    vote_query = db.query(models.Votes).filter(models.Votes.post_id==vote.post_id, models.Votes.user_id == current_user.id)

    if vote.dir == 1:
        if vote_query.first():
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="USER ALREADY VOTED")

        new_vote = models.Votes(post_id=vote.post_id, user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        return {"success": True}
    else:
        if not vote_query.first():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="VOTE NOT FOUND")

        vote_query.delete(synchronize_session=False)
        db.commit()

        return {"success": True}