# Simulacija modularnih vozila

2D simulacija fizike, konstrukcije i kretanja modularnih vozila sa pokretnom grafikom.
Vozilo se sastoji od kvadratnih blokova i točkova (krutih tela) povezanih elastičnim vezama, a kreće se po terenu pomoću motora i trenja.

Fizički model, numerička integracija i detekcija sudara implementirani su samostalno, bez gotovog physics engine-a.

## Istraživačka pitanja

1. Kako krutost i prigušenje elastičnih veza utiču na deformaciju i oscilovanje konstrukcije?
2. Kako numerička metoda i vremenski korak utiču na tačnost, stabilnost i promenu mehaničke energije?

## Mogućnosti

- translaciono i rotaciono kretanje krutih tela
- opruge sa viskoznim prigušenjem
- pogon točkova momentom sile
- sudari sa terenom i između modula, uz restituciju i Kulonovo trenje
- integratori: eksplicitni Ojler, simplektički Ojler i RK4
- promena parametara tokom rada
- numerička evaluacija sa tabelama i grafikonima

## Pokretanje

Potreban je Python 3.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install numpy pygame matplotlib
python main.py
```

Ako pygame prijavi `font module not available`:

```bash
pip uninstall pygame
pip install pygame-ce
```

## Komande

| Taster | Akcija |
| --- | --- |
| `Space` | pokretanje i pauza |
| `R` | reset |
| `A` / `D` | vožnja levo / desno |
| `↑` / `↓` | izbor parametra |
| `←` / `→` | promena vrednosti |

Podesivi parametri: masa blokova i točkova, krutost i prigušenje veza, trenje, moment motora i vremenski korak.

## Struktura projekta

```
├── main.py            glavna petlja i sklapanje vozila
├── params.py          podesivi parametri
├── environment/       teren
├── physics/           kruta tela, sile, opruge, integratori, kontakti i sudari
├── vehicle/           vozilo i motor
├── rendering/         iscrtavanje i kamera
├── ui/                tastatura i kontrole simulacije
└── evaluation/        testovi numeričke evaluacije
```

## Evaluacija

| Test | Šta se poredi |
| --- | --- |
| Slobodan pad | položaj i brzina sa analitičkim rešenjem |
| Idealna opruga | period, amplituda i ukupna energija |
| Sudar sa podlogom | normalna brzina pre i posle sudara, prodiranje |

Testovi se pokreću iz korena projekta, na primer:

```bash
PYTHONPATH=. python evaluation/test_crash.py
```

Rezultati (CSV tabele i PNG grafikoni) čuvaju se u folderu `results/`, u posebnom podfolderu za svaki test.

## Autor

Bogdan Marković, SV3/2025
Asistent: Dejan Lisica
Fakultet tehničkih nauka, Novi Sad
Predmet: Numerički algoritmi i numerički softver
