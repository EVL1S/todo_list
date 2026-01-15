import json

# Hlavní smyčka
def menu_loop():
    global data
    data = load_data()
    while True:
        print("\n1) Nový úkol")
        print("2) Vypsat úkoly")
        print("3) Smazat úkol")
        print("4) Splnit úkol")
        print("q) Konec\n")

        choice = input("Vyber: ").strip().lower()
        print("")

        match choice:
            case "1":
                new_task()
            case "2":
                show_tasks()
            case "3":
                delete_task()
            case "4":
                complete_task()
            case "q":
                print("The End.")
                break
            case _:
                print("Neplatná volba!")

# Načtení dat z JSONu
# Pokud soubor neexistuje, vytvoří se
def load_data(path="data.json"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# Uložení dat do JSONu
def save_data(data, path="data.json"):
    with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

# Označení úkolu jako splněný
# Ošetření chyb pokud uživatel zadá jiný znak než číslo/ příliš vysoké číslo
def complete_task():
    show_tasks()
    try:
        choose = int(input("Vyberte úkol, který chcete označit za splněný:"))
    except ValueError:
        print("Neplatná volba!")
        return
    
    for task in data:
        if task['id'] == choose:
            task['done'] = True
            save_data(data)
            return
    
    print("Úkol s tímto ID neexistuje.")

# Udržování číslování úkolů. Když uživatel smaže úkol, ID zbývajícich úkolu se přepíšou tak aby bylo zachováno postupné číslování
def renumber_ids():
    data.sort(key=lambda t: t["id"])
    for new_id, task in enumerate(data, start=1):
        task["id"] = new_id

# Vytvoření nového úkolu
def new_task():
    text = input("Zadej ukol:")
    save_dec = input(f"Zadal jste \"{text}\", chcete uložit? Y/N ").strip().upper()
    if save_dec in ("Y", "Z"):
        next_id = max((t["id"] for t in data), default=0) + 1

        task = {"id": next_id, "text": text, "done": False}
        data.append(task)

        save_data(data)

# Zobrazení všech úkolů
def show_tasks():
    for task in data:
        box = "[X]" if task['done'] else "[ ]"
        print(f"{task['id']} - {box} {task['text']} ")

# Smazání úkolu + ošetření možných neplaných vstupů uživatele
def delete_task():
    try:
        delete_by_id = int(input("Zadejte id úkolu, který chcete odstranit: "))
    except ValueError:
        print("\nNeplatná volba! Pouze čísla.")
        return

    for task in data:
        if task["id"] == delete_by_id:
            data.remove(task)
            renumber_ids()
            save_data(data)
            return
    print("Úkol s tímto ID neexistuje.")
    

if __name__ == "__main__":
    menu_loop()

