from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import  sessionmaker
# from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = 'postgresql+asyncpg://superuser:123@localhost/testdb'


engine = create_async_engine('DATABASE_URL', echo=True)



SessionLocal = sessionmaker(bind=engine, class_=AsyncSession)

with SessionLocal() as session:

    pass
#
# joe = UserBase(name="Joe", email="joe@example.com")
#
#
# def create_user(user: UserBase, session) -> None:
#     session.add(user)
#
#
# with Session() as session:
#     try:
#         create_user(joe, session)
#     except:
#         session.rollback()
#         raise
#     else:
#         session.commit()



# from sqlalchemy import select
#
# # какой-то код, например тот, который писали выше
#
# def get_by_name(name: str, session) -> list[UserBase]:
# 	statement = select(UserBase).where(UserBase.name == name)
# 	db_object = session.scalars(statement).one()
# 	return db_object
#
#
# with Session() as session:
#     print(get_by_name("Joe", session))
#
# def update(new_object: UserBase, session) -> None:
# 	session.merge(new_object)
#
# with Session() as session:
#     try:
#         joe = get_by_name("Joe", session)
#         joe.name = "Bob"
#         update(joe, session)
#     except:
#         session.rollback()
#         raise
#     else:
#         session.commit()
#
# def delete(name: str, session) -> UserBase:
# 	statement = select(UserBase).where(UserBase.name == name)
# 	db_object = session.scalars(statement).one()
#
# 	session.delete(db_object)
# 	return db_object
#
# with Session() as session:
#     try:
#         delete("Joe", session)
#     except:
#         session.rollback()
#         raise
#     else:
#         session.commit()
#



# Base = declarative_base()
