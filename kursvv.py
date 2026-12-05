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
from datetime import date
import colorsys
import time

today = date.today()
name = input("Введите свое имя: ")
viktorines = [entry.name.removesuffix('.json') for entry in os.scandir('./viktorines') if entry.is_file()]
for vs in viktorines:
    print(vs)
while True:
    vi = input("Введите название викторины: ")
    if vi not in viktorines:
        print("Неправильное название викторины")
    else:
        break
with open( './viktorines/' + vi + ".json", "r", encoding="utf-8") as file:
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

dannie = {
    "Title": " Викторина:" + vi,
    "Date": str(today),
    "Name": name,
    "Rezult": score  
}

with open('ESHKEREBRO/result.json' , "r", encoding="utf-8") as file:
    data = json.load(file)
    data.append(dannie)
with open('ESHKEREBRO/result.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

    
kotik =''' ╱|、
(˚ˎ 。7  
|、˜〵          
じしˍ,)ノ Ты умничка,молодец!!!♡'''
if score >= 60:
    offset = 0.0
    try:
        while True:
            print("Ваш результат:" , str(score))
            out = ""
            for i, char in enumerate(kotik):
                hue = (offset + i * 0.04) % 1.0
                r, g, b = [int(c * 255) for c in colorsys.hsv_to_rgb(hue, 1.0, 1.0)]
                out += f"\033[38;2;{r};{g};{b}m{char}"

            print(f"\r{out}\033[0m", end="", flush=True)
            offset += 0.02
            time.sleep(0.03)
            os.system('cls' if os.name == 'nt' else 'clear')
    except KeyboardInterrupt:
        print("\033[0m") 
