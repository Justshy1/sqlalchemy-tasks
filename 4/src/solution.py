from sqlalchemy import select

from models import Movie


# BEGIN (write your solution here)
def _format_movie(movie: Movie) -> str:
    return (
        f"{movie.title} by {movie.director}, "
        f"released on {movie.release_date}, "
        f"duration: {movie.duration} min, "
        f"genre: {movie.genre}, "
        f"rating: {movie.rating}"
    )


def get_all_movies(session) -> list[str]:
    stmt = select(Movie).order_by(Movie.title.asc())
    movies = session.scalars(stmt).all()
    return [_format_movie(movie) for movie in movies]


def get_movies_by_director(session, director_name: str) -> list[str]:
    stmt = (
        select(Movie)
        .where(Movie.director == director_name)
        .order_by(Movie.release_date.asc())
    )
    movies = session.scalars(stmt).all()
    return [_format_movie(movie) for movie in movies]


def get_top_rated_movies(session, n: int) -> list[str]:
    stmt = (
        select(Movie)
        .order_by(Movie.rating.desc())
        .limit(n)
    )
    movies = session.scalars(stmt).all()
    return [_format_movie(movie) for movie in movies]
# END

