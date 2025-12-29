import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    # 1. Геттеры
    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

     # 2. Добавление товара в чек
    def add_item_to_cheque(self, name):

        # Проверка длины названия товара
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        
        # Проверка наличия товара в справочнике
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        
        # Добавление товара в чек
        self.__name_items.append(name)
        self.__number_items += 1
        

    # 3. Удаление товара из чека
    def delete_item_from_check(self, name):
            
            # Проверка наличия товара в чеке
            if name not in self.__name_items:
                raise NameError('Позиция отсутствует в чеке')
            
            # Удаление товара
            self.__name_items.remove(name)
            self.__number_items -= 1

    # 4. Общая стоимость товаров
    def check_amount(self):
        try:
            total = []
            for item in self.__name_items:
                total.append(self.__item_price[item])
            
            total_sum = sum(total)
            
            # Применение скидки 10%, если в чеке больше 10 товаров
            if self.__number_items > 10:
                total_sum *= 0.9
            
            return total_sum
        
        except (KeyError, TypeError):
            return 0
       

    # 5. НДС для товаров со ставкой 20%
    def twenty_percent_tax_calculation(self):
        try:
            total = []
            
            for item in self.__name_items:
                if self.__tax_rate.get(item) == 20:
                    total.append(self.__item_price[item])
            
            if not total:
                return 0
            
            total_sum = sum(total)
            
            # Учитываем скидку при количестве товаров > 10
            if self.__number_items > 10:
                total_sum *= 0.9
            
            # НДС = стоимость товара * 0,2
            return total_sum * 0.2
        except (KeyError, TypeError):
            return 0
       

    # 6. НДС для товаров со ставкой 10%
    def ten_percent_tax_calculation(self):
        try:
            total = []
            
            for item in self.__name_items:
                if self.__tax_rate.get(item) == 10:
                    total.append(self.__item_price[item])
            
            if not total:
                return 0
            
            total_sum = sum(total)
            
            # Учитываем скидку при количестве товаров > 10
            if self.__number_items > 10:
                total_sum *= 0.9
            
            # НДС = стоимость товара * 0,1
            return total_sum * 0.1
            
        except (KeyError, TypeError):
            return 0

    # 7. Общая сумма налогов
    def total_tax(self):
            return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()

    # 8. Номер телефона покупателя
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            # Проверка, что переданная строка состоит только из цифр
            str_number = str(telephone_number) 
            if not str_number.isdigit():
                raise ValueError('Необходимо ввести цифры')
            
            # Проверка длины номера 
            if len(str_number) != 10:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')
    
            return f'+7{str_number}'
            
        except ValueError:
            raise