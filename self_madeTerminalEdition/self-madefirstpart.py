tasks = {
    "1) Утренняя зарядка": (15, "10 минут базовых упражнений для бодрости на весь день"),
    "2) Отжимания": (10, "3 подхода по 10-15 раз для укрепления груди и рук"),
    "3) Приседания": (10, "4 подхода по 20 раз для развития ног и ягодиц"),
    "4) Планка": (15, "Держи планку 2 минуты для укрепления кора"),
    "5) Чтение книги": (25, "Прочти 30 страниц любой развивающей литературы"),
    "6) Иностранные слова": (30, "Выучи 15 новых слов на выбранном языке"),
    "7) Медитация": (20, "10 минут осознанного дыхания и сосредоточения"),
    "8) Прогулка на свежем воздухе": (15, "30-минутная прогулка в парке или на природе"),
    "9) Ведение дневника": (20, "Запиши 5 событий дня и свои мысли о них"),
    "10) Питьевой режим": (10, "Выпей 2 литра воды в течение дня"),
    "11) Осанка": (15, "Следи за прямой спиной 2 часа в течение дня"),
    "12) Новый навык": (35, "Потрать 40 минут на изучение нового полезного умения"),
    "13) Уборка пространства": (15, "Приведи в порядок свою комнату или рабочее место"),
    "14) Ранний подъем": (20, "Встань на 1 час раньше обычного и продуктивно начни день"),
    "15) Цифровой детокс": (25, "Проведи 2 часа без телефона и социальных сетей"),
    "16) Благодарность": (15, "Запиши 3 вещи, за которые ты благодарен сегодня"),
    "17) Здоровый завтрак": (10, "Приготовь и съешь полезный питательный завтрак"),
    "18) Растяжка": (15, "Выполни 15-минутный комплекс упражнений на гибкость"),
    "19) Финансовый учет": (20, "Запиши все расходы за день и проанализируй их"),
    "20) Доброе дело": (30, "Соверши одно осознанное доброе дело для другого человека")
}
ranks_proper = {
    0: "🌫️ Спящий Потенциал",      # Деградация - начало
    5: "👣 Начинающий Пути",
    20: "🦋 Пробуждающийся",
    40: "🌱 Искатель Развития",
    70: "✨ Адепт Прогресса",
    120: "🏆 Виртуоз Дисциплины",
    200: "🎯 Стратег Роста",
    350: "⚡ Мастер Трансформации",
    500: "🌌 Архитектор Будущего",
    700: "🚀 Властелин Эволюции"    # Максимальная продуктивность
}

class PlayerOfProductivity:
    def __init__(self):
        self.points = 0
        self.rank = ranks_proper[0]
        self.notdonetasks = tasks
    def get_rank(self):
        for score, n_rank in ranks_proper.items():
            if self.points >= score:
                self.rank = n_rank
    def raise_point(self, task_amount):
        self.points += task_amount
    def forfiet(self, forfiet_amount):
        self.points -= forfiet_amount
    def to_make_done_task(self, task_name):
        self.notdonetasks.pop(task_name)
    def show_statistics(self):
        return f'{self.points}, {self.rank}'

user1 = PlayerOfProductivity()

def showing_detailinfotask(task_name):
    print(f'\n', '='*100, f'\n')
    print(f'\n',' '*((100-len(task_name))//2) , task_name , ' '*((100-len(task_name))//2) , f'\n')
    print(f'\n', '='*100, f'\n')
    points = tasks[task_name][0]
    describing = tasks[task_name][1]
    
    print('Описание: ')
    print(describing,f'\n')
    print('Количество очков: ')
    print(points, f'\n')
    
    ready = input(f"Вы готовы с выполнением?\n   y - сделали;\n   n - выбрать другое\nВаш выбор: ")
    if ready == 'y':
        print(f'Вам присуждено {points} очков')
        user1.raise_point(points)
        user1.get_rank()
        user1.to_make_done_task(task_name=task_name)
        print(f'Теперь у вас общий счёт {user1.show_statistics()}')
        print(f"\n")
        print(f"\n")
        main()
    elif ready == 'n':
        selecting_task()
    else:
        print('Ошибка: Введите y или n')
        showing_detailinfotask(task_name=task_name)
def selecting_task():
    print('Выберите одно из заданий чтобы узнать по-подробней')
    isokey = False
    names_tasksofuser = user1.notdonetasks.keys()
    for task in names_tasksofuser:
        print(task)
    res = input('Ваш выбор: ')
    for nametask in names_tasksofuser:
        numandtask = nametask.split(') ')
        if numandtask[0] == res:
            showing_detailinfotask(nametask)
            isokey = True
            break
    if isokey == False:
        print('Ошибка: Введите число пункта с заданием',f'\n')
        selecting_task()

def main():
    print(
        f'\n 1) выполнить задание \n',
        f'\n 2) поставить лимит \n'
    )
    choice = input('Ваш выбор: ')
    if choice == '1':
        selecting_task()
    elif choice == '2':
        print('Ошибка: Ведуться технические работы ;) ')
        main()
    else:
        print(f'Ошибка: Введите 1 или 2')
        main()
def main_menu():
    print(f'\n', '='*100, f'\n')
    print(f'\n',' '*42 ,'Из Грязи в Князи', ' '*42 , f'\n')
    print(f'\n', '='*100, f'\n')
    main()
    # while True:
    #     main()


if __name__ == '__main__':
    main_menu()