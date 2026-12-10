from restaurant import Dish, Order, Reservation

menu = [
    Dish(1, "Пицца", 2500),
    Dish(2, "Бургер", 1800),
    Dish(3, "Паста", 2200),
    Dish(4, "Салат", 1500)
]

orders = []
reservations = []


def show_menu():
    print("\n--- МЕНЮ РЕСТОРАНА ---")
    print("Добро пожаловать в наш ресторан!")
    for dish in menu:
        dish.display()


def add_order():
    show_menu()

    try:
        dish_id = int(input("Выберите номер блюда: "))
        dish = next((d for d in menu if d.dish_id == dish_id), None)

        if dish is None:
            print("Такого блюда нет!")
            return

        customer = input("Введите имя клиента: ")

        order = Order(len(orders) + 1, customer, dish)
        orders.append(order)

        print("Заказ успешно добавлен!")
        print("Спасибо за заказ! Приятного аппетита!")

    except ValueError:
        print("Введите корректный номер!")


def show_orders():
    print("\n--- СПИСОК ЗАКАЗОВ ---")

    if not orders:
        print("Заказов пока нет.")
        return

    for order in orders:
        order.display()


def add_reservation():
    try:
        customer = input("Имя клиента: ")
        table = int(input("Номер столика: "))
        date = input("Дата (ДД.ММ.ГГГГ): ")
        time = input("Время (ЧЧ:ММ): ")

        for reservation in reservations:
            if (reservation.table_number == table
                    and reservation.date == date
                    and reservation.time == time):
                print("Этот столик уже забронирован!")
                return

        reservation = Reservation(
            len(reservations) + 1,
            customer, table, date, time
        )

        reservations.append(reservation)
        print("Столик успешно забронирован!")

    except ValueError:
        print("Введите корректный номер столика!")


def show_reservations():
    print("\n--- СПИСОК БРОНИРОВАНИЙ ---")

    if not reservations:
        print("Бронирований пока нет.")
        return

    for reservation in reservations:
        reservation.display()


def main():
    while True:
        print("\n===== RESTAURANT MANAGEMENT =====")
        print("1. Посмотреть меню")
        print("2. Добавить заказ")
        print("3. Посмотреть заказы")
        print("4. Забронировать столик")
        print("5. Посмотреть бронирования")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            show_menu()
        elif choice == "2":
            add_order()
        elif choice == "3":
            show_orders()
        elif choice == "4":
            add_reservation()
        elif choice == "5":
            show_reservations()
        elif choice == "0":
            print("Программа завершена!")
            break
        else:
            print("Неверный выбор!")


if __name__ == "__main__":
    main()