import unittest
from restaurant import Dish, Order, Reservation


class TestRestaurant(unittest.TestCase):

    def test_dish_creation(self):
        dish = Dish(1, "Pizza", 2500)
        self.assertEqual(dish.dish_id, 1)
        self.assertEqual(dish.name, "Pizza")
        self.assertEqual(dish.price, 2500)

    def test_order_creation(self):
        dish = Dish(1, "Pizza", 2500)
        order = Order(1, "Ivan", dish)
        self.assertEqual(order.order_id, 1)
        self.assertEqual(order.customer_name, "Ivan")
        self.assertEqual(order.dish.name, "Pizza")

    def test_reservation_creation(self):
        reservation = Reservation(1, "Ivan", 5, "12.12.2026", "18:00")
        self.assertEqual(reservation.reservation_id, 1)
        self.assertEqual(reservation.customer_name, "Ivan")
        self.assertEqual(reservation.table_number, 5)
        self.assertEqual(reservation.date, "12.12.2026")
        self.assertEqual(reservation.time, "18:00")


if __name__ == "__main__":
    unittest.main()