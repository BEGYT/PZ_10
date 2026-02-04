magistr = {"Лермонтов", "Достоевский", "Пушкин", "Тютчев"}
domknigi = {"Толстой", "Грибоедов", "Чехов", "Пушкин"}
bukmarket = {"Пушкин", "Достоевский", "Маяковский"}
galereya = {"Чехов", "Тютчев", "Пушкин"}

shops = {
    "Магистр": magistr,
    "ДомКниги": domknigi,
    "БукМаркет": bukmarket,
    "Галерея": galereya
}

author = "Маяковский"
shops_with_author = [shop_name for shop_name, books in shops.items() if author in books]

print("Книги Маяковского есть в следующих магазинах:")
if shops_with_author:
    for shop in shops_with_author:
        print(f"- {shop}")
else:
    print("Ни в одном магазине.")