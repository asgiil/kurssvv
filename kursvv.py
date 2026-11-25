# Разработка системы тестирования знаний (викторина) с вопросами из файла и подсчетом баллов
# 1. Прочитать данные из файла
# 2. Для каждого вопроса вывести на экран сначала вопрос,а потом варианты ответов 
# 3. Посчитать верные ответы 
# 4. Подсчитать количество баллов
# 5. Вывести на экран результат
# 6. Сохранить результаты в файл

import json

with open("test_victorine.json", "r", encoding="utf-8") as file:
    data = json.load(file)
questions = data["quiz"]["questions"]
first_question = questions[0]
answers = first_question["answers"][0]
print(first_question["question"]+"\n"+answers)