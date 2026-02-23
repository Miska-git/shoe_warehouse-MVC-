class ShoeModel:
    def __init__(self):
        self._shoes = []

    def add(self, shoe):
        self._shoes.append(shoe)

    def get_all(self):
        return list(self._shoes)

    def find_by_id(self, shoe_id):
        for s in self._shoes:
            if s.shoe_id == shoe_id:
                return s
        return None

    def remove_by_id(self, shoe_id):
        for i, s in enumerate(self._shoes):
            if s.shoe_id == shoe_id:
                del self._shoes[i]
                return True
        return False

    def find_by_size(self, size):
        result = []
        for s in self._shoes:
            if s.size == size:
                result.append(s)
        return result