
from datetime import datetime

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

class Users (Base):
    __tablename__ = "Users"

    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    name:Mapped[str] = mapped_column(String(30), nullable=False)
    age:Mapped[int] = mapped_column(Integer, nullable=False)

    # def __repr__(self) -> str:
    #     return f"Users(id={self.id}, name={self.name}, age={self.age})"



class Posts(Base):
    __tablename__ = "Servises"


    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    title :Mapped[str] = mapped_column(String, nullable=False)
    user_id :Mapped[int] = mapped_column(Integer, ForeignKey("users.id"), nullable=False)
    create_at:Mapped[datetime]=mapped_column(DateTime, default=datetime.utcnow)




class Coments(Base):
    __tablename__ = "Coments"

    id :Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id :Mapped[int] = mapped_column(Integer, ForeignKey("Users.id"), nullable=False)
    title :Mapped[str] = mapped_column(String, nullable=False)
    post_id :Mapped[int] = mapped_column(Integer, ForeignKey("Posts.id"), nullable=False)
    create_at:Mapped[datetime]= mapped_column(DateTime, default=datetime.utcnow)


# class UserModel(Base):
#     __tablename__ = 'user'
#
#     id:Mapped[int]= mapped_column(primary_key=True)
#     name:Mapped[str]
#     age:Mapped[int]
#
#
# @app.post("/setup_database")
# async def setup_database():
#     async  with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)
#














