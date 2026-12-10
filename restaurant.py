class Dish:
    def __init__(self, dish_id, name, price):
        self.dish_id = dish_id
        self.name = name
        self.price = price

    def display(self):
        print(f"{self.dish_id}. {self.name} — {self.price} тг")


class Order:
    def __init__(self, order_id, customer_name, dish):
        self.order_id = order_id
        self.customer_name = customer_name
        self.dish = dish

    def display(self):
        print(f"Заказ №{self.order_id}")
        print(f"Клиент: {self.customer_name}")
        print(f"Блюдо: {self.dish.name}")
        print(f"Сумма: {self.dish.price} тг")


class Reservation:
    def __init__(self, reservation_id, customer_name,
                 table_number, date, time):
        self.reservation_id = reservation_id
        self.customer_name = customer_name
        self.table_number = table_number
        self.date = date
        self.time = time

    def display(self):
        print(f"Бронь №{self.reservation_id}")
        print(f"Клиент: {self.customer_name}")
        print(f"Столик: {self.table_number}")
        print(f"Дата: {self.date}, время: {self.time}")