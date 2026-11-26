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
score = 0
for question in questions:
    answers = question["answers"]
    print(question["question"])
    for index, answer in enumerate(answers,1):
        print(str(index) + ". " + answer)
    otvet = "арбуз"
    while True:
        otvet = input("Введите вариант ответа: ")
        if otvet.isdigit():
            otvet = int(otvet)
            if otvet > len(answers):
                print("Ошибка! Неверная цифра ответа.")
            else:
                break
        else:
            print("Ошибка! Введите цифру. ")
    if otvet == question["correct"]:
        score+=question["points"]
print("Ваш результат: " , str(score))

        
