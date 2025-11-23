# TP 4 – Data Warehouse Moderne avec DuckDB

## Objectif Pédagogique
Ce projet a pour but de mettre en œuvre un Data Warehouse moderne en local en utilisant **DuckDB**. 
Les objectifs principaux sont :
- Utiliser un moteur SQL orienté colonnes (OLAP) performant et léger.
- Charger et manipuler des données (CSV/Parquet).
- Réaliser des analyses avancées (agrégations, fenêtrage).
- Créer des vues matérialisées pour optimiser les requêtes récurrentes.

## I - Préparation des Sources
Le dataset utilisé est une version réduite des données **NYC Taxi** (10 000 lignes).
Le fichier source est situé dans `data/nyc_taxi_sample_10000.csv`.

## II - Partie A : DuckDB (Architecture et Analyse)

### 1. Installation et Configuration
L'environnement utilise Python avec la librairie `duckdb`. 
Les dépendances sont installées via `pip install -r requirements.txt`.

### 2. Création de la Table
Les données sont chargées directement depuis le fichier CSV dans une table DuckDB en mémoire.
```sql
CREATE TABLE taxi AS SELECT * FROM read_csv_auto('data/nyc_taxi_sample_10000.csv');
```

### 3. Requêtes Analytiques

#### Top Distances
Nous avons extrait les 10 trajets les plus longs. Cela permet d'identifier les courses atypiques ou les erreurs de données.

#### Distance Moyenne par Type de Paiement
Cette analyse permet de voir si le mode de paiement est corrélé avec la distance du trajet.

![Distance Moyenne par Paiement](plots/avg_distance_payment.png)

#### Fenêtrage : Moyenne Mobile
Une moyenne mobile sur 10 lignes a été calculée pour lisser les variations du montant des courses (`total_amount`) et observer les tendances locales.

#### Agrégations Journalières
Nous avons agrégé les données par jour pour obtenir le nombre total de trajets et le montant moyen des courses quotidiennement.

**Nombre de Trajets par Jour :**
![Trajets par Jour](plots/daily_trips.png)

**Montant Moyen par Jour :**
![Montant Moyen par Jour](plots/daily_avg_fare.png)

### 4. Vue Matérialisée
Une "vue matérialisée" (simulée ici par une table `daily_summary_mv`) a été créée pour stocker les résultats des agrégations journalières. Cela évite de recalculer ces métriques coûteuses à chaque consultation.

```sql
CREATE TABLE daily_summary_mv AS 
SELECT 
    CAST(lpep_pickup_datetime AS DATE) as day,
    COUNT(*) as trip_count,
    AVG(total_amount) as avg_amount
FROM taxi
GROUP BY day;
```

## III - Livrables
- **Code Source** : `scripts/analysis.py` contenant toute la logique DuckDB.
- **Notebook** : `analysis_notebook.ipynb` pour une exécution interactive.
- **Rapport** : Ce fichier `README.md` détaillant la démarche et les résultats.

---
*Généré par l'assistant IA.*
