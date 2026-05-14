from fastapi import Depends, FastAPI, HTTPException, status
from sqlmodel import Session, select

from database import get_db
from models import Idea
from schemas import CreateIdeaResponse, UpdateIdeaRequest


app = FastAPI()

# db: list[Idea] = []


# /ideas


@app.get("/ideas")
async def get_ideas(db: Session = Depends(get_db)) -> list[Idea]:
    return db.exec(select(Idea)).all()


@app.post("/ideas", status_code=status.HTTP_201_CREATED)
async def create_idea(title: str, content: str, db: Session = Depends(get_db)) -> CreateIdeaResponse:
    idea = Idea(title=title, content=content)
    # db.append(idea)
    db.add(idea)
    db.commit()
    return CreateIdeaResponse(id=idea.id)


@app.patch("/ideas/{idea_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_idea(idea_id: int, update_request: UpdateIdeaRequest, db: Session = Depends(get_db)) -> None:
    idea: Idea | None = db.get(Idea, idea_id)

    if idea is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Idea with ID: {idea_id} not found!")

    if update_request.title is not None:
        idea.title = update_request.title

    if update_request.content is not None:
        idea.content = update_request.content

    db.commit()    


@app.delete("/ideas/{idea_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_idea(idea_id: int, db: Session = Depends(get_db)) -> None:
    idea: Idea | None = db.get(Idea, idea_id)

    if idea is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Idea with ID: {idea_id} not found!")

    db.delete(idea)
    db.commit()
