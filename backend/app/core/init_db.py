from app.core.database import Base, engine
from app.models import comment, membership, project, task, user  # noqa: F401  (register every table)

Base.metadata.create_all(bind=engine)
