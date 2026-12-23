from fastapi import HTTPException

from app.movies.schemas import MovieCreate

movies = [
    {"id": 1, "title": "Dune"},
    {"id": 2, "title": "Avengers"},
]


def list_movies():
    return movies

def get_movie(movie_id):
    for movie in movies:
        if movie["id"] == movie_id:
            return movie
    raise HTTPException(status_code=404, detail="Movie not found")

def create_movie(movie: MovieCreate):
    movie_dict = movie.model_dump()
    movies.append(movie_dict)
    return movie