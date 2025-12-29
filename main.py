from fastapi import FastAPI
import uvicorn

from sqlalchemy import Column, Integer, String, ForeignKey

# from sqlalchemy.orm import DeclarativeBase
from models import Users, Posts, Coments



app = FastAPI()

# users = [
#     {
#         "id":1,
#         "name":"John",
#         "age":25,
#         "email":"nove@mail.com"
#     },
#     {
#         "id":2,
#         "name":"Aksel",
#         "age":20,
#         "email":"nove5@mail.com"
#     },
#     {
#         "id":3,
#         "name":"Ted",
#         "age":30,
#         "email":"nove8@mail.com"
#     },
# ]
#
#
# posts = [
#     {
#         "id":1,
#         'title':'Новость',
#         'user_id':10,
#         "time":"02.12.2025",
#
#
#     },
#     {
#         "id": 2,
#         'title': 'Слух',
#         'user_id': 11,
#         "time": "03.12.2025",
#     },
#     {
#         "id": 3,
#         'title': 'История',
#         'user_id': 12,
#         "time": "01.12.2025",
#     },
# ]
#
# coments = [
#     {
#         "id":20,
#         "name":"BOO",
#         "title":"Классно",
#         "post_id":33,
#     },
#     {
#         "id":21,
#         "name":"Harold",
#         "title":"Немыслимо",
#         "post_id":34,
#     },
#     {
#         "id":22,
#         "name":"Peters",
#         "title":"Прекрасно",
#         "post_id":35,
#     },
# ]
#



@app.get("/users")
def read_users():
    return {"users":Users}

@app.get("/posts")
def read_posts():
    return {"posts":Posts}

@app.get("/comments")
def read_comments():
    return {"comments":Coments}


#
# class Users (Base):
#     __tablename__ = "Users"
#
#     id = Column(Integer, primary_key=True)
#     name = Column(String, nullable=False)
#     age = Column(Integer, nullable=False)
#
#
#
# class Posts(Base):
#     __tablename__ = "Servises"
#
#
#     id = Column(Integer, primary_key=True)
#     title = Column(String, nullable=False)
#     user_id = Column(Integer, ForeignKey("workers.id"), nullable=False)
#     time = Column(Integer, nullable=False)
#
#
# class Coments(Base):
#     __tablename__ = "Coments"
#
#     id = Column(Integer, primary_key=True)
#     name = Column(String, nullable=False)
#     title = Column(String, nullable=False)
#     post_id = Column(Integer, ForeignKey("Posts.id"), nullable=False)







#
if __name__ == "__main__":
    uvicorn.run(app, host='0.0.0.0', port=8000)