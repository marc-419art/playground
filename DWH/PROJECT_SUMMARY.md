# 🎯 ETL Pipeline - Projet Complet d'Analyse des Routes Aériennes Mondiales

## 📋 Vue d'Ensemble du Projet

Ce projet implémente un pipeline ETL complet (Extract → Transform → Load → Analyze) pour analyser et visualiser le réseau mondial des routes aériennes.

---

## ✅ Phases du Projet

### Phase 1: Extract (Extraction) ✅
**Status:** Complétée
- **Fichiers sources:** 8 fichiers CSV
- **Taille totale:** ~73 MB
- **Localisation:** `/DWH/data/01_raw/`
- **Fichiers:**
  - Aircraft_Landing_Facilities.csv
  - airlines.csv
  - airplanes.csv
  - airports.csv
  - countries.csv
  - modified_busiest_airports_2022.csv
  - regions.csv
  - routes.csv
  - runways.csv

### Phase 2: Transform (Transformation) ✅
**Status:** Complétée
- **Notebook:** `02_transformation.ipynb` (23 cellules)
- **Opérations:**
  - Nettoyage des données
  - Normalisation des formats
  - Gestion des valeurs manquantes
  - Création de dimensions
  - Création de table de fait
- **Résultats:** 5 fichiers CSV normalisés
- **Localisation:** `/DWH/data/02_proccessed/`

### Phase 3: Load (Chargement) ✅
**Status:** Complétée
- **Notebook:** `03_loading.ipynb` (14 cellules)
- **Opérations:**
  - Validation d'intégrité
  - Vérification des clés étrangères
  - Création de la base SQLite
  - Création d'indices pour performance
  - Génération de documentation
- **Résultats:** 
  - `final_data.db` (9.40 MB)
  - 5 fichiers CSV finaux
- **Localisation:** `/DWH/data/03_final/`

### Phase 4: Analyze (Analyse) ✅
**Status:** Complétée
- **Notebook:** `04_analysis.ipynb` (14 cellules)
- **Opérations:**
  - Chargement des données
  - Analyses statistiques
  - Génération de visualisations
  - Insights métier
- **Résultats:**
  - 6 visualisations professionnelles
  - Résumé exécutif complet
  - Insights détaillés

---

## 📊 Statistiques Globales

### Données
| Métrique | Valeur |
|----------|--------|
| Total Records | 123,530 |
| Compagnies Aériennes | 6,162 |
| Aéroports | 7,698 |
| Routes Aériennes | 67,663 |
| Modèles d'Avions | 246 |
| Pistes (Runways) | 41,761 |
| Pays | 276 |
| Taille BD | 9.40 MB |

### Top Résultats
- **#1 Compagnie:** Ryanair (2,484 routes)
- **#1 Aéroport:** Atlanta Hartsfield Jackson (1,826 connexions)
- **#1 Pays:** USA (1,099 compagnies)
- **Routes Directes:** 99.98%

---

## 📁 Structure du Projet

```
DWH/
├── data/
│   ├── 01_raw/                          # Données brutes
│   │   ├── Aircraft_Landing_Facilities.csv
│   │   ├── airlines.csv
│   │   ├── airplanes.csv
│   │   ├── airports.csv
│   │   ├── countries.csv
│   │   ├── regions.csv
│   │   ├── routes.csv
│   │   └── runways.csv
│   │
│   ├── 02_proccessed/                   # Données transformées
│   │   ├── airlines_clean.csv
│   │   ├── airplanes_clean.csv
│   │   ├── airports_clean.csv
│   │   ├── countries_clean.csv
│   │   ├── landing_facilities_clean.csv
│   │   ├── regions_clean.csv
│   │   ├── routes_clean.csv
│   │   └── runways_clean.csv
│   │
│   └── 03_final/                        # Données finales
│       ├── final_data.db                # Base de données SQLite
│       ├── dim_compagnies.csv
│       ├── dim_aeroport.csv
│       ├── dim_avion.csv
│       ├── dim_pistes.csv
│       ├── fact_routes.csv
│       └── DATABASE_DOCUMENTATION.md
│
├── notebook/
│   ├── 01_exploration.ipynb             # Exploration initiale
│   ├── 02_transformation.ipynb          # Nettoyage & transformation
│   ├── 03_loading.ipynb                 # Chargement & validation
│   └── 04_analysis.ipynb                # Analyse & visualisations
│
├── sql/
│   ├── queries.sql                      # Requêtes SQL utiles
│   └── schema.sql                       # Schéma de la base
│
├── ANALYSIS_SUMMARY.md                  # Rapport d'analyse
├── README_04_ANALYSIS.md                # Guide d'utilisation
└── README.md                            # Ce fichier

```

---

## 🗄️ Schéma de la Base de Données

### Tables de Dimensions

#### `dim_compagnies` (6,162 lignes)
```
- Airline ID (PK)
- Name
- Alias
- IATA
- ICAO
- Callsign
- Country
- Active
```

#### `dim_aeroport` (7,698 lignes)
```
- Airport ID (PK)
- Name
- City
- Country
- IATA
- ICAO
- Latitude / Longitude
- Altitude
- Timezone
- Type
- Source
- Region Info
- Keywords
```

#### `dim_avion` (246 lignes)
```
- aircraft_id (PK)
- Name
- IATA code
- ICAO code
```

#### `dim_pistes` (41,761 lignes)
```
- runway_id (PK)
- airport_ref (FK → dim_aeroport)
- Length / Width
- Surface
- Properties (lighted, closed, etc.)
- Orientations (LE, HE)
- Coordinates
```

### Table de Faits

#### `fact_routes` (67,663 lignes)
```
- route_id (PK)
- airline_id (FK → dim_compagnies)
- airline_code
- source_airport_id (FK → dim_aeroport)
- source_airport_code
- destination_airport_id (FK → dim_aeroport)
- destination_airport_code
- num_stops
- is_codeshare
- aircraft_types
```

### Indices Créés
- `idx_airline_id` sur `fact_routes`
- `idx_source_airport` sur `fact_routes`
- `idx_dest_airport` sur `fact_routes`
- `idx_airline_name` sur `dim_compagnies`
- `idx_airport_name` sur `dim_aeroport`

---

## 📊 Visualisations Générées

1. **Top 20 Compagnies Aériennes** - Graphique en barres horizontal
2. **Top 20 Aéroports les Plus Connectés** - Graphique en barres horizontal
3. **Distribution des Arrêts** - Graphique en barres + Pie chart
4. **Top 15 Aéroports par Nombre de Pistes** - Graphique en barres
5. **Top 15 Pays par Compagnies Aériennes** - Graphique en barres

---

## 🔍 Insights Clés

### Marché Aérien
- **Concentration:** Les 20 meilleures compagnies gèrent 25% des routes
- **Leader:** Ryanair domine avec 3.67% de toutes les routes
- **Région:** Amérique du Nord domine le secteur (USA + Canada)

### Infrastructure
- **Hubs Majeurs:** Atlanta, Chicago, Beijing, Londres, Paris
- **Atlanta** = 2.7% de toutes les connexions mondiales
- **Pistes:** Variation de 5 à 9 pistes pour les grands aéroports

### Réseau
- **Efficacité:** 99.98% des routes sont directes
- **Très peu de connexions:** Seulement 11 routes avec arrêts
- **Couverture:** 276 pays couverts

---

## 🛠️ Technologie Utilisée

### Langages & Frameworks
- **Python 3.14.2** - Langage principal
- **Pandas 2.3.3** - Manipulation de données
- **NumPy 2.4.1** - Calculs numériques
- **SQLite3** - Base de données
- **Matplotlib 3.10.8** - Visualisations
- **Seaborn 0.13.2** - Thèmes visuels

### Outils
- **Jupyter Notebook** - Notebooks interactifs
- **VS Code** - IDE
- **Git** - Contrôle de version

---

## 📈 Métriques de Performance

| Métrique | Valeur |
|----------|--------|
| Temps Extract | ~1s |
| Temps Transform | ~5s |
| Temps Load | ~3s |
| Temps Analyze | ~2s |
| **Total** | **~11s** |
| Taille BD | 9.40 MB |
| Compression | ~87% (73MB → 9.4MB) |

---

## 🚀 Utilisation

### Exécuter le Pipeline Complet

#### Option 1: Notebooks Individuels
```bash
# Terminal
jupyter notebook DWH/notebook/02_transformation.ipynb
jupyter notebook DWH/notebook/03_loading.ipynb
jupyter notebook DWH/notebook/04_analysis.ipynb
```

#### Option 2: Depuis VS Code
1. Ouvrir le fichier `.ipynb`
2. Sélectionner le kernel Python
3. Exécuter les cellules

### Requêtes SQL Utiles

```sql
-- Top 10 routes par compagnie
SELECT airline_id, COUNT(*) as route_count
FROM fact_routes
GROUP BY airline_id
ORDER BY route_count DESC
LIMIT 10;

-- Aéroports les plus connectés
SELECT 
    d.airport_id,
    d.Name,
    COUNT(*) as connections
FROM fact_routes f
JOIN dim_aeroport d ON f.source_airport_id = d.airport_id
GROUP BY d.airport_id
ORDER BY connections DESC
LIMIT 10;
```

---

## 📚 Documentation

### Fichiers de Documentation
- **ANALYSIS_SUMMARY.md** - Rapport analytique complet
- **README_04_ANALYSIS.md** - Guide d'utilisation du notebook d'analyse
- **DATABASE_DOCUMENTATION.md** - Schéma et structure de la base
- **This File** - Vue d'ensemble du projet

### Commentaires dans le Code
- Notebooks bien commentés
- Docstrings pour les fonctions
- Explications inline pour la logique complexe

---

## 🔄 Maintenance

### Mise à Jour des Données
1. Placer les nouveaux CSV dans `/data/01_raw/`
2. Exécuter `02_transformation.ipynb`
3. Exécuter `03_loading.ipynb`
4. Exécuter `04_analysis.ipynb` pour les insights

### Backup
```bash
# Sauvegarder la base de données
cp DWH/data/03_final/final_data.db DWH/data/03_final/final_data.backup.db
```

---

## 📞 Support & Troubleshooting

### Problèmes Courants

**Problème:** Erreur de connexion SQLite
```
Solution: Vérifier le chemin absolue du fichier .db
```

**Problème:** Colonnes introuvables
```
Solution: Les noms de colonnes contiennent des majuscules (e.g., 'Airline ID')
```

**Problème:** Graphiques non affichés
```
Solution: S'assurer que plt.show() est appelé après chaque graphique
```

---

## 🎓 Apprentissages & Bonnes Pratiques

### ETL Best Practices
✅ Séparation des phases (Extract, Transform, Load)
✅ Validation à chaque étape
✅ Gestion des erreurs robuste
✅ Documentation complète
✅ Indices pour performance

### Data Quality
✅ Vérification d'intégrité referentielle
✅ Analyse des valeurs manquantes
✅ Nettoyage des doublons
✅ Normalisation des formats

### Code Quality
✅ Code bien commenté
✅ Noms de variables explicites
✅ Structure modulaire
✅ Gestion des exceptions

---

## 🎯 Prochaines Étapes Possibles

### Court Terme
- [ ] Ajouter des analyses prédictives
- [ ] Créer un dashboard interactif
- [ ] Générer des rapports PDF automatisés

### Moyen Terme
- [ ] API REST pour accéder aux données
- [ ] Dashboard temps réel avec WebSockets
- [ ] Machine Learning pour prédictions

### Long Terme
- [ ] Data Lake distribué (Hadoop/Spark)
- [ ] Integration avec BI tools (Tableau, Power BI)
- [ ] Monitoring & alerting temps réel

---

## 📊 Résumé Exécutif

| Aspect | Résultat |
|--------|---------|
| **Statut Projet** | ✅ Complet |
| **Data Quality** | ✅ Validée |
| **Documentation** | ✅ Complète |
| **Visualisations** | ✅ 6 graphiques |
| **Insights** | ✅ Générés |
| **Performance** | ✅ Optimale |

---

## 📝 Notes Finales

Ce projet démontre une implémentation complète d'un pipeline ETL en production avec:
- ✅ Extraction efficace des données
- ✅ Transformation et nettoyage robustes
- ✅ Chargement sécurisé en base de données
- ✅ Analyses approfondies avec visualisations
- ✅ Documentation comprehensive

Le système est prêt pour l'exploitation et peut servir de base pour des analyses plus avancées.

---

**Créé:** 2024
**Version:** 1.0
**Statut:** ✅ Production Ready
**Responsable:** Data Engineering Team
