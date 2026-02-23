from shoe import Shoe

class ShoeController:
    def __init__(self, model, view):
        self._model = model
        self._view = view

    # 1. Pridať topánky
    def add_shoe(self, shoe_id, gender_type, color, price, brand, size):

        if price < 0:
            self._view.negativna_cena()
            return

        if self._model.find_by_id(shoe_id) is not None:
            self._view.unikatne_id()
            return

        shoe = Shoe(shoe_id, gender_type, color, price, brand, size)
        self._model.add(shoe)
        self._view.topanka_pridana()

    # 2. Odstrániť topánky podľa ID
    def remove_shoe_by_id(self, shoe_id):
        if self._model.remove_by_id(shoe_id):
            self._view.topanka_odstranena()
        else:
            self._view.neexistujuce_id()

    # 3. Zobraziť všetky topánky
    def show_all_shoes(self):
        shoes = self._model.get_all()
        self._view.zobraz_vsetky_shoes(shoes, "Všetky topánky" )

    # 4. Zobraziť topánky pre nejakú veľkosť
    def show_shoes_by_size(self, size):
        shoes = self._model.find_by_size(size)
        self._view.zobraz_vsetky_shoes(shoes, f"Topánky pre veľkosť {size}")

    # 5. Zobraziť celkovú cenu topánok
    def show_total_price(self):
        total = 0
        for s in self._model.get_all():
            total += s.price
        self._view.zobraz_celkovu_cenu(total)