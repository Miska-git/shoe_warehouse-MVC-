from shoe_model import ShoeModel
from shoe_view import ShoeView
from shoe_controller import ShoeController

def main():
    model = ShoeModel()
    view = ShoeView()
    controller = ShoeController(model, view)

    # pridavanie topadnok
    controller.add_shoe(1, "mužská", "biela", 84.50, "Fila", 42)
    controller.add_shoe(2, "ženská", "červená", 74.20, "Adidas", 39)
    controller.add_shoe(3, "mužská", "hnedá", 105.99, "Puma", 42)
    controller.add_shoe(4, "ženská", "ružová", 30.25, "Skechers", 38)
    controller.add_shoe(5, "mužská", "modrá", 49.99, "Vans", 45)
    controller.add_shoe(6, "ženská", "čierna", 35.59, "Converse", 40)
    controller.add_shoe(7, "mužská", "zelená", 110.00, "Nike", 44)
    controller.add_shoe(8, "ženská", "dúhová", 49.90, "Balenciaga", 37)
    controller.add_shoe(9, "mužská", "sivá", 78.00, "Puma", 41)
    controller.add_shoe(10, "ženská", "tyrkisová", 149.99, "Adidas", 40)

    # test pravidiel
    controller.add_shoe(10, "men", "yellow", 10.0, "Test", 40)  # duplicitné ID
    controller.add_shoe(11, "men", "yellow", -1.0, "Test", 40)  # cena nizsia ako 0

    controller.show_all_shoes()
    controller.show_shoes_by_size(42)
    controller.show_total_price()

    controller.remove_shoe_by_id(4)
    controller.remove_shoe_by_id(999)

    controller.show_all_shoes()
    controller.show_total_price()

 # spustenie
if __name__ == "__main__":
    main()