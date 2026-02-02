# 📊 Documentation - Base de Données final_data.db

**Date:** 15 janvier 2026  
**Fichier:** `final_data.db`  
**Taille:** 9.40 MB  
**Format:** SQLite 3  
**Localisation:** `DWH/data/03_final/`

---

## 📋 Vue d'Ensemble

La base de données `final_data.db` est un entrepôt de données (Data Warehouse) consolidé contenant les dimensions et la table de fait pour le système de gestion des routes aériennes.

**Structure:** Schema en étoile (Star Schema)
- 4 tables de dimension
- 1 table de fait
- 5 indices pour optimiser les performances

---

## 🗂️ Schéma de la Base de Données

### Diagramme Entité-Relation

```
                    dim_compagnies
                     (6,162 rows)
                          │
                   airline_id ↓
                    ┌────────────────┐
      ┌─────────────▶│  fact_routes   │◀─────────────┐
      │              │ (67,663 routes)│              │
      │              └────────────────┘              │
      │                     ▲                        │
      │                     │                        │
      │    source_airport_id│destination_airport_id│
      │                     │                        │
      │              dim_aeroport                    │
      │              (7,698 airports)                │
      │                                              │
      └──────────────────────────────────────────────┘

dim_avion          dim_pistes
(246 types)        (41,761 runways)
```

---

## 📑 Description des Tables

### 1. **dim_compagnies** (Dimensions - Compagnies Aériennes)

**Nombre de lignes:** 6,162  
**Nombre de colonnes:** 8

| Colonne | Type | Description |
|---------|------|-------------|
| Airline_ID | INTEGER | Identifiant unique de la compagnie |
| Name | TEXT | Nom complet de la compagnie aérienne |
| Alias | TEXT | Alias ou surnom de la compagnie |
| IATA | TEXT | Code IATA (2 lettres) |
| ICAO | TEXT | Code ICAO (4 caractères) |
| Callsign | TEXT | Indicatif radio |
| Country | TEXT | Pays d'origine |
| Active | TEXT | Statut (Y/N) |

**Index:** idx_airline_name (Name)

**Exemple de données:**
```
Airline_ID: 1
Name: Ariana Afghan Airlines
IATA: FG
ICAO: AFG
Country: Afghanistan
Active: Y
```

---

### 2. **dim_aeroport** (Dimensions - Aéroports)

**Nombre de lignes:** 7,698  
**Nombre de colonnes:** 20

| Colonne | Type | Description |
|---------|------|-------------|
| Airport_ID | INTEGER | Identifiant unique |
| Name | TEXT | Nom de l'aéroport |
| City | TEXT | Ville |
| Country | TEXT | Pays |
| IATA | TEXT | Code IATA (3 lettres) |
| ICAO | TEXT | Code ICAO (4 caractères) |
| Latitude | REAL | Latitude géographique |
| Longitude | REAL | Longitude géographique |
| Altitude | INTEGER | Altitude en pieds |
| Timezone | REAL | Fuseau horaire (UTC offset) |
| DST | TEXT | Heure d'été (E/A/S/O/Z/N) |
| Tz_database_time_zone | TEXT | Zone de temps (base de données) |
| Type | TEXT | Type d'aéroport |
| Source | TEXT | Source des données |
| id | TEXT | Identifiant alternatif |
| region_code | TEXT | Code de région |
| region_name | TEXT | Nom de région |
| continent | TEXT | Continent |
| wikipedia_link | TEXT | Lien Wikipedia |
| keywords | TEXT | Mots-clés |

**Index:** idx_airport_name (Name)

**Exemple de données:**
```
Airport_ID: 1
Name: Goia Beani Airport
City: Goiane
Country: Afghanistan
IATA: GOJ
Altitude: 1923
Latitude: 34.53
Longitude: 69.20
```

---

### 3. **dim_avion** (Dimensions - Types d'Avions)

**Nombre de lignes:** 246  
**Nombre de colonnes:** 4

| Colonne | Type | Description |
|---------|------|-------------|
| aircraft_id | INTEGER | Identifiant unique |
| Name | TEXT | Nom du modèle d'avion |
| IATA_code | TEXT | Code IATA (3 caractères) |
| ICAO_code | TEXT | Code ICAO (4 caractères) |

**Exemple de données:**
```
aircraft_id: 1
Name: Airbus 300
IATA_code: A30
ICAO_code: A300
```

---

### 4. **dim_pistes** (Dimensions - Pistes d'Atterrissage)

**Nombre de lignes:** 41,761  
**Nombre de colonnes:** 21

| Colonne | Type | Description |
|---------|------|-------------|
| runway_id | INTEGER | Identifiant unique |
| id | TEXT | ID alternatif |
| airport_ref | INTEGER | Référence aéroport |
| airport_ident | TEXT | Identifiant aéroport |
| length_ft | INTEGER | Longueur en pieds |
| width_ft | INTEGER | Largeur en pieds |
| surface | TEXT | Type de surface (asphalt, concrete, etc.) |
| lighted | TEXT | Éclairage (Y/N) |
| closed | TEXT | Fermée (Y/N) |
| le_ident | TEXT | ID extrémité basse |
| le_latitude_deg | REAL | Latitude extrémité basse |
| le_longitude_deg | REAL | Longitude extrémité basse |
| le_elevation_ft | INTEGER | Élévation extrémité basse |
| le_heading_degT | INTEGER | Cap extrémité basse |
| le_displaced_threshold_ft | INTEGER | Seuil décalé extrémité basse |
| he_ident | TEXT | ID extrémité haute |
| he_latitude_deg | REAL | Latitude extrémité haute |
| he_longitude_deg | REAL | Longitude extrémité haute |
| he_elevation_ft | INTEGER | Élévation extrémité haute |
| he_heading_degT | INTEGER | Cap extrémité haute |
| he_displaced_threshold_ft | INTEGER | Seuil décalé extrémité haute |

**Exemple de données:**
```
runway_id: 1
airport_ident: GOAT
length_ft: 11004
width_ft: 197
surface: Asphalt
lighted: Y
```

---

### 5. **fact_routes** (Table de Fait - Routes Aériennes)

**Nombre de lignes:** 67,663  
**Nombre de colonnes:** 10

| Colonne | Type | Description |
|---------|------|-------------|
| route_id | INTEGER | Identifiant unique de la route |
| airline_id | INTEGER | Clé étrangère vers dim_compagnies |
| airline_code | TEXT | Code IATA de la compagnie |
| source_airport_id | INTEGER | Clé étrangère vers dim_aeroport (départ) |
| source_airport_code | TEXT | Code IATA aéroport source |
| destination_airport_id | INTEGER | Clé étrangère vers dim_aeroport (arrivée) |
| destination_airport_code | TEXT | Code IATA aéroport destination |
| num_stops | INTEGER | Nombre d'arrêts intermédiaires |
| is_codeshare | TEXT | Y si partage de code, N sinon |
| aircraft_types | TEXT | Types d'avions autorisés |

**Indices:** 
- idx_airline_id (airline_id)
- idx_source_airport (source_airport_id)
- idx_dest_airport (destination_airport_id)

**Exemple de données:**
```
route_id: 1
airline_id: 123
airline_code: AF
source_airport_code: CDG
destination_airport_code: LHR
num_stops: 0
is_codeshare: N
```

---

## 📊 Statistiques Globales

| Métrique | Valeur |
|----------|--------|
| **Total d'enregistrements** | 123,530 |
| **Compagnies aériennes** | 6,162 |
| **Aéroports** | 7,698 |
| **Types d'avions** | 246 |
| **Pistes d'atterrissage** | 41,761 |
| **Routes aériennes** | 67,663 |
| **Taille de la base** | 9.40 MB |
| **Nombre d'indices** | 5 |

---

## 🔗 Relations entre les Tables

### fact_routes → dim_compagnies
- **Clé étrangère:** `airline_id`
- **Relation:** Chaque route est opérée par une compagnie

### fact_routes → dim_aeroport (Source)
- **Clé étrangère:** `source_airport_id`
- **Relation:** Point de départ de chaque route

### fact_routes → dim_aeroport (Destination)
- **Clé étrangère:** `destination_airport_id`
- **Relation:** Point d'arrivée de chaque route

---

## 💡 Exemples de Requêtes SQL

### 1. Top 5 Compagnies avec le Plus de Routes

```sql
SELECT 
    c.Name,
    COUNT(*) as num_routes
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
GROUP BY f.airline_id
ORDER BY num_routes DESC
LIMIT 5
```

### 2. Aéroports les Plus Connectés (Routes Sortantes)

```sql
SELECT 
    a.Name,
    a.City,
    COUNT(*) as num_routes
FROM fact_routes f
JOIN dim_aeroport a ON f.source_airport_id = a.Airport_ID
GROUP BY f.source_airport_id
ORDER BY num_routes DESC
LIMIT 10
```

### 3. Routes par Nombre d'Arrêts

```sql
SELECT 
    num_stops as 'Nombre d''arrêts',
    COUNT(*) as 'Nombre de routes'
FROM fact_routes
GROUP BY num_stops
ORDER BY num_stops
```

### 4. Compagnies avec Routes sans Arrêts

```sql
SELECT 
    c.Name,
    COUNT(*) as 'Routes directes'
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
WHERE f.num_stops = 0
GROUP BY f.airline_id
ORDER BY COUNT(*) DESC
LIMIT 10
```

### 5. Routes Partageant le Code

```sql
SELECT 
    COUNT(*) as 'Routes en partage de code',
    COUNT(DISTINCT airline_id) as 'Compagnies',
    COUNT(DISTINCT source_airport_id) as 'Aéroports source',
    COUNT(DISTINCT destination_airport_id) as 'Aéroports destination'
FROM fact_routes
WHERE is_codeshare = 'Y'
```

### 6. Statistiques Globales par Pays

```sql
SELECT 
    a.Country,
    COUNT(DISTINCT a.Airport_ID) as 'Aéroports',
    COUNT(*) as 'Routes'
FROM fact_routes f
JOIN dim_aeroport a ON f.source_airport_id = a.Airport_ID
GROUP BY a.Country
ORDER BY COUNT(*) DESC
LIMIT 15
```

---

## 🔍 Indices (Performance)

Les indices suivants ont été créés pour optimiser les requêtes :

| Index | Table | Colonne | Utilité |
|-------|-------|---------|---------|
| **idx_airline_id** | fact_routes | airline_id | Jointures rapides avec dim_compagnies |
| **idx_source_airport** | fact_routes | source_airport_id | Recherche d'aéroports de départ |
| **idx_dest_airport** | fact_routes | destination_airport_id | Recherche d'aéroports d'arrivée |
| **idx_airline_name** | dim_compagnies | Name | Recherche par nom de compagnie |
| **idx_airport_name** | dim_aeroport | Name | Recherche par nom d'aéroport |

---

## 🛠️ Accès à la Base de Données

### Python (pandas + sqlite3)
```python
import pandas as pd
import sqlite3

conn = sqlite3.connect('final_data.db')

# Lire une table
df_routes = pd.read_sql_query("SELECT * FROM fact_routes LIMIT 10", conn)

# Exécuter une requête
result = pd.read_sql_query("""
    SELECT c.Name, COUNT(*) as num_routes
    FROM fact_routes f
    JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
    GROUP BY f.airline_id
    ORDER BY num_routes DESC
    LIMIT 5
""", conn)

conn.close()
```

### Command Line
```bash
sqlite3 final_data.db
sqlite> .tables
sqlite> SELECT * FROM dim_compagnies LIMIT 5;
sqlite> .schema fact_routes
```

---

## 📝 Notes Techniques

- **Format:** SQLite 3 (compatible avec la plupart des outils)
- **Encodage:** UTF-8
- **Intégrité référentielle:** Conservée via les relations décrites ci-dessus
- **Validité des données:** Contrôlée lors de la phase Loading

---

## 🎯 Cas d'Usage

Cette base de données peut être utilisée pour :

1. **Analyse des réseaux aériens** - Identifier les principales routes et connexions
2. **Étude des compagnies aériennes** - Analysez la couverture de réseau par compagnie
3. **Planification d'aéroports** - Comprendre le trafic et la connectivité
4. **Études géographiques** - Analyse de la connectivité par région/pays
5. **Business Intelligence** - Rapports et dashboards sur les routes aériennes
6. **Data Mining** - Identification de patterns et tendances

---

## ✅ Statut

- ✓ Base de données créée
- ✓ Tables validées
- ✓ Indices créés
- ✓ Intégrité référentielle vérifiée
- ✓ Prête pour la mise en production

---

**Dernier mise à jour:** 15 janvier 2026  
**Pipeline ETL:** Complet ✅
