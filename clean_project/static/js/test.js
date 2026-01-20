// Интерактивная система тестирования ЕГЭ по биологии

class TestSystem {
    constructor() {
        this.currentQuestion = 0;
        this.questions = [];
        this.userAnswers = [];
        this.score = 0;
        this.timeLeft = 0;
        this.timer = null;
        this.testMode = 'learning'; // learning, exam, quick
    }

    // Загрузка вопросов из API
    async loadQuestions(categoryId = null) {
        try {
            const url = categoryId ? 
                `/api/categories/${categoryId}/questions` : 
                '/api/questions';
            const response = await fetch(url);
            this.questions = await response.json();
            return this.questions;
        } catch (error) {
            console.error('Ошибка загрузки вопросов:', error);
            return [];
        }
    }

    // Начало теста
    startTest(mode = 'learning', categoryId = null, questionCount = 10) {
        this.testMode = mode;
        this.currentQuestion = 0;
        this.userAnswers = [];
        this.score = 0;
        
        // Установка времени в зависимости от режима
        if (mode === 'exam') {
            this.timeLeft = 210 * 60; // 3.5 часа в секундах
        } else if (mode === 'quick') {
            this.timeLeft = 5 * 60; // 5 минут
        } else {
            this.timeLeft = 0; // без ограничения
        }

        this.loadQuestions(categoryId).then(questions => {
            if (questions.length === 0) {
                alert('Вопросы не найдены');
                return;
            }
            
            // Ограничиваем количество вопросов
            if (questionCount < questions.length) {
                this.questions = this.shuffleArray(questions).slice(0, questionCount);
            } else {
                this.questions = questions;
            }
            
            this.showQuestion();
            this.startTimer();
        });
    }

    // Показ текущего вопроса
    showQuestion() {
        if (this.currentQuestion >= this.questions.length) {
            this.showResults();
            return;
        }

        const question = this.questions[this.currentQuestion];
        const questionHtml = `
            <div class="bg-white p-6 rounded-lg shadow-md">
                <div class="flex justify-between items-center mb-4">
                    <h3 class="text-xl font-semibold">Вопрос ${this.currentQuestion + 1} из ${this.questions.length}</h3>
                    <div class="text-sm text-gray-600">
                        Сложность: ${this.getDifficultyText(question.difficulty)}
                    </div>
                </div>
                
                <div class="mb-6">
                    <p class="text-lg mb-4">${question.text}</p>
                </div>
                
                <div class="space-y-3">
                    ${question.answers.map((answer, index) => `
                        <label class="flex items-center p-3 border rounded-lg cursor-pointer hover:bg-gray-50 transition-colors">
                            <input type="radio" name="answer" value="${answer.id}" class="mr-3">
                            <span>${answer.text}</span>
                        </label>
                    `).join('')}
                </div>
                
                <div class="flex justify-between mt-6">
                    <button onclick="testSystem.previousQuestion()" 
                            class="px-4 py-2 bg-gray-300 text-gray-700 rounded hover:bg-gray-400 ${this.currentQuestion === 0 ? 'invisible' : ''}">
                        ← Назад
                    </button>
                    
                    <button onclick="testSystem.nextQuestion()" 
                            class="px-6 py-2 bg-blue-600 text-white rounded hover:bg-blue-700">
                        ${this.currentQuestion === this.questions.length - 1 ? 'Завершить' : 'Далее →'}
                    </button>
                </div>
            </div>
        `;

        document.getElementById('test-container').innerHTML = questionHtml;
    }

    // Следующий вопрос
    nextQuestion() {
        const selectedAnswer = document.querySelector('input[name="answer"]:checked');
        
        if (!selectedAnswer && this.testMode !== 'learning') {
            alert('Пожалуйста, выберите ответ');
            return;
        }

        // Сохраняем ответ
        this.userAnswers[this.currentQuestion] = selectedAnswer ? selectedAnswer.value : null;
        
        // Проверяем ответ в режиме обучения
        if (this.testMode === 'learning' && selectedAnswer) {
            this.checkAnswer(selectedAnswer.value);
        }

        this.currentQuestion++;
        this.showQuestion();
    }

    // Предыдущий вопрос
    previousQuestion() {
        if (this.currentQuestion > 0) {
            this.currentQuestion--;
            this.showQuestion();
            
            // Восстанавливаем предыдущий ответ
            const previousAnswer = this.userAnswers[this.currentQuestion];
            if (previousAnswer) {
                const radio = document.querySelector(`input[value="${previousAnswer}"]`);
                if (radio) radio.checked = true;
            }
        }
    }

    // Проверка ответа
    async checkAnswer(answerId) {
        try {
            const response = await fetch(`/api/check-answer/${answerId}`);
            const result = await response.json();
            
            if (result.correct) {
                this.score++;
                this.showNotification('Правильно!', 'success');
            } else {
                this.showNotification('Неправильно. Попробуйте еще раз', 'error');
            }
        } catch (error) {
            console.error('Ошибка проверки ответа:', error);
        }
    }

    // Показ результатов
    showResults() {
        clearInterval(this.timer);
        
        const correctAnswers = this.calculateScore();
        const percentage = Math.round((correctAnswers / this.questions.length) * 100);
        
        const resultsHtml = `
            <div class="bg-white p-8 rounded-lg shadow-md text-center">
                <h2 class="text-3xl font-bold mb-6">Тест завершен!</h2>
                
                <div class="grid md:grid-cols-3 gap-6 mb-8">
                    <div class="bg-blue-50 p-4 rounded-lg">
                        <div class="text-2xl font-bold text-blue-600">${correctAnswers}</div>
                        <div class="text-gray-600">Правильных ответов</div>
                    </div>
                    
                    <div class="bg-green-50 p-4 rounded-lg">
                        <div class="text-2xl font-bold text-green-600">${percentage}%</div>
                        <div class="text-gray-600">Процент выполнения</div>
                    </div>
                    
                    <div class="bg-purple-50 p-4 rounded-lg">
                        <div class="text-2xl font-bold text-purple-600">${this.formatTime(this.timeLeft)}</div>
                        <div class="text-gray-600">Время осталось</div>
                    </div>
                </div>
                
                <div class="mb-6">
                    <h3 class="text-xl font-semibold mb-4">Рекомендации:</h3>
                    <p class="text-gray-700">
                        ${percentage >= 80 ? 'Отличный результат! Вы готовы к ЕГЭ!' :
                          percentage >= 60 ? 'Хороший результат! Продолжайте заниматься.' :
                          'Нужно больше подготовиться. Рекомендуем повторить теорию.'}
                    </p>
                </div>
                
                <div class="flex justify-center space-x-4">
                    <button onclick="testSystem.startTest('${this.testMode}')" 
                            class="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
                        Пройти еще раз
                    </button>
                    <button onclick="location.href='/'" 
                            class="px-6 py-3 bg-gray-300 text-gray-700 rounded-lg hover:bg-gray-400">
                        На главную
                    </button>
                </div>
            </div>
        `;
        
        document.getElementById('test-container').innerHTML = resultsHtml;
    }

    // Таймер
    startTimer() {
        if (this.timeLeft <= 0) return;
        
        this.timer = setInterval(() => {
            this.timeLeft--;
            this.updateTimerDisplay();
            
            if (this.timeLeft <= 0) {
                this.showResults();
            }
        }, 1000);
    }

    updateTimerDisplay() {
        const timerElement = document.getElementById('timer');
        if (timerElement) {
            timerElement.textContent = this.formatTime(this.timeLeft);
            
            if (this.timeLeft < 60) {
                timerElement.className = 'text-red-600 font-bold';
            }
        }
    }

    formatTime(seconds) {
        const hours = Math.floor(seconds / 3600);
        const minutes = Math.floor((seconds % 3600) / 60);
        const secs = seconds % 60;
        
        return `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }

    // Вспомогательные функции
    shuffleArray(array) {
        const newArray = [...array];
        for (let i = newArray.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [newArray[i], newArray[j]] = [newArray[j], newArray[i]];
        }
        return newArray;
    }

    getDifficultyText(difficulty) {
        const texts = {
            'easy': 'Легкий',
            'medium': 'Средний',
            'hard': 'Сложный'
        };
        return texts[difficulty] || 'Неизвестно';
    }

    calculateScore() {
        let correct = 0;
        for (let i = 0; i < this.questions.length; i++) {
            const userAnswer = this.userAnswers[i];
            const correctAnswer = this.questions[i].answers.find(a => a.is_correct);
            if (userAnswer === correctAnswer.id.toString()) {
                correct++;
            }
        }
        return correct;
    }

    showNotification(message, type) {
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.textContent = message;
        notification.style.position = 'fixed';
        notification.style.top = '20px';
        notification.style.right = '20px';
        notification.style.zIndex = '1000';
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.remove();
        }, 3000);
    }
}

// Глобальный экземпляр системы тестирования
const testSystem = new TestSystem();

// Функции для вызова из HTML
function startTestCategory(categoryId) {
    testSystem.startTest('learning', categoryId, 5);
}

function startFullTest() {
    testSystem.startTest('exam', null, 150);
}

function startQuickTest() {
    testSystem.startTest('quick', null, 10);
}
