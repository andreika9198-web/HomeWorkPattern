from __future__ import annotations
from abc import ABC, abstractmethod
from .manager_pizza import DataManager, ManagerCheck
from .calculation import CalculationPizza
from .basket_manager import BasketManager, Basket
from datetime import datetime
import os

# ===== КОНСТАНТЫ =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Путь к папке pizza
DATA_FILE = os.path.join(BASE_DIR, 'data.json')  # Файл с меню
COSTS_FILE = os.path.join(BASE_DIR, 'costs.json')  # Файл с себестоимостью
PRICE_ORDER_FILE = os.path.join(BASE_DIR, 'price_order.json')  # Файл со статистикой
CHECK_DIR = os.path.join(BASE_DIR, 'check')  # Папка для чеков

# Словарь соответствия категорий для изменения цен
CATEGORY_MAPPING = {
    'тесто': 'doughs',  # категория тесто → ключ в JSON
    'соус': 'sauces',  # категория соус → ключ в JSON
    'топпинг': 'toppings',  # категория топпинг → ключ в JSON
    'пицца': 'prices'  # категория пицца → ключ в JSON
}

# Пароли для входа
USER_PASSWORD = "user123"  # Пароль пользователя
ADMIN_PASSWORD = "admin123"  # Пароль администратора


class Menu:
    """
    КЛАСС: Отображение меню пицц
    НАЗНАЧЕНИЕ: Показывает список всех пицц с рецептами и ценами
    """

    def __init__(self, data_menu: dict):
        """
        КОНСТРУКТОР: Инициализация меню
        :param data_menu: словарь с данными из data.json (рецепты и цены)
        """
        self.data_menu = data_menu  # Сохраняем данные меню

    def display(self):
        """
        МЕТОД: Вывести меню на экран
        :return: None
        ЧТО ДЕЛАЕТ: Печатает каждую пиццу, её состав и цену
        """
        for pizza in self.data_menu['recipes']:
            print(40 * '_')
            print(f'Пицца: "{pizza}"')
            print('Состав: ')
            for compound in self.data_menu['recipes'][pizza]:
                print(f'  -{compound}')
            print(f'Цена: {self.data_menu['prices'][pizza]}')


class MenuDisplay:
    """
    КЛАСС: Отображение элементов меню (топпинги, тесто, соусы)
    НАЗНАЧЕНИЕ: Выводит на экран списки доступных опций (SRP - единственная ответственность)
    """

    @staticmethod
    def display_toppings(toppings_data: dict, show_prices: bool = False):
        """
        СТАТИЧЕСКИЙ МЕТОД: Показать список топпингов
        :param toppings_data: словарь топпингов {название: цена}
        :param show_prices: показывать цены? True - да, False - только названия
        :return: словарь топпингов
        """
        print('Топпинг: ')
        if show_prices:
            for k, v in toppings_data.items():
                print(f'  • {k} - {v} руб.')
        else:
            for k in toppings_data:
                print(f'  • {k}')
        return toppings_data

    @staticmethod
    def display_doughs(doughs_data: dict, show_prices: bool = False):
        """
        СТАТИЧЕСКИЙ МЕТОД: Показать виды теста
        :param doughs_data: словарь видов теста {название: цена}
        :param show_prices: показывать цены?
        :return: словарь видов теста
        """
        print('Тесто: ')
        if show_prices:
            for k, v in doughs_data.items():
                print(f'  • {k} - {v} руб.')
        else:
            for k in doughs_data:
                print(f'  • {k}')
        return doughs_data

    @staticmethod
    def display_sauces(sauces_data: dict, show_prices: bool = False):
        """
        СТАТИЧЕСКИЙ МЕТОД: Показать соусы
        :param sauces_data: словарь соусов {название: цена}
        :param show_prices: показывать цены?
        :return: словарь соусов
        """
        print('Соус: ')
        if show_prices:
            for k, v in sauces_data.items():
                print(f'  • {k} - {v} руб.')
        else:
            for k in sauces_data:
                print(f'  • {k}')
        return sauces_data

    @staticmethod
    def display_pizzas(pizzas_data: dict):
        """
        СТАТИЧЕСКИЙ МЕТОД: Показать пиццы с ценами
        :param pizzas_data: словарь пицц {название: цена}
        :return: словарь пицц
        """
        print('Пицца: ')
        for k, v in pizzas_data.items():
            print(f'  • {k} - {v} руб.')
        return pizzas_data


class MenuFacade(ABC):
    """
    АБСТРАКТНЫЙ КЛАСС: Базовый фасад
    НАЗНАЧЕНИЕ: Общий интерфейс для всех фасадов (паттерн Фасад)
    """

    def __init__(self):
        """КОНСТРУКТОР: Загружает общие данные и пути к файлам"""
        self._files = DATA_FILE  # Путь к data.json
        self._files_2 = COSTS_FILE  # Путь к costs.json
        self._files_price = PRICE_ORDER_FILE  # Путь к price_order.json
        self._files_check = CHECK_DIR  # Путь к папке check
        self.manager = DataManager(self._files).read_data()  # Данные меню

    @abstractmethod
    def show_main_menu(self):
        """АБСТРАКТНЫЙ МЕТОД: Показать главное меню (реализуется в наследниках)"""
        pass

    @abstractmethod
    def show_pizza_menu(self):
        """АБСТРАКТНЫЙ МЕТОД: Показать меню пицц (реализуется в наследниках)"""
        pass

    # Методы с дефолтной реализацией (кидают ошибку если вызваны не из того класса)
    def order_pizza(self, pizza):
        """МЕТОД: Добавить пиццу в корзину (только для пользователя)"""
        raise PermissionError("❌ Действие доступно только пользователю")

    def add_topping(self, topping):
        """МЕТОД: Добавить топпинг (только для пользователя)"""
        raise PermissionError("❌ Действие доступно только пользователю")

    def change_price(self, category, item, price):
        """МЕТОД: Изменить цену (только для администратора)"""
        raise PermissionError("❌ Действие доступно только администратору")

    def show_statistics(self):
        """МЕТОД: Показать статистику (только для администратора)"""
        raise PermissionError("❌ Действие доступно только администратору")

    def show_all_orders(self):
        """МЕТОД: Показать все заказы (только для администратора)"""
        raise PermissionError("❌ Действие доступно только администратору")


class UserMenuFacade(MenuFacade):
    """
    КЛАСС: Фасад для пользователя
    НАЗНАЧЕНИЕ: Все действия, доступные обычному посетителю пиццерии
    """

    def __init__(self):
        """КОНСТРУКТОР: Инициализация пользовательского фасада"""
        super().__init__()  # Вызов конструктора родителя
        self.manager_save = DataManager(self._files_price)  # Для сохранения статистики
        self._menu = Menu(self.manager)  # Меню для отображения
        self.basket_manager = BasketManager()  # Управление корзиной
        self._price = CalculationPizza(self.basket_manager.get_basket(), self.manager)  # Расчеты
        self.manager_2 = DataManager(self._files_2).read_data()  # Данные себестоимости
        self._menu_display = MenuDisplay()  # Отображение элементов

    def show_main_menu(self):
        """
        МЕТОД: Показать главное меню пользователя
        ВЫВОДИТ:
        1. Посмотреть меню
        2. Выход
        """
        print("\n" + "=" * 40)
        print("🍕 ДОБРО ПОЖАЛОВАТЬ В ПИЦЦЕРИЮ! 🍕")
        print("=" * 40)
        print("1. Посмотреть меню")
        print("2. Выход")

    def show_pizza_menu(self):
        """МЕТОД: Показать меню всех пицц с рецептами и ценами"""
        self._menu.display()

    def order_pizza(self, pizza: str):
        """
        МЕТОД: Добавить пиццу в корзину
        :param pizza: название пиццы (Маргарита, Пепперони и т.д.)
        """
        self.basket_manager.add_pizza(pizza)

    def add_topping(self, topping: str):
        """
        МЕТОД: Добавить топпинг к последней добавленной пицце
        :param topping: название топпинга (сыр, грибы, бекон и т.д.)
        """
        self.basket_manager.add_topping(topping)

    def show_my_orders(self):
        """
        МЕТОД: Показать содержимое корзины пользователя
        ВЫВОДИТ: список всех заказов с пиццами и топпингами
        """
        list_basket = self.basket_manager.get_basket()
        print(f'\nСписок заказа: ')
        for i in range(len(list_basket)):
            for key, val in list_basket[i].items():
                print(f'Заказ номер: {key} ')
                print("Содержимое заказа:")
                for cont in val:
                    if val[0] == cont:
                        print(f'Пицца: ')
                        print(f'  -{cont}')
                        if len(val) > 1:
                            print('Топинг: ')
                    else:
                        print(f'  -{cont}')
                print(40 * '_')
        self._price.calculation()  # Показываем итоговую сумму

    def display_topping(self):
        """МЕТОД: Показать список доступных топпингов (без цен)"""
        return self._menu_display.display_toppings(self.manager['toppings'], show_prices=False)

    def display_doughs(self):
        """МЕТОД: Показать список видов теста (без цен)"""
        return self._menu_display.display_doughs(self.manager['doughs'], show_prices=False)

    def display_sauces(self):
        """МЕТОД: Показать список соусов (без цен)"""
        return self._menu_display.display_sauces(self.manager['sauces'], show_prices=False)

    def data_save(self):
        """
        МЕТОД: Сохранить статистику продаж
        :return: словарь со статистикой (выручка, прибыль, затраты, количество пицц)
        """
        revenue = self._price.price_pizza  # Выручка
        cost = self._price.calculate_total_cost(self.manager_2)  # Затраты
        profit = revenue - cost  # Прибыль
        data = {
            "revenue": revenue,
            "profit": profit,
            "cost": cost,
            "total_pizzas": self._price.counter_pizza,
            "pizza_counts": {
                "Маргарита": self._price.counters["Маргарита"],
                "Пепперони": self._price.counters["Пепперони"],
                "Гавайская": self._price.counters["Гавайская"],
                "4 сыра": self._price.counters["4 сыра"],
                "Вегетарианская": self._price.counters["Вегетарианская"],
                "Пользовательская": self._price.counters["Пользовательская"]
            }
        }
        self.manager_save.save_data_price(data)  # Сохраняем с суммированием
        return data

    def save_check(self):
        """
        МЕТОД: Сохранить чек заказа в файл
        ФАЙЛ: check/check_N.json (где N - номер по порядку)
        """
        list_basket = self.basket_manager.get_basket()
        price = self._price.price_pizza
        now = datetime.now()
        date_time = now.strftime("%d.%m.%Y %H:%M")
        dict_time = {'time': date_time}
        dict_price = {'price': price}
        list_time_price = [dict_time, dict_price]
        new_data = [list_time_price, list_basket]
        path = self._files_check

        os.makedirs(path, exist_ok=True)  # Создаем папку если нет
        my_files = os.listdir(path)  # Список существующих чеков
        count_files = len(my_files) + 1  # Новый номер
        save_path = os.path.join(path, f'check_{count_files}.json')
        manager_save_check = DataManager(save_path)
        manager_save_check.save_data(new_data)  # Сохраняем чек


class AdminMenuFacade(MenuFacade):
    """
    КЛАСС: Фасад для администратора
    НАЗНАЧЕНИЕ: Все действия, доступные администратору пиццерии
    """

    def __init__(self):
        """КОНСТРУКТОР: Инициализация административного фасада"""
        super().__init__()
        self.manager_check = ManagerCheck()  # Для чтения чеков
        self.manager_save = DataManager(self._files)  # Для сохранения изменений
        self.manager_price = DataManager(self._files_price).read_data()  # Данные статистики
        self._menu = Menu(self.manager)  # Меню для отображения
        self._menu_display = MenuDisplay()  # Отображение элементов

    def show_main_menu(self):
        """
        МЕТОД: Показать главное меню администратора
        ВЫВОДИТ:
        1. Посмотреть меню
        2. Изменить цену
        3. Просмотреть статистику
        4. Просмотреть историю заказов
        0. Выход
        """
        print("\n" + "=" * 40)
        print("👑 АДМИН-ПАНЕЛЬ 👑")
        print("=" * 40)
        print("1. Посмотреть меню")
        print("2. Изменить цену")
        print("3. Просмотреть статистику")
        print("4. Просмотреть историю заказов")
        print("0. Выход")

    def show_pizza_menu(self):
        """МЕТОД: Показать меню всех пицц с рецептами и ценами"""
        print("\n📋 ТЕКУЩЕЕ МЕНЮ:")
        self._menu.display()

    def change_price(self, name: str, name_elements: str, new_price: int):
        """
        МЕТОД: Изменить цену товара
        :param name: категория (тесто/соус/топпинг/пицца)
        :param name_elements: название товара
        :param new_price: новая цена
        """
        if new_price <= 0:
            print("❌ Цена не может быть отрицательной или нулевой")
            return

        data = self.manager

        if name in CATEGORY_MAPPING:
            change = CATEGORY_MAPPING[name]  # Получаем ключ в JSON

            if change not in data:
                print(f"❌ Категория '{name}' не найдена в данных")
                return

            if name_elements not in data[change]:
                print(f"❌ Товар '{name_elements}' не найден в категории '{name}'")
                return

            old_price = data[change][name_elements]

            if old_price == new_price:
                print(f"⚠️ Внимание! Новая цена ({new_price} руб.) совпадает с текущей.")
            else:
                data[change][name_elements] = new_price
                print(f'✅ {name_elements}: {old_price} руб. → {new_price} руб.')
                self.manager_save.save_data(data)  # Сохраняем изменения
                print(f"Цена успешно изменена!")
        else:
            print('❌ Введены некорректные данные. Доступные категории: тесто, соус, топпинг, пицца')

    def display_topping(self):
        """МЕТОД: Показать список топпингов с ценами"""
        return self._menu_display.display_toppings(self.manager['toppings'], show_prices=True)

    def display_doughs(self):
        """МЕТОД: Показать виды теста с ценами"""
        return self._menu_display.display_doughs(self.manager['doughs'], show_prices=True)

    def display_sauces(self):
        """МЕТОД: Показать соусы с ценами"""
        return self._menu_display.display_sauces(self.manager['sauces'], show_prices=True)

    def display_pizza(self):
        """МЕТОД: Показать пиццы с ценами"""
        return self._menu_display.display_pizzas(self.manager['prices'])

    def show_statistics(self):
        """
        МЕТОД: Показать статистику продаж
        ВЫВОДИТ: выручку, прибыль, затраты, количество проданных пицц
        """
        statistika = self.manager_price
        print(40 * '=')
        print(f'Выручка: {statistika["revenue"]} ')
        print(f'Прибыль: {statistika["profit"]} ')
        print(f'Затраты: {statistika["cost"]} ')
        print(f'Количество проданных пицц: {statistika["total_pizzas"]} ')
        print('')
        for k, v in statistika['pizza_counts'].items():
            print(f'{k} - {v}')
        print(40 * '=')

    def show_all_orders(self):
        """
        МЕТОД: Показать историю всех заказов из папки check
        ВЫВОДИТ: для каждого чека - время, сумму и состав заказа
        """
        path = self._files_check

        if not os.path.exists(path):
            print("\n📭 История заказов пуста")
            return

        my_files = [f for f in os.listdir(path) if f.startswith('check_') and f.endswith('.json')]

        if not my_files:
            print("\n📭 Нет сохраненных чеков")
            return

        for i, file in enumerate(sorted(my_files), 1):
            print(f"\n{'=' * 50}")
            print(f"👤 КЛИЕНТ #{i}")
            print(f"{'=' * 50}")

            read_path = os.path.join(path, file)
            data = self.manager_check.read_data(read_path)

            if data and len(data) >= 2:
                print(f"🕐 Время покупки: {data[0][0].get('time', 'Не указано')}")
                print(f"💰 Сумма покупки: {data[0][1].get('price', 0)} руб.")
                print(f"\n{'─' * 40}")
                print("🛒 СОСТАВ ЗАКАЗА:")
                print(f"{'─' * 40}")

                orders_list = data[1]
                for order_dict in orders_list:
                    for order_number, items in order_dict.items():
                        print(f"\n📋 Заказ №{order_number}")
                        for item in items:
                            print(f"  • {item}")


class AccessProxy:
    """
    КЛАСС: Прокси для аутентификации
    НАЗНАЧЕНИЕ: Проверяет роль пользователя и пароль (паттерн Прокси)
    """

    @staticmethod
    def login():
        """
        СТАТИЧЕСКИЙ МЕТОД: Вход в систему
        :return: "user" - если пользователь, "admin" - если админ, False - если ошибка
        """
        print("\n🔐 ВХОД В СИСТЕМУ")
        role = input("Роль (user/admin): ").lower()
        password = input("Пароль: ")

        if role == "admin" and password == ADMIN_PASSWORD:
            print("👑 Добро пожаловать, Администратор!")
            return "admin"
        elif role == "user" and password == USER_PASSWORD:
            name = input("Ваше имя: ")
            print(f"🍕 Добро пожаловать, {name}!")
            return "user"
        else:
            print("❌ Неверные данные!")
            return False