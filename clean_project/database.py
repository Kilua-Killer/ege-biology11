from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Связи
    test_results = relationship("TestResult", back_populates="user")
    user_progress = relationship("UserProgress", back_populates="user")

class Category(Base):
    __tablename__ = "categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(Text)
    icon = Column(String)  # эмодзи для категории
    
    # Связи
    questions = relationship("Question", back_populates="category")

class Question(Base):
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text)
    category_id = Column(Integer, ForeignKey("categories.id"))
    difficulty = Column(String)  # easy, medium, hard
    question_type = Column(String)  # single_choice, multiple_choice, text
    explanation = Column(Text)  # объяснение ответа
    
    # Связи
    category = relationship("Category", back_populates="questions")
    answers = relationship("Answer", back_populates="question")
    test_questions = relationship("TestQuestion", back_populates="question")

class Answer(Base):
    __tablename__ = "answers"
    
    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey("questions.id"))
    text = Column(Text)
    is_correct = Column(Boolean, default=False)
    
    # Связи
    question = relationship("Question", back_populates="answers")

class Test(Base):
    __tablename__ = "tests"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(Text)
    category_id = Column(Integer, ForeignKey("categories.id"))
    time_limit = Column(Integer)  # в минутах
    question_count = Column(Integer)
    is_active = Column(Boolean, default=True)
    
    # Связи
    category = relationship("Category")
    test_questions = relationship("TestQuestion", back_populates="test")
    test_results = relationship("TestResult", back_populates="test")

class TestQuestion(Base):
    __tablename__ = "test_questions"
    
    id = Column(Integer, primary_key=True, index=True)
    test_id = Column(Integer, ForeignKey("tests.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    order = Column(Integer)
    
    # Связи
    test = relationship("Test", back_populates="test_questions")
    question = relationship("Question", back_populates="test_questions")

class TestResult(Base):
    __tablename__ = "test_results"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    test_id = Column(Integer, ForeignKey("tests.id"))
    score = Column(Float)
    max_score = Column(Float)
    correct_answers = Column(Integer)
    total_questions = Column(Integer)
    time_spent = Column(Integer)  # в секундах
    completed_at = Column(DateTime, default=datetime.utcnow)
    
    # Связи
    user = relationship("User", back_populates="test_results")
    test = relationship("Test", back_populates="test_results")
    user_answers = relationship("UserAnswer", back_populates="test_result")

class UserAnswer(Base):
    __tablename__ = "user_answers"
    
    id = Column(Integer, primary_key=True, index=True)
    test_result_id = Column(Integer, ForeignKey("test_results.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    answer_ids = Column(Text)  # JSON с ID выбранных ответов
    is_correct = Column(Boolean)
    
    # Связи
    test_result = relationship("TestResult", back_populates="user_answers")
    question = relationship("Question")

class UserProgress(Base):
    __tablename__ = "user_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer, ForeignKey("categories.id"))
    questions_answered = Column(Integer, default=0)
    correct_answers = Column(Integer, default=0)
    last_updated = Column(DateTime, default=datetime.utcnow)
    
    # Связи
    user = relationship("User", back_populates="user_progress")
    category = relationship("Category")

# Создание базы данных
DATABASE_URL = "sqlite:///./ege_biology.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_tables():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
