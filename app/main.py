from fastapi_offline import FastAPIOffline

from app.routers.tasks import router as task_router
from app.database import engine

from app import models


models.Base.metadata.create_all(bind=engine)

app = FastAPIOffline()

app.include_router(task_router)


