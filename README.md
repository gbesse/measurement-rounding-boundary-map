# measurement-rounding-boundary-map

## Français

Comparer l’acceptation avant et après arrondi décimal.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m measurement_rounding_boundary_map examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Comparer l’acceptation avant et après arrondi décimal

### Limites

Analyse locale sur entrées fournies et bornées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Compare acceptance before and after decimal rounding.

Synthetic data; no network access or secret required.

```sh
python -m measurement_rounding_boundary_map examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Compare acceptance before and after decimal rounding

### Limits

Local analysis on bounded supplied inputs.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Comparar aceptación antes y después del redondeo decimal.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m measurement_rounding_boundary_map examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Comparar aceptación antes y después del redondeo decimal

### Límites

Análisis local con entradas proporcionadas y acotadas.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://www.itl.nist.gov/div898/handbook/pmc/pmc.htm
