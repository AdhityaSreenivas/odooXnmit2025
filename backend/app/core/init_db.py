from app.core.database import Base, engine
from app.models import user, project, task, membership

Base.metadata.create_all(bind=engine)
