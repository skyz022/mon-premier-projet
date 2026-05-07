# Calculatrice Python

Un petit projet de calculatrice en Python pour pratiquer les tests unitaires.

## Fonctionalités

- Addition
- Soustraction
- Multiplication
- Division

## Installation

```bash
pip install pytest
```

## Utilisation

```python
from calculatrice import additionner, soustraire, multiplier, diviser

print(additionner(3, 5))   # 8
print(soustraire(10, 4))   # 6
print(multiplier(3, 7))    # 21
print(diviser(15, 3))      # 5.0
```

## Lancer les tests

```bash
pytest test_calculatrice.py
```
