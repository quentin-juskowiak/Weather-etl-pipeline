# Weather ETL Pipeline

Pipeline de données en Python permettant de collecter, transformer et stocker des données météo.

## Fonctionnement

- Extraction des données depuis une API (Open-Meteo)
- Transformation avec pandas
- Chargement dans un fichier CSV
- Conteneurisation avec Docker

## Technologies

- Python
- pandas
- requests
- Docker

## Exécution

### Sans Docker

```bash
pip install -r requirements.txt
python src/main.py
```

### Avec Docker

```bash
docker build -t weather-etl-pipeline .
docker run --rm -v "${PWD}/data:/app/data" weather-etl-pipeline
```

## Output

Fichier généré :

```text
data/weather_clean.csv
```

## Améliorations possibles

- Ajout d’une base de données
- Automatisation (cron / task scheduler)
- Gestion de plusieurs villes
