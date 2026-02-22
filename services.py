from models import UserModel
from repository import ProductRepository, UserRepository
from schemas import UserCreate, UserResponse
from uow import AsyncUnitOfWork


class UserService:
    def __init__(self, uow: AsyncUnitOfWork[UserRepository]):
        self.uow = uow

    async def create_user(self, data: UserCreate) -> UserResponse:
        user = UserModel(name=data.name, email=data.email)

        await self.uow.repo.add(user)

        return UserResponse.model_validate(user)


class ProductService:
    def __init__(self, uow: AsyncUnitOfWork[ProductRepository]):
        self.uow = uow

    # Implement product-related service methods here
    async def create_product(self, data):
        await self.uow.repo.add(data)

    async def get_product_by_email(self, email: str):
        return await self.uow.repo.get_by_email(email)
