from fastapi import APIRouter, HTTPException, Depends
from app.schemas import CreateMovie, MovieResponse
from app.database import get_session
from sqlalchemy.orm import Session
from app.utils import get_current_user
from app.models import Movie, User
from typing import List


movies_router = APIRouter()


@movies_router.post("/add-movie")
def add_movie(
    movie: CreateMovie,
    user = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    new_movie = Movie(
        user_id = user.id,
        title = movie.title,
        description = movie.description,
        watched = movie.watched
    )
    session.add(new_movie)
    session.commit()
    session.refresh(new_movie)
    return {"msg": "movie added successfuly"}


@movies_router.get("/my-movies", response_model=List[MovieResponse])
def get_users_movies(
    user = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    movies = session.query(Movie).filter(Movie.user_id == user.id).all()
    return movies


@movies_router.delete("/delete-movie/{movie_id}")
def delete_movie(
    user = Depends(get_current_user),
    movie_id = int,
    session: Session = Depends(get_session)
):
    movie_to_delete = session.query(Movie).filter(Movie.id == movie_id).first()
    if not movie_to_delete:
        raise HTTPException(status_code=404, detail="Movie not found")
    if movie_to_delete.user_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    session.delete(movie_to_delete)
    session.commit()
    return {"msg": "movie deleted successfuly"}


@movies_router.patch("/update-movie-status/{movie_id}")
def update_movie(
    user = Depends(get_current_user),
    movie_id = int,
    session: Session = Depends(get_session)
):
    movie_to_update = session.query(Movie).filter(Movie.id == movie_id).first()
    if not movie_to_update:
        raise HTTPException(status_code=404, detail="Movie not found")
    if movie_to_update.user_id != user.id:
        raise HTTPException(status_code=403, detail="Not allowed")
    
    movie_to_update.watched = True
    session.commit()
    return {"msg": "Movie marked as watched"}    