MIN_ORDERS = 12
ORDERS = {
    "Mango": 17,
    "Banana": 9,
    "Pineapple": 12,
    "Coconut": 6,
}


def show_orders(orders, minimum):
    for name, count in orders.items():
        if count >= minimum:
            print(f"{name:10} {count:6}  {'#' * count}")


if __name__ == "__main__":
    print(f"Fictional drinks with at least {MIN_ORDERS} orders")
    print(f"{'Drink':10} {'Orders':>6}  Each # is one order")
    show_orders(ORDERS, MIN_ORDERS)
