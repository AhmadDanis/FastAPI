from sqlalchemy import create_engine,Column, Integer,String
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from fastapi import FastAPI,Depends, HTTPException

database_url = "sqlite:///.test.db"

engine = create_engine(
    database_url,
    connect_args={"check_same_thread":False}
)

sessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Todo(Base):
    __tablename__="todos"
    id= Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(String)


#creating table
Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/todos")
def create_todo(title:str, db:Session= Depends(get_db)):
    todo = Todo(title= title, completed="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        "message":"Todo created",
        "data": todo
    }

@app.get("/todos")
def get_todos(db:Session = Depends(get_db)):
    todos = db.query(Todo).all()
    return{
        "Total": len(todos),
        "data": todos
    }

@app.get("/todos/{todo_id}")
def get_todo(todo_id=int, db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(
            status_code =404,
            detail="todo not found in database"
        )
    return{"message":"todo is retrieved", "data":todo}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, title: str,  db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
            raise HTTPException(
                status_code =404,
                detail="todo not found in database"
            )
    
    todo.title = title
    db.commit()
    db.refresh(todo)
    return{
        "message":"todo is updated successfully",
        "data":todo
    }

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
                raise HTTPException(
                    status_code =404,
                    detail="todo not found in database"
                )

    db.delete(todo)
    db.commit()
    return{"message": "Todo is deleted successfully!"}
    
    




