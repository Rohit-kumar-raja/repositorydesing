from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models import UserModel


class BaseRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, model_class, id):
        return await self.session.get(model_class, id)

    async def get_all(self, model_class):
        return (await self.session.execute(select(model_class))).scalars().all()

    async def delete(self, instance):
        await self.session.delete(instance)
        await self.session.flush()

    async def update(self, instance):
        self.session.add(instance)
        await self.session.flush()

    async def add(self, instance):
        self.session.add(instance)
        await self.session.flush()


class UserRepository(BaseRepository):
    def __init__(self, session: AsyncSession):
        super().__init__(session)


class ProductRepository(BaseRepository):
    def __init__(self, session: AsyncSession):
        super().__init__(session)

    async def get_by_email(self, email: str):
        return (
            await self.session.execute(
                select(UserModel).where(UserModel.email == email)
            )
        ).scalar_one_or_none()
