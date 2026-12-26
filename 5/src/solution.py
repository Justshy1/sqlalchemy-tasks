from sqlalchemy import select

from models import Director, Movie


# BEGIN (write your solution here)
def get_movies_with_directors(session) -> list[str]:
    stmt = (
        select(Movie, Director)
        .join(Director, Movie.director_id == Director.id)
        .order_by(Movie.title.asc())
    )
    rows = session.execute(stmt).all()
    return [
        f"{movie.title} by {director.name}, "
        f"released on {movie.release_date}, "
        f"duration: {movie.duration} min, "
        f"genre: {movie.genre}, "
        f"rating: {movie.rating}"
        for movie, director in rows
    ]
# END
