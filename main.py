from fastapi import FastAPI
from userroute import router

app=FastAPI()
app.include_router(router=router)



@app.on_event("startup")
async def startup():
    # Create tables on startup (for demo purposes)
    from database import engine
    from models import Base

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)