from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from api.models import Subject, User, UserSubject


class Repo:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add_user(self, data: dict[str, int | str]) -> User:
        user = User(**data)
        self._session.add(user)
        await self._session.commit()
        await self._session.refresh(user)
        return user

    async def get_user_by_tg_user_id(self, tg_user_id: int) -> User | None:
        stmt = select(User).where(User.tg_user_id == tg_user_id)
        res = await self._session.execute(stmt)
        return res.scalar_one_or_none()

    async def get_subject_by_name(self, subject_name: str) -> Subject | None:
        stmt = select(Subject).where(Subject.name == subject_name)
        res = await self._session.execute(stmt)
        return res.scalar_one_or_none()

    async def add_user_subject_score(self, user_id: int, subject_id: int, score: int) -> UserSubject:
        user_subject = UserSubject(user_id=user_id, subject_id=subject_id, score=score)
        self._session.add(user_subject)
        await self._session.commit()
        await self._session.refresh(user_subject)
        return user_subject

    async def get_user_subjects_scores(self, user_id: int) -> list[UserSubject]:
        stmt = select(UserSubject).options(joinedload(UserSubject.subject)).where(UserSubject.user_id == user_id)
        res = await self._session.execute(stmt)
        return res.scalars().all()

    async def get_all_subjects(self) -> list[Subject]:
        res = await self._session.execute(select(Subject))
        return res.scalars().all()
