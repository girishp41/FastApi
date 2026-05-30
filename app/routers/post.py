from typing import Optional

from fastapi import FastAPI, Depends, HTTPException, status, Response, APIRouter
from sqlalchemy import func
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas
from app import oauth2

router = APIRouter(
    prefix="/posts", 
    tags=["Posts"]
)

# --- 1. READ ALL (सभी पोस्ट्स देखना) ---
# response_model=list[schemas.PostResponse]
@router.get("/",response_model=list[schemas.PostResponse])
def get_posts(db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user),
              limit: int = 10, skip: int = 0, search: Optional[str] = ""):
    posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    
    return posts # अब FastAPI इसे बिना किसी एरर के ऑटोमैटिक फॉर्मेट कर देगा
  


# --- 2. CREATE (नई पोस्ट बनाना - यूजर ID के साथ) ---
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.PostResponse)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    
    # [बदलाव]: पोस्ट डेटा के साथ लॉग-इन्ड यूजर की ID को जोड़ना
    new_post = models.Post(owner_id=current_user.id, **post.model_dump())
    
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


# --- 3. READ ONE (एक विशिष्ट पोस्ट देखना) ---
@router.get("/{id}", response_model=schemas.PostResponse)
def get_post(id: int, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    post = db.query(models.Post).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail=f"Post with id {id} not found")
    return post


# --- 4. DELETE (केवल अपनी पोस्ट हटाना) ---
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if not post:
        raise HTTPException(status_code=404, detail=f"Post with id {id} does not exist")

    # [बदलाव]: चेक करें कि क्या पोस्ट डिलीट करने वाला ही उसका असली मालिक है
    if post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Not authorized to perform requested action"
        )

    post_query.delete(synchronize_session=False)
    db.commit() 

    return Response(status_code=status.HTTP_204_NO_CONTENT)


# --- 5. UPDATE (केवल अपनी पोस्ट बदलना) ---
@router.put("/{id}", response_model=schemas.PostResponse)
def update_post(id: int, updated_post: schemas.PostCreate, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if not post:
        raise HTTPException(status_code=404, detail=f"Post with id {id} does not exist")

    # [बदलाव]: चेक करें कि क्या पोस्ट अपडेट करने वाला ही उसका असली मालिक है
    if post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Not authorized to perform requested action"
        )

    post_query.update(updated_post.model_dump(), synchronize_session=False)
    db.commit()

    return post_query.first()