📊 RÉSUMÉ - BASE DE DONNÉES ENTREPÔT DE DONNÉES
================================================

FICHIER: final_data.db
TAILLE: 9.40 MB
FORMAT: SQLite 3
LOCALISATION: DWH/data/03_final/

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📑 TABLES (5 tables)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1️⃣  dim_compagnies
   • 6,162 lignes (Compagnies aériennes)
   • 8 colonnes: Airline_ID, Name, IATA, ICAO, etc.
   • Index: idx_airline_name

2️⃣  dim_aeroport
   • 7,698 lignes (Aéroports mondiaux)
   • 20 colonnes: Airport_ID, Name, City, Country, Lat, Lon, etc.
   • Index: idx_airport_name

3️⃣  dim_avion
   • 246 lignes (Types d'avions)
   • 4 colonnes: aircraft_id, Name, IATA_code, ICAO_code

4️⃣  dim_pistes
   • 41,761 lignes (Pistes d'atterrissage)
   • 21 colonnes: runway_id, airport_ident, length_ft, surface, etc.

5️⃣  fact_routes
   • 67,663 lignes (Routes aériennes avec références aux dimensions)
   • 10 colonnes: route_id, airline_id, source_airport_id, destination_airport_id, num_stops, etc.
   • Indices: idx_airline_id, idx_source_airport, idx_dest_airport

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 SCHÉMA EN ÉTOILE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

                dim_compagnies
                    ↓
            fact_routes ← → dim_aeroport
                    ↑
            dim_avion, dim_pistes

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 STATISTIQUES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Total enregistrements:     123,530
Compagnies aériennes:       6,162
Aéroports:                  7,698
Types d'avions:               246
Pistes d'atterrissage:     41,761
Routes aériennes:          67,663

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔗 RELATIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

fact_routes.airline_id → dim_compagnies.Airline_ID
fact_routes.source_airport_id → dim_aeroport.Airport_ID
fact_routes.destination_airport_id → dim_aeroport.Airport_ID

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔍 INDICES (Performance)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ idx_airline_id (fact_routes.airline_id)
✓ idx_source_airport (fact_routes.source_airport_id)
✓ idx_dest_airport (fact_routes.destination_airport_id)
✓ idx_airline_name (dim_compagnies.Name)
✓ idx_airport_name (dim_aeroport.Name)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ STATUT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ Base de données créée
✓ Tables validées
✓ Indices créés
✓ Intégrité référentielle vérifiée
✓ Prête pour la mise en production

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📂 FICHIERS DANS 03_final/
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

final_data.db                  9.4 MB (Base de données SQLite)
dim_compagnies.csv           304 KB (Compagnies aériennes)
dim_aeroport.csv             1.6 MB (Aéroports)
dim_avion.csv                7.6 KB (Types d'avions)
dim_pistes.csv               3.1 MB (Pistes)
fact_routes.csv              3.1 MB (Routes)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🎯 UTILISATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Python:
  import sqlite3
  conn = sqlite3.connect('final_data.db')
  # Utilisez pd.read_sql() pour interroger

SQL:
  SELECT * FROM fact_routes LIMIT 10;
  SELECT * FROM dim_compagnies WHERE Country = 'France';

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Pipeline ETL: COMPLET ✅
Date: 15 janvier 2026
