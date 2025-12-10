from flask import Flask, render_template, request, session, jsonify
import random
import json
import os

app = Flask(__name__)
app.secret_key = 'cognitive-shield-games-2024'

# Главная страница
@app.route('/')
def index():
    return render_template('index.html')

# Страница со всеми играми
@app.route('/games')
def games():
    return render_template('games.html')

# Страница "О проекте"
@app.route('/about')
def about():
    return render_template('about.html')

# Образовательная страница
@app.route('/manipulations')
def manipulations():
    return render_template('manipulations.html')

# Страницы отдельных игр
@app.route('/game1')
def game1():
    return render_template('game1.html')

@app.route('/game2')
def game2():
    return render_template('game2.html')

@app.route('/game3')
def game3():
    return render_template('game3.html')

# API для игры 1
@app.route('/api/game1/questions')
def get_game1_questions():
    questions = [
        {
            'text': 'Определите прием манипуляции:',
            'content': 'ШОК! Врачи скрывают это простое средство от всех болезней!',
            'options': ['Эмоциональные триггеры', 'Создание образа врага', 'Повторение лозунгов'],
            'correct': 0
        },
        {
            'text': 'Определите прием манипуляции:',
            'content': 'Все либералы хотят разрушить нашу страну!',
            'options': ['Эмоциональные триггеры', 'Создание образа врага', 'Повторение лозунгов'],
            'correct': 1
        },
        {
            'text': 'Определите прием манипуляции:',
            'content': 'Это доказанный факт! Все ученые согласны!',
            'options': ['Эмоциональные триггеры', 'Создание образа врага', 'Повторение лозунгов'],
            'correct': 2
        },
        {
            'text': 'Определите прием манипуляции:',
            'content': 'СРОЧНО! Только сегодня скидка 90%! Успей купить!',
            'options': ['Эмоциональные триггеры', 'Создание образа врага', 'Повторение лозунгов'],
            'correct': 0
        },
        {
            'text': 'Определите прием манипуляции:',
            'content': 'Настоящие патриоты поддерживают только нашу партию!',
            'options': ['Эмоциональные триггеры', 'Создание образа врага', 'Повторение лозунгов'],
            'correct': 1
        }
    ]
    return jsonify(questions)

# API для игры 2
@app.route('/api/game2/content')
def get_game2_content():
    content = [
        {'text': 'СРОЧНО! Банки закрываются! Забирайте свои деньги!', 'is_manipulation': True},
        {'text': 'Сегодня солнечная погода, температура +20 градусов.', 'is_manipulation': False},
        {'text': 'Все знают, что этот продукт самый лучший!', 'is_manipulation': True},
        {'text': 'Рецепт приготовления яблочного пирога.', 'is_manipulation': False},
        {'text': 'ОНИ скрывают правду о лекарстве!', 'is_manipulation': True},
        {'text': 'Расписание автобусов на завтра.', 'is_manipulation': False}
    ]
    random.shuffle(content)
    return jsonify(content)

@app.route('/api/game2/check', methods=['POST'])
def check_game2_answer():
    data = request.json
    text = data.get('text', '')
    user_answer = data.get('is_manipulation', False)
    
    manipulation_keywords = ['СРОЧНО', 'ШОК', 'ОНИ', 'Все знают', 'Только сегодня', 'Секретный']
    is_actually_manipulation = any(keyword in text.upper() for keyword in manipulation_keywords)
    
    is_correct = (user_answer == is_actually_manipulation)
    
    return jsonify({
        'correct': is_correct,
        'actual_manipulation': is_actually_manipulation,
        'explanation': get_manipulation_explanation(text)
    })

def get_manipulation_explanation(text):
    explanations = {
        'СРОЧНО': 'Создает искусственное ощущение срочности',
        'ШОК': 'Использует сильные эмоции для привлечения внимания',
        'ОНИ': 'Создает образ врага или "других"',
        'Все знают': 'Апеллирует к мнимому consensus',
        'Только сегодня': 'Искусственное ограничение времени',
        'Секретный': 'Создает иллюзию эксклюзивности'
    }
    
    for keyword, explanation in explanations.items():
        if keyword in text.upper():
            return explanation
    
    return 'Это нейтральное сообщение без манипулятивных приемов'

# API для игры 3
@app.route('/api/game3/scenarios')
def get_game3_scenarios():
    scenarios = [
        {
            'id': 1,
            'situation': 'Коллега говорит: "Если ты настоящий командный игрок, то останешься после работы помочь с проектом. Все остальные уже согласились."',
            'manipulation_type': 'Давление через чувство долга и социальное доказательство',
            'options': [
                {
                    'text': '"Конечно, я командный игрок! Остаюсь!"',
                    'correct': False,
                    'explanation': 'Вы поддались манипуляции и пошли на поводу'
                },
                {
                    'text': '"Извини, у меня сегодня планы. Могу помочь завтра с утра."',
                    'correct': True,
                    'explanation': 'Вы вежливо отстояли свои границы, предложив альтернативу'
                },
                {
                    'text': '"А кто именно из коллег остался? Мне нужно уточнить у них."',
                    'correct': True,
                    'explanation': 'Вы проверили факт "все остальные согласились" - классическое социальное доказательство'
                },
                {
                    'text': '"Давай обсудим распределение задач, чтобы никто не перерабатывал."',
                    'correct': True,
                    'explanation': 'Вы предложили конструктивное решение для всей команды'
                }
            ],
            'multiple_choice': True
        },
        {
            'id': 2,
            'situation': 'Продавец настаивает: "Этот товар последний, и его уже хотят купить несколько человек. Если не возьмете сейчас - больше шанса не будет!"',
            'manipulation_type': 'Создание искусственного дефицита и срочности',
            'options': [
                {
                    'text': '"Тогда я беру! Не хочу упускать возможность!"',
                    'correct': False,
                    'explanation': 'Вы поддались давлению искусственного дефицита'
                },
                {
                    'text': '"Спасибо, мне нужно время подумать. Если купят другие - значит, не моё."',
                    'correct': True,
                    'explanation': 'Вы сохранили самообладание и не поддались давлению'
                },
                {
                    'text': '"Можете оставить мне контакты этих покупателей? Хочу уточнить детали."',
                    'correct': True,
                    'explanation': 'Вы проверили достоверность информации о других покупателях'
                },
                {
                    'text': '"Есть ли у вас аналогичные товары или когда будет новая поставка?"',
                    'correct': True,
                    'explanation': 'Вы выяснили реальную ситуацию с наличием товара'
                }
            ],
            'multiple_choice': True
        },
        {
            'id': 3,
            'situation': 'Друг говорит: "Я всегда тебе помогал, а теперь ты отказываешь в маленькой услуге? Видимо, наша дружба ничего не значит."',
            'manipulation_type': 'Манипуляция чувством вины и долга',
            'options': [
                {
                    'text': '"Ты прав, извини. Конечно помогу!"',
                    'correct': False,
                    'explanation': 'Вы поддались манипуляции через чувство вины'
                },
                {
                    'text': '"Я ценю твою помощь в прошлом, но сейчас у меня другие приоритеты. Это не связано с нашей дружбой."',
                    'correct': True,
                    'explanation': 'Вы отделили прошлую помощь от текущей ситуации'
                },
                {
                    'text': '"Давай обсудим, почему для тебя так важна эта услуга именно сейчас?"',
                    'correct': True,
                    'explanation': 'Вы перевели разговор в конструктивное русло'
                },
                {
                    'text': '"Может быть, найдем другое решение твоей проблемы?"',
                    'correct': True,
                    'explanation': 'Вы предложили альтернативный подход'
                }
            ],
            'multiple_choice': True
        },
        {
            'id': 4,
            'situation': 'Начальник говорит: "Только ты можешь справиться с этой задачей. Все остальные недостаточно компетентны. Если откажешься - подведешь всю команду."',
            'manipulation_type': 'Лесть и давление ответственностью',
            'options': [
                {
                    'text': '"Хорошо, я сделаю, раз только я могу!"',
                    'correct': False,
                    'explanation': 'Вы поверили в исключительность и взяли непосильную нагрузку'
                },
                {
                    'text': '"Спасибо за доверие, но давайте распределим задачи между командой. Я могу научить других."',
                    'correct': True,
                    'explanation': 'Вы предложили разумное распределение ответственности'
                },
                {
                    'text': '"Можете пояснить, почему именно я должен это сделать? Какие конкретно навыки требуются?"',
                    'correct': True,
                    'explanation': 'Вы запросили конкретику вместо эмоционального давления'
                },
                {
                    'text': '"Какой у нас дедлайн? Может быть, мы можем разбить задачу на части?"',
                    'correct': True,
                    'explanation': 'Вы предложили конкретный план работы'
                }
            ],
            'multiple_choice': True
        },
        {
            'id': 5,
            'situation': 'Родственник говорит: "Все нормальные люди уже создали семьи в твоем возрасте. Ты что, хочешь остаться одиноким?"',
            'manipulation_type': 'Социальное давление и создание образа "нормальности"',
            'options': [
                {
                    'text': '"Ты прав, мне нужно срочно искать пару..."',
                    'correct': False,
                    'explanation': 'Вы поддались социальному давлению и приняли чужое определение "нормальности"'
                },
                {
                    'text': '"У каждого свой путь. Я ценю твою заботу, но мои жизненные решения - это мой выбор."',
                    'correct': True,
                    'explanation': 'Вы вежливо отстояли право на собственный жизненный путь'
                },
                {
                    'text': '"А что именно значит \'нормальный\' в наше время? Мне интересно твое мнение."',
                    'correct': True,
                    'explanation': 'Вы перевели разговор в философское русло, избежав давления'
                },
                {
                    'text': '"Счастье у каждого свое. Я сейчас сосредоточен на других аспектах жизни."',
                    'correct': True,
                    'explanation': 'Вы мягко обозначили свои приоритеты'
                }
            ],
            'multiple_choice': True
        }
    ]
    return jsonify(scenarios)

if __name__ == '__main__':
    print("🚀 Сервер запущен!")
    print("📝 Доступные страницы:")
    print("   http://localhost:5000/ - Главная")
    print("   http://localhost:5000/games - Все игры") 
    print("   http://localhost:5000/manipulations - Приемы манипуляции")
    print("   http://localhost:5000/about - О проекте")
    print("   http://localhost:5000/game1 - Игра 1")
    print("   http://localhost:5000/game2 - Игра 2")
    print("   http://localhost:5000/game3 - Игра 3")
    
    app.run(debug=True, port=5000)