"""
Script de création des dimensions pour le Data Warehouse
Crée les tables de dimension à partir des données nettoyées
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path

# Chemins
processed_dir = "DWH/data/02_proccessed"
dimensions_dir = os.path.join(processed_dir, "dimensions")

# Créer le répertoire dimensions s'il n'existe pas
Path(dimensions_dir).mkdir(parents=True, exist_ok=True)

def load_clean_data(filename):
    """Charger un dataset nettoyé"""
    filepath = os.path.join(processed_dir, filename)
    return pd.read_csv(filepath)

print("=" * 80)
print("CRÉATION DES DIMENSIONS - DATA WAREHOUSE")
print("=" * 80 + "\n")

# ============================================================================
# 1. DIM_AEROPORT (Fusion: airports + countries + regions)
# ============================================================================
print("📍 CRÉATION: dim_aeroport")
print("-" * 80)

try:
    # Charger les données
    df_airports = load_clean_data("airports_clean.csv")
    df_countries = load_clean_data("countries_clean.csv")
    df_regions = load_clean_data("regions_clean.csv")
    
    print(f"   Chargement: airports ({df_airports.shape[0]} lignes)")
    print(f"   Chargement: countries ({df_countries.shape[0]} lignes)")
    print(f"   Chargement: regions ({df_regions.shape[0]} lignes)")
    
    # Renommer les colonnes pour la clarté
    df_airports = df_airports.rename(columns={
        'Airport ID': 'airport_id',
        'Name': 'airport_name',
        'City': 'city',
        'Country': 'country_code',
        'IATA': 'iata_code',
        'ICAO': 'icao_code',
        'Latitude': 'latitude',
        'Longitude': 'longitude',
        'Altitude': 'altitude',
        'Timezone': 'timezone'
    })
    
    df_countries = df_countries.rename(columns={
        'code': 'country_code',
        'name': 'country_name',
        'continent': 'continent'
    })
    
    df_regions = df_regions.rename(columns={
        'code': 'region_code',
        'name': 'region_name'
    })
    
    # Fusion: airports + countries (par country_code)
    dim_aeroport = df_airports.merge(
        df_countries[['country_code', 'country_name', 'continent']],
        on='country_code',
        how='left'
    )
    
    # Fusion: dim_aeroport + regions (si une clé commune existe)
    # Vérifier si 'Country' dans regions correspond à country_code
    if 'Country' in df_regions.columns:
        dim_aeroport = dim_aeroport.merge(
            df_regions[['Country', 'region_code', 'region_name']],
            left_on='country_code',
            right_on='Country',
            how='left'
        )
        dim_aeroport = dim_aeroport.drop(columns=['Country'])
    
    # Sélectionner et réorganiser les colonnes
    dim_aeroport = dim_aeroport[[
        'airport_id', 'airport_name', 'city', 'country_code', 'country_name',
        'continent', 'region_code', 'region_name', 'iata_code', 'icao_code',
        'latitude', 'longitude', 'altitude', 'timezone'
    ]]
    
    # Ajouter une clé primaire
    dim_aeroport.insert(0, 'dim_aeroport_id', range(1, len(dim_aeroport) + 1))
    
    # Sauvegarder
    output_path = os.path.join(dimensions_dir, "dim_aeroport.csv")
    dim_aeroport.to_csv(output_path, index=False)
    
    print(f"   ✓ Dimension créée: {dim_aeroport.shape[0]} lignes × {dim_aeroport.shape[1]} colonnes")
    print(f"   Colonnes: {', '.join(dim_aeroport.columns.tolist()[:5])}...")
    print(f"   ✓ Sauvegardé: {output_path}\n")
    
except Exception as e:
    print(f"   ✗ Erreur: {e}\n")

# ============================================================================
# 2. DIM_AVION (airplanes)
# ============================================================================
print("✈️ CRÉATION: dim_avion")
print("-" * 80)

try:
    df_airplanes = load_clean_data("airplanes_clean.csv")
    print(f"   Chargement: airplanes ({df_airplanes.shape[0]} lignes)")
    
    # Renommer les colonnes
    df_airplanes = df_airplanes.rename(columns={
        'Name': 'aircraft_name',
        'IATA': 'iata_code',
        'ICAO': 'icao_code',
        'Manufacturer': 'manufacturer'
    })
    
    # Créer dim_avion
    dim_avion = df_airplanes.copy()
    
    # Ajouter une clé primaire
    dim_avion.insert(0, 'dim_avion_id', range(1, len(dim_avion) + 1))
    
    # Sauvegarder
    output_path = os.path.join(dimensions_dir, "dim_avion.csv")
    dim_avion.to_csv(output_path, index=False)
    
    print(f"   ✓ Dimension créée: {dim_avion.shape[0]} lignes × {dim_avion.shape[1]} colonnes")
    print(f"   Colonnes: {', '.join(dim_avion.columns.tolist()[:5])}...")
    print(f"   ✓ Sauvegardé: {output_path}\n")
    
except Exception as e:
    print(f"   ✗ Erreur: {e}\n")

# ============================================================================
# 3. DIM_COMPAGNIES (airlines)
# ============================================================================
print("🏢 CRÉATION: dim_compagnies")
print("-" * 80)

try:
    df_airlines = load_clean_data("airlines_clean.csv")
    print(f"   Chargement: airlines ({df_airlines.shape[0]} lignes)")
    
    # Renommer les colonnes
    df_airlines = df_airlines.rename(columns={
        'Airline ID': 'airline_id',
        'Name': 'airline_name',
        'Alias': 'airline_alias',
        'IATA': 'iata_code',
        'ICAO': 'icao_code',
        'Callsign': 'callsign',
        'Country': 'country',
        'Active': 'is_active'
    })
    
    # Créer dim_compagnies
    dim_compagnies = df_airlines.copy()
    
    # Ajouter une clé primaire
    dim_compagnies.insert(0, 'dim_compagnies_id', range(1, len(dim_compagnies) + 1))
    
    # Convertir is_active en booléen
    if 'is_active' in dim_compagnies.columns:
        dim_compagnies['is_active'] = dim_compagnies['is_active'].map({'Y': True, 'N': False})
    
    # Sauvegarder
    output_path = os.path.join(dimensions_dir, "dim_compagnies.csv")
    dim_compagnies.to_csv(output_path, index=False)
    
    print(f"   ✓ Dimension créée: {dim_compagnies.shape[0]} lignes × {dim_compagnies.shape[1]} colonnes")
    print(f"   Colonnes: {', '.join(dim_compagnies.columns.tolist()[:5])}...")
    print(f"   ✓ Sauvegardé: {output_path}\n")
    
except Exception as e:
    print(f"   ✗ Erreur: {e}\n")

# ============================================================================
# 4. DIM_PISTES (runways)
# ============================================================================
print("🛫 CRÉATION: dim_pistes")
print("-" * 80)

try:
    df_runways = load_clean_data("runways_clean.csv")
    print(f"   Chargement: runways ({df_runways.shape[0]} lignes)")
    
    # Renommer les colonnes
    df_runways = df_runways.rename(columns={
        'airport_ident': 'airport_code',
        'length_ft': 'length_feet',
        'width_ft': 'width_feet',
        'surface': 'runway_surface',
        'lighted': 'is_lighted',
        'closed': 'is_closed'
    })
    
    # Créer dim_pistes
    dim_pistes = df_runways.copy()
    
    # Ajouter une clé primaire
    dim_pistes.insert(0, 'dim_pistes_id', range(1, len(dim_pistes) + 1))
    
    # Sauvegarder
    output_path = os.path.join(dimensions_dir, "dim_pistes.csv")
    dim_pistes.to_csv(output_path, index=False)
    
    print(f"   ✓ Dimension créée: {dim_pistes.shape[0]} lignes × {dim_pistes.shape[1]} colonnes")
    print(f"   Colonnes: {', '.join(dim_pistes.columns.tolist()[:5])}...")
    print(f"   ✓ Sauvegardé: {output_path}\n")
    
except Exception as e:
    print(f"   ✗ Erreur: {e}\n")

# ============================================================================
# SYNTHÈSE
# ============================================================================
print("=" * 80)
print("SYNTHÈSE DES DIMENSIONS CRÉÉES")
print("=" * 80 + "\n")

# Vérifier les fichiers créés
dimensions_files = []
if os.path.exists(os.path.join(dimensions_dir, "dim_aeroport.csv")):
    dim_ap = pd.read_csv(os.path.join(dimensions_dir, "dim_aeroport.csv"))
    dimensions_files.append(('dim_aeroport', dim_ap.shape[0], dim_ap.shape[1]))

if os.path.exists(os.path.join(dimensions_dir, "dim_avion.csv")):
    dim_av = pd.read_csv(os.path.join(dimensions_dir, "dim_avion.csv"))
    dimensions_files.append(('dim_avion', dim_av.shape[0], dim_av.shape[1]))

if os.path.exists(os.path.join(dimensions_dir, "dim_compagnies.csv")):
    dim_co = pd.read_csv(os.path.join(dimensions_dir, "dim_compagnies.csv"))
    dimensions_files.append(('dim_compagnies', dim_co.shape[0], dim_co.shape[1]))

if os.path.exists(os.path.join(dimensions_dir, "dim_pistes.csv")):
    dim_pi = pd.read_csv(os.path.join(dimensions_dir, "dim_pistes.csv"))
    dimensions_files.append(('dim_pistes', dim_pi.shape[0], dim_pi.shape[1]))

# Afficher le tableau
summary_data = []
for name, rows, cols in dimensions_files:
    summary_data.append({
        'Dimension': name,
        'Lignes': f"{rows:,}",
        'Colonnes': cols,
        'Localisation': f"{dimensions_dir}/{name}.csv"
    })

if summary_data:
    summary_df = pd.DataFrame(summary_data)
    print(summary_df.to_string(index=False))
    print(f"\n✅ {len(summary_data)} dimensions créées avec succès!")
    print(f"📁 Emplacement: {dimensions_dir}/")
else:
    print("❌ Aucune dimension créée")

print("\n" + "=" * 80)
