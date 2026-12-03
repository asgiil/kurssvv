# Разработка системы тестирования знаний (викторина) с вопросами из файла и подсчетом баллов
# 1. Прочитать данные из файла
# 2. Для каждого вопроса вывести на экран сначала вопрос,а потом варианты ответов 
# 3. Посчитать верные ответы 
# 4. Подсчитать количество баллов
# 5. Вывести на экран результат
# 6. Сохранить результаты в файл
# 7. В начале викторины спрашивать имя человека
# 8. Какую викторину хочет человек
# 9. Записывать все результаты в отдельный файл
# 10. При результате > 60 б. выводить радужную надпись(мини поддержка)


import os 
import json

viktorines = [entry.name for entry in os.scandir('./viktorines') if entry.is_file()]
for vs in viktorines:
    print(vs)
while True:
    vi = input("Введите название викторины: ")
    vi += '.json'
    if vi not in viktorines:
        print("Неправильное название викторины")
    else:
        break
with open( './viktorines/' + vi, "r", encoding="utf-8") as file:
    data = json.load(file)
questions = data["quiz"]["questions"]
score = 0
for question in questions:
    answers = question["answers"]
    print(question["question"])
    for index, answer in enumerate(answers,1):
        print(str(index) + ". " + answer)
    otvet = "arbuzz"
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
    os.system('cls' if os.name == 'nt' else 'clear')
print("Ваш результат: " , str(score))

        
