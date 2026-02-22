from typing import Type, TypeVar, AsyncGenerator
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

# Replace these with your actual imports
from database import get_db
from uow import AsyncUnitOfWork
from repository import UserRepository
from services import UserService
from schemas import UserCreate, UserResponse

router = APIRouter()

# 1. Setup TypeVars for perfect IDE autocomplete in your routes
S = TypeVar("S")
R = TypeVar("R")


# 2. The Generic Dependency Factory
def get_service(service_class: Type[S], repo_class: Type[R]):
    """
    Creates a FastAPI dependency that yields a fully initialized service
    wrapped in a Unit of Work transaction boundary.
    """

    async def dependency(
        session: AsyncSession = Depends(get_db),
    ) -> AsyncGenerator[S, None]:
        # 1. The transaction starts dynamically with the provided repo_class
        async with AsyncUnitOfWork(session, repo_class) as uow:
            # 2. Instantiate the service with the UoW
            service = service_class(uow)
            # 3. Yield it to the FastAPI route
            yield service
        # 4. The route finishes, and the AsyncUnitOfWork __aexit__ triggers (commit/rollback)

    return dependency


# 3. Your Route (Utterly clean and reusable)
@router.post("/users", response_model=UserResponse)
async def create_user_endpoint(
    data: UserCreate,
    # Pass the classes directly to the factory
    service: UserService = Depends(get_service(UserService, UserRepository)),
):
    # Your route calls the service method.
    # If this succeeds, the dependency automatically commits!
    return await service.create_user(data)
