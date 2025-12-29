from library import Library

lib = Library()


books = [
    ("Algèbre Linéaire", "Ahmed", "Mathématiques"),
    ("Géométrie dans l'espace", "Fatima", "Mathématiques"),
    ("Physique Fondamentale", "Sara", "Sciences"),
    ("Chimie Générale", "Mohamed", "Sciences"),
    ("Biologie", "Jamila", "Sciences"),
    ("Astronomie et Espace", "Mona", "Sciences"),
    ("Histoire de l'Algérie", "Abdelkader", "Histoire"),
    ("Histoire du Monde", "Youssef", "Histoire"),
    ("Mathématiques Avancées", "Ali", "Mathématiques"),
    ("Sciences de la Nature", "Leila", "Sciences")
]

for title, author, category in books:
    lib.add_book(title, author, category)


users = ["Ahmed", "Fatima", "Mohamed", "Sara", "Youssef", "Leila", "Ali", "Jamila", "Mona", "Abdelkader"]

for user in users:
    lib.add_user(user)


lib.borrow_book("Algèbre Linéaire", "Ahmed")
lib.borrow_book("Histoire de l'Algérie", "Fatima")
lib.borrow_book("Physique Fondamentale", "Mohamed")
lib.borrow_book("Mathématiques Avancées", "Sara")
lib.borrow_book("Biologie", "Youssef")


lib.show_status()


lib.return_book("Algèbre Linéaire", "Ahmed")
lib.return_book("Biologie", "Youssef")


lib.show_status()
