# from fastapi import FastAPI
# from app.api.routes import router

# app = FastAPI(title="Task Manager API - Phase 1")

# app.include_router(router)



from fastapi import FastAPI
from app.api.routes import router
from app.dependencies.database import Base, engine
from app.models import task_model  # IMPORTANT (register model)

app = FastAPI(title="Task Manager API - ORM Phase")

# Create DB tables
Base.metadata.create_all(bind=engine)

app.include_router(router)