from typing import Dict, List, Any


class CalculationPizza:
    def __init__(self, list_pizza: List[Dict], data_pizza: Dict[str, Any]):
        self.list_pizza = list_pizza
        self.data_pizza = data_pizza
        self.price_pizza = 0
        self.counters = {
            "Маргарита": 0, "Пепперони": 0, "Гавайская": 0,
            "4 сыра": 0, "Вегетарианская": 0, "Пользовательская": 0
        }
        self.counter_pizza = 0

    def calculation(self) -> int:
        """Расчет стоимости заказа (более безопасная версия)"""
        for order_dict in self.list_pizza:
            for order_num, items in order_dict.items():
                for item in items:
                    # Поиск цены в разных категориях
                    if item in self.data_pizza.get('prices', {}):
                        self.price_pizza += self.data_pizza['prices'][item]
                        if item in self.counters:
                            self.counters[item] += 1
                        self.counter_pizza += 1
                    elif item == 'Пользовательская':
                        self.price_pizza += 200
                        self.counters['Пользовательская'] += 1
                        self.counter_pizza += 1
                    elif item in self.data_pizza.get('toppings', {}):
                        self.price_pizza += self.data_pizza['toppings'][item]
                    elif item in self.data_pizza.get('doughs', {}):
                        self.price_pizza += self.data_pizza['doughs'][item]
                    elif item in self.data_pizza.get('sauces', {}):
                        self.price_pizza += self.data_pizza['sauces'][item]

        print(f'Сумма: {self.price_pizza}')
        return self.price_pizza

    def calculate_total_cost(self, costs: Dict) -> int:
        """Возвращает общую сумму затрат"""
        total_cost = 0

        for order in self.list_pizza:
            for order_num, items in order.items():
                for item in items:
                    if item in costs.get('prices', {}):
                        total_cost += costs['prices'][item]
                    elif item in costs.get('toppings', {}):
                        total_cost += costs['toppings'][item]
                    elif item in costs.get('doughs', {}):
                        total_cost += costs['doughs'][item]
                    elif item in costs.get('sauces', {}):
                        total_cost += costs['sauces'][item]
                    elif item == 'Пользовательская':
                        total_cost += costs.get('custom_pizza', 150)

        return total_cost

    @staticmethod
    def profit(revenue: int, cost: int) -> int:
        return revenue - cost