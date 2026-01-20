from fastapi import FastAPI, Request, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
import uvicorn
from database import get_db, create_tables
from init_data import init_database

app = FastAPI(title="ЕГЭ по биологии", description="Сайт для подготовки к ЕГЭ по биологии")

# Подключение статических файлов и шаблонов
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Инициализация базы данных при запуске
@app.on_event("startup")
async def startup_event():
    create_tables()
    init_database()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request, db: Session = Depends(get_db)):
    from database import Category
    
    categories = db.query(Category).all()
    return templates.TemplateResponse("index.html", {"request": request, "categories": categories})

@app.get("/test", response_class=HTMLResponse)
async def test_page(request: Request, db: Session = Depends(get_db)):
    from database import Category, Test
    
    categories = db.query(Category).all()
    tests = db.query(Test).all()
    return templates.TemplateResponse("test.html", {"request": request, "categories": categories, "tests": tests})

@app.get("/theory", response_class=HTMLResponse)
async def theory_page(request: Request, db: Session = Depends(get_db)):
    from database import Category
    
    categories = db.query(Category).all()
    return templates.TemplateResponse("theory.html", {"request": request, "categories": categories})

@app.get("/progress", response_class=HTMLResponse)
async def progress_page(request: Request):
    return templates.TemplateResponse("progress.html", {"request": request})

@app.get("/api/categories")
async def get_categories(db: Session = Depends(get_db)):
    from database import Category
    
    categories = db.query(Category).all()
    return [{"id": cat.id, "name": cat.name, "description": cat.description, "icon": cat.icon} for cat in categories]

@app.get("/api/categories/{category_id}/questions")
async def get_questions_by_category(category_id: int, db: Session = Depends(get_db)):
    from database import Question, Answer
    
    questions = db.query(Question).filter(Question.category_id == category_id).all()
    
    result = []
    for question in questions:
        answers = db.query(Answer).filter(Answer.question_id == question.id).all()
        result.append({
            "id": question.id,
            "text": question.text,
            "difficulty": question.difficulty,
            "question_type": question.question_type,
            "explanation": question.explanation,
            "answers": [{"id": ans.id, "text": ans.text} for ans in answers]
        })
    
    return result

@app.get("/api/tests")
async def get_tests(db: Session = Depends(get_db)):
    from database import Test, Category
    
    tests = db.query(Test).filter(Test.is_active == True).all()
    
    result = []
    for test in tests:
        category = db.query(Category).filter(Category.id == test.category_id).first() if test.category_id else None
        result.append({
            "id": test.id,
            "title": test.title,
            "description": test.description,
            "category": category.name if category else "Все категории",
            "time_limit": test.time_limit,
            "question_count": test.question_count
        })
    
    return result

@app.get("/api/questions")
async def get_all_questions(db: Session = Depends(get_db)):
    from database import Question, Answer, Category
    
    questions = db.query(Question).all()
    
    result = []
    for question in questions:
        answers = db.query(Answer).filter(Answer.question_id == question.id).all()
        result.append({
            "id": question.id,
            "text": question.text,
            "difficulty": question.difficulty,
            "question_type": question.question_type,
            "explanation": question.explanation,
            "answers": [{"id": ans.id, "text": ans.text, "is_correct": ans.is_correct} for ans in answers]
        })
    
    return result

@app.get("/api/check-answer/{answer_id}")
async def check_answer(answer_id: int, db: Session = Depends(get_db)):
    from database import Answer
    
    answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if not answer:
        raise HTTPException(status_code=404, detail="Ответ не найден")
    
    return {"correct": answer.is_correct, "explanation": answer.question.explanation if answer.question else ""}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
