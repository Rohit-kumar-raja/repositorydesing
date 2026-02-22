from typing import Type, Dict, Callable, Any
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from uow import AsyncUnitOfWork


# The Generic Factory
def get_service(
    service_class: Type, repo_classes: Dict[str, Type]
) -> Callable[[AsyncSession], Any]:

    async def _dependency(db: AsyncSession = Depends(get_db)):
        # 1. Create UoW with dynamic repos
        uow = AsyncUnitOfWork(session=db, repository_classes=repo_classes)

        # 2. Create and return Service
        return service_class(uow=uow)

    return _dependency
