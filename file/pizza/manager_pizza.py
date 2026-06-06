from __future__ import annotations
from abc import ABC, abstractmethod
import json
import os
from typing import Any, Optional


class Manager(ABC):
    @abstractmethod
    def save_data(self, data):
        pass

    @abstractmethod
    def read_data(self):
        pass


class DataManager(Manager):
    """Класс для записи и чтения в формате json"""

    def __init__(self, file):
        self.file = file

    def save_data(self, data):
        """Метод для записи данных в файл формате json"""
        with open(self.file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def read_data(self):
        """Метод для чтения файлы json и десереализации в объект Python"""
        try:
            with open(self.file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
            print('Файл не найден')
            return None

    def save_data_price(self, new_stats):
        """Обновляет статистику: суммирует новые значения со старыми"""
        try:
            with open(self.file, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}

        if isinstance(data, list):
            stats_dict = None
            for item in data:
                if isinstance(item, dict) and "revenue" in item:
                    stats_dict = item
                    break

            if stats_dict is None:
                stats_dict = {}
                data.append(stats_dict)
        else:
            stats_dict = data

        # СУММИРУЕМ значения
        stats_dict["revenue"] = stats_dict.get("revenue", 0) + new_stats.get("revenue", 0)
        stats_dict["profit"] = stats_dict.get("profit", 0) + new_stats.get("profit", 0)
        stats_dict["cost"] = stats_dict.get("cost", 0) + new_stats.get("cost", 0)
        stats_dict["total_pizzas"] = stats_dict.get("total_pizzas", 0) + new_stats.get("total_pizzas", 0)

        if "pizza_counts" not in stats_dict:
            stats_dict["pizza_counts"] = {}

        for pizza, count in new_stats.get("pizza_counts", {}).items():
            stats_dict["pizza_counts"][pizza] = stats_dict["pizza_counts"].get(pizza, 0) + count

        with open(self.file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


class ManagerCheck:
    """Класс для чтения чеков"""

    @staticmethod
    def read_data(file_3):
        try:
            with open(file_3, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
            print('Файл не найден')
            return None