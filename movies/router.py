from fastapi import APIRouter

from app.movies.schemas import MovieRead
from app.movies import service


router = APIRouter(prefix="/movies", tags=["movies"])

@router.get("", response_model=list[MovieRead])
def get_movies():
    return service.list_movies()


@router.get("/{movie_id}", response_model=MovieRead)
def get_movie(movie_id: int):
    return service.get_movie(movie_id)

@router.post("/", response_model=MovieRead, status_code=201)
def create_movie(movie: MovieRead):
    return service.create_movie(movie)