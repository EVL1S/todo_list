## README.txt

**Název**
TODO list (CLI) – ukládání úkolů do JSON

---

### Co to je

Jednoduchá konzolová aplikace pro správu úkolů (TODO). Umožňuje:

* přidat nový úkol
* vypsat všechny úkoly
* smazat úkol podle ID
* označit úkol jako splněný

Data se ukládají do souboru `data.json`, takže po vypnutí programu zůstanou zachovaná.

---

### Jak spustit

1. Otevři terminál ve složce s projektem
2. Spusť:
* `python main.py`

(Program si `data.json` vytvoří sám při prvním uložení.)

---

### Ovládání (menu)

* `1` = Nový úkol
* `2` = Vypsat úkoly
* `3` = Smazat úkol
* `4` = Splnit úkol
* `q` = Konec

---

### Formát dat (data.json)

`data.json` obsahuje seznam úkolů (list). Každý úkol je objekt se třemi klíči:

* `id` (int) – pořadové číslo úkolu
* `text` (str) – text úkolu
* `done` (bool) – stav splněno / nesplněno

Příklad:

```json
[
  { "id": 1, "text": "Koupit mléko", "done": false },
  { "id": 2, "text": "Uklidit byt", "done": true }
]
```

---

### Jak aplikace funguje (stručně)

* `load_data()` načte `data.json`
  * pokud soubor neexistuje nebo je rozbitý JSON → vrátí prázdný seznam `[]`
* `save_data()` uloží aktuální seznam úkolů do `data.json`
* nový úkol dostane `id` jako `max(id) + 1`
* po smazání úkolu se ID znovu přečíslují (`renumber_ids()`)

---

### Omezení / poznámky

* „Splnit úkol“ nastaví `done = True` (nejde přepnout zpět na nesplněno)
* výpis úkolů nefiltruje hotové/nehotové, vždy ukáže všechno
* potvrzení uložení nového úkolu bere `Y` nebo `Z` jako „ano“

---

### Možné rozšíření (další verze)

* přepínání splněno/nesplněno (toggle)
* validace prázdného textu úkolu
* filtry (jen hotové / jen nehotové)
* editace textu úkolu
* vyhledávání podle klíčového slova
