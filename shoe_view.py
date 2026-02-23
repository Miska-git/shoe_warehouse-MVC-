class ShoeView:
    def negativna_cena(self):
        print("\nPOZOR CHYBA: Cena je nižšia ako 0!")

    def show_message(self, message):
        print(message)

    def topanka_pridana(self):
        print("OK: Topánka bola pridaná.")

    def topanka_odstranena(self):
        print("OK: Topánka bola odstránená.")

    def neexistujuce_id(self):
        print("POZOR CHYBA: Topánka s týmto ID neexistuje.")

    def unikatne_id(self):
        print("POZOR CHYBA: shoe_id musí byť unikátne!")

    def zobraz_vsetky_shoes(self, shoes, nadpis):

        print(f"\n*** {nadpis} *** ")

        if not shoes:
            print("Žiadne topánky na zobrazenie.")
            return

        for s in shoes:
            print(
                f"ID: {s.shoe_id} | "
                f"Pohlavie: {s.gender_type} | "
                f"Farba: {s.color} | "
                f"Značka: {s.brand} | "
                f"Veľkosť: {s.size} | "
                f"Cena: {s.price} €"
            )

    def zobraz_celkovu_cenu(self, total):
        print(f"\nCelková cena topánok: {total} €")