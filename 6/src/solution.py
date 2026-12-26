from sqlalchemy import select
from sqlalchemy.orm import joinedload

from models import Movie


# BEGIN (write your solution here)
def get_movies_with_directors(session) -> list[Movie]:
    stmt = (
        select(Movie)
        .options(joinedload(Movie.director))
        .order_by(Movie.title.asc())
    )
    return list(session.scalars(stmt).unique().all())
# END
