from sqlalchemy.orm import Session
from database import SessionLocal, create_tables, Category, Question, Answer, Test, TestQuestion
import json

def init_database():
    """Инициализация базы данных начальными данными"""
    create_tables()
    db = SessionLocal()
    
    try:
        # Проверяем, есть ли уже категории
        if db.query(Category).count() > 0:
            print("База данных уже инициализирована")
            return
        
        # Создаем категории
        categories = [
            Category(name="Ботаника", description="Строение и жизнедеятельность растений", icon="🌱"),
            Category(name="Зоология", description="Систематика и строение животных", icon="🦎"),
            Category(name="Генетика", description="Законы наследственности и эволюция", icon="🧬"),
            Category(name="Анатомия человека", description="Строение и функции организма человека", icon="🧍"),
            Category(name="Экология", description="Взаимоотношения организмов и среды", icon="🌍"),
            Category(name="Общая биология", description="Клеточная биология и цитология", icon="🔬")
        ]
        
        for category in categories:
            db.add(category)
        db.commit()
        
        # Добавляем примеры вопросов для каждой категории
        questions_data = [
            # Ботаника
            {
                "category": "Ботаника",
                "questions": [
                    {
                        "text": "Какой процесс происходит в хлоропластах растительных клеток?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Фотосинтез происходит в хлоропластах, где хлорофилл улавливает световую энергию.",
                        "answers": [
                            {"text": "Фотосинтез", "is_correct": True},
                            {"text": "Дыхание", "is_correct": False},
                            {"text": "Деление", "is_correct": False},
                            {"text": "Транспирация", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какая ткань отвечает за транспорт веществ в растении?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Проводящая ткань (ксилема и флоэма) отвечает за транспорт воды и органических веществ.",
                        "answers": [
                            {"text": "Покровная", "is_correct": False},
                            {"text": "Проводящая", "is_correct": True},
                            {"text": "Основная", "is_correct": False},
                            {"text": "Механическая", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какой газ поглощается растениями в процессе фотосинтеза?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Углекислый газ (CO2) поглощается растениями для фотосинтеза.",
                        "answers": [
                            {"text": "Кислород", "is_correct": False},
                            {"text": "Азот", "is_correct": False},
                            {"text": "Углекислый газ", "is_correct": True},
                            {"text": "Водород", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какая часть растения отвечает за фотосинтез?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Листья - основной орган фотосинтеза у растений.",
                        "answers": [
                            {"text": "Корень", "is_correct": False},
                            {"text": "Стебель", "is_correct": False},
                            {"text": "Листья", "is_correct": True},
                            {"text": "Цветок", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Что образуется в результате фотосинтеза?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "В результате фотосинтеза образуются глюкоза (органические вещества) и кислород.",
                        "answers": [
                            {"text": "Белки", "is_correct": False},
                            {"text": "Жиры", "is_correct": False},
                            {"text": "Углеводы и кислород", "is_correct": True},
                            {"text": "Вода", "is_correct": False}
                        ]
                    }
                ]
            },
            # Зоология
            {
                "category": "Зоология",
                "questions": [
                    {
                        "text": "Какой тип симметрии характерен для большинства многоклеточных животных?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Билатеральная симметрия характерна для большинства многоклеточных животных.",
                        "answers": [
                            {"text": "Радиальная", "is_correct": False},
                            {"text": "Билатеральная", "is_correct": True},
                            {"text": "Отсутствует", "is_correct": False},
                            {"text": "Сферическая", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какой класс позвоночных имеет холоднокровное дыхание?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Рептилии и амфибии являются холоднокровными животными.",
                        "answers": [
                            {"text": "Млекопитающие", "is_correct": False},
                            {"text": "Птицы", "is_correct": False},
                            {"text": "Рептилии", "is_correct": True},
                            {"text": "Нет правильного ответа", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какая система характерна для насекомых?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Насекомые имеют открытую кровеносную систему.",
                        "answers": [
                            {"text": "Закрытая кровеносная", "is_correct": False},
                            {"text": "Открытая кровеносная", "is_correct": True},
                            {"text": "Отсутствует", "is_correct": False},
                            {"text": "Смешанная", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Сколько камер сердца у рыб?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "У рыб двухкамерное сердце (предсердие и желудочек).",
                        "answers": [
                            {"text": "Одна", "is_correct": False},
                            {"text": "Две", "is_correct": True},
                            {"text": "Три", "is_correct": False},
                            {"text": "Четыре", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какой тип питания у хищников?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Хищники питаются другими животными - это животный тип питания.",
                        "answers": [
                            {"text": "Растительноядный", "is_correct": False},
                            {"text": "Животный", "is_correct": True},
                            {"text": "Смешанный", "is_correct": False},
                            {"text": "Паразитический", "is_correct": False}
                        ]
                    }
                ]
            },
            # Генетика
            {
                "category": "Генетика",
                "questions": [
                    {
                        "text": "Сколько хромосом в соматических клетках человека?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "В соматических клетках человека 46 хромосом (23 пары).",
                        "answers": [
                            {"text": "23", "is_correct": False},
                            {"text": "46", "is_correct": True},
                            {"text": "48", "is_correct": False},
                            {"text": "92", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какой генотип у гетерозиготного организма?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Гетерозиготный организм имеет разные аллели одного гена (Aa).",
                        "answers": [
                            {"text": "AA", "is_correct": False},
                            {"text": "Aa", "is_correct": True},
                            {"text": "aa", "is_correct": False},
                            {"text": "AAA", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какое скрещивание изучает наследование одного признака?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Моногибридное скрещивание изучает наследование одного признака.",
                        "answers": [
                            {"text": "Моногибридное", "is_correct": True},
                            {"text": "Дигибридное", "is_correct": False},
                            {"text": "Полигибридное", "is_correct": False},
                            {"text": "Анализирующее", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Кто является основоположником генетики?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Грегор Мендель - основоположник генетики.",
                        "answers": [
                            {"text": "Дарвин", "is_correct": False},
                            {"text": "Мендель", "is_correct": True},
                            {"text": "Ламарк", "is_correct": False},
                            {"text": "Линней", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Что такое фенотип?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Фенотип - это совокупность всех признаков организма.",
                        "answers": [
                            {"text": "Совокупность генов", "is_correct": False},
                            {"text": "Совокупность признаков", "is_correct": True},
                            {"text": "Тип наследования", "is_correct": False},
                            {"text": "Мутация", "is_correct": False}
                        ]
                    }
                ]
            },
            # Анатомия человека
            {
                "category": "Анатомия человека",
                "questions": [
                    {
                        "text": "Какой орган является центральным органом кровеносной системы?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Сердце является центральным органом кровеносной системы, перекачивающим кровь.",
                        "answers": [
                            {"text": "Легкие", "is_correct": False},
                            {"text": "Сердце", "is_correct": True},
                            {"text": "Печень", "is_correct": False},
                            {"text": "Почки", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какая кровь течет по артериям?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "По артериям течет артериальная (кислородная) кровь, кроме легочной артерии.",
                        "answers": [
                            {"text": "Венозная", "is_correct": False},
                            {"text": "Артериальная", "is_correct": True},
                            {"text": "Смешанная", "is_correct": False},
                            {"text": "Лимфа", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Где происходит газообмен в легких?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Газообмен происходит в альвеолах легких.",
                        "answers": [
                            {"text": "Бронхах", "is_correct": False},
                            {"text": "Трахее", "is_correct": False},
                            {"text": "Альвеолах", "is_correct": True},
                            {"text": "Диафрагме", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какой орган вырабатывает инсулин?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Инсулин вырабатывается в поджелудочной железе.",
                        "answers": [
                            {"text": "Печень", "is_correct": False},
                            {"text": "Поджелудочная железа", "is_correct": True},
                            {"text": "Почки", "is_correct": False},
                            {"text": "Щитовидная железа", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Сколько пар черепно-мозговых нервов у человека?",
                        "difficulty": "hard",
                        "question_type": "single_choice",
                        "explanation": "У человека 12 пар черепно-мозговых нервов.",
                        "answers": [
                            {"text": "10", "is_correct": False},
                            {"text": "12", "is_correct": True},
                            {"text": "14", "is_correct": False},
                            {"text": "16", "is_correct": False}
                        ]
                    }
                ]
            },
            # Экология
            {
                "category": "Экология",
                "questions": [
                    {
                        "text": "Как называется совокупность всех экосистем планеты?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Биосфера - это совокупность всех экосистем планеты.",
                        "answers": [
                            {"text": "Биогеоценоз", "is_correct": False},
                            {"text": "Биосфера", "is_correct": True},
                            {"text": "Популяция", "is_correct": False},
                            {"text": "Сообщество", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какие организмы производят первичную биомассу?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Продуценты (растения) производят первичную биомассу в процессе фотосинтеза.",
                        "answers": [
                            {"text": "Продуценты", "is_correct": True},
                            {"text": "Консументы", "is_correct": False},
                            {"text": "Редуценты", "is_correct": False},
                            {"text": "Детритофаги", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Что изучает экология?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Экология изучает взаимоотношения организмов между собой и с окружающей средой.",
                        "answers": [
                            {"text": "Строение организмов", "is_correct": False},
                            {"text": "Взаимоотношения организмов", "is_correct": True},
                            {"text": "Эволюцию", "is_correct": False},
                            {"text": "Генетику", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какой фактор является абиотическим?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Температура - абиотический фактор (неживой природы).",
                        "answers": [
                            {"text": "Хищники", "is_correct": False},
                            {"text": "Температура", "is_correct": True},
                            {"text": "Конкуренция", "is_correct": False},
                            {"text": "Симбиоз", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Что такое сукцессия?",
                        "difficulty": "hard",
                        "question_type": "single_choice",
                        "explanation": "Сукцессия - последовательная смена экосистем во времени.",
                        "answers": [
                            {"text": "Взаимодействие видов", "is_correct": False},
                            {"text": "Смена экосистем", "is_correct": True},
                            {"text": "Миграция животных", "is_correct": False},
                            {"text": "Размножение", "is_correct": False}
                        ]
                    }
                ]
            },
            # Общая биология
            {
                "category": "Общая биология",
                "questions": [
                    {
                        "text": "Какие органоиды являются 'энергетическими станциями' клетки?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "Митохондрии производят АТФ и являются энергетическими станциями клетки.",
                        "answers": [
                            {"text": "Рибосомы", "is_correct": False},
                            {"text": "Митохондрии", "is_correct": True},
                            {"text": "Лизосомы", "is_correct": False},
                            {"text": "ЭПС", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какой процесс происходит в рибосомах?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "В рибосомах происходит синтез белка (трансляция).",
                        "answers": [
                            {"text": "Дыхание", "is_correct": False},
                            {"text": "Синтез белка", "is_correct": True},
                            {"text": "Фотосинтез", "is_correct": False},
                            {"text": "Деление", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Что такое мейоз?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Мейоз - это деление клетки, в результате которого образуются гаметы.",
                        "answers": [
                            {"text": "Прямое деление", "is_correct": False},
                            {"text": "Деление с образованием гамет", "is_correct": True},
                            {"text": "Бесполое размножение", "is_correct": False},
                            {"text": "Регенерация", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какие молекулы являются носителями генетической информации?",
                        "difficulty": "easy",
                        "question_type": "single_choice",
                        "explanation": "ДНК является носителем генетической информации в клетке.",
                        "answers": [
                            {"text": "Белки", "is_correct": False},
                            {"text": "ДНК", "is_correct": True},
                            {"text": "АТФ", "is_correct": False},
                            {"text": "Жиры", "is_correct": False}
                        ]
                    },
                    {
                        "text": "Какая фаза митоза предшествует анафазе?",
                        "difficulty": "medium",
                        "question_type": "single_choice",
                        "explanation": "Метафаза предшествует анафазе в митозе.",
                        "answers": [
                            {"text": "Профаза", "is_correct": False},
                            {"text": "Метафаза", "is_correct": True},
                            {"text": "Телофаза", "is_correct": False},
                            {"text": "Интерфаза", "is_correct": False}
                        ]
                    }
                ]
            }
        ]
        
        # Добавляем вопросы
        for category_data in questions_data:
            category = db.query(Category).filter(Category.name == category_data["category"]).first()
            
            for q_data in category_data["questions"]:
                question = Question(
                    text=q_data["text"],
                    category_id=category.id,
                    difficulty=q_data["difficulty"],
                    question_type=q_data["question_type"],
                    explanation=q_data["explanation"]
                )
                db.add(question)
                db.flush()  # Получаем ID вопроса
                
                for answer_data in q_data["answers"]:
                    answer = Answer(
                        question_id=question.id,
                        text=answer_data["text"],
                        is_correct=answer_data["is_correct"]
                    )
                    db.add(answer)
        
        db.commit()
        
        # Создаем тесты
        tests = [
            Test(title="Быстрая проверка - Ботаника", description="5 вопросов по ботанике", 
                 category_id=1, time_limit=10, question_count=5),
            Test(title="Быстрая проверка - Зоология", description="5 вопросов по зоологии", 
                 category_id=2, time_limit=10, question_count=5),
            Test(title="Полный тест ЕГЭ", description="Полный экзамен в формате ЕГЭ", 
                 category_id=None, time_limit=210, question_count=150)
        ]
        
        for test in tests:
            db.add(test)
        
        db.commit()
        print("База данных успешно инициализирована")
        
    except Exception as e:
        print(f"Ошибка при инициализации базы данных: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_database()
