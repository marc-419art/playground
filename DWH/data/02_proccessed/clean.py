import pandas as pd 
import numpy as np
import os
from pathlib import Path

# Chemins relatifs
raw_dir = "DWH/data/01_raw"
processed_dir = "DWH/data/02_proccessed"

# Créer le répertoire processed s'il n'existe pas
Path(processed_dir).mkdir(parents=True, exist_ok=True)

def load_dataset(filename):
    """Charger un dataset CSV"""
    filepath = os.path.join(raw_dir, filename)
    return pd.read_csv(filepath)

def clean_airlines():
    """Nettoyer le dataset des compagnies aériennes"""
    df = load_dataset("airlines.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons basés sur l'ID
    df = df.drop_duplicates(subset=['Airline ID'], keep='first')
    
    # Supprimer les lignes avec des colonnes essentielles manquantes
    df = df.dropna(subset=['Airline ID', 'Name'])
    
    # Nettoyer les espaces
    df = df.apply(lambda x: x.str.strip() if x.dtype == 'object' else x)
    
    return df

def clean_airports():
    """Nettoyer le dataset des aéroports"""
    df = load_dataset("airports.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons
    df = df.drop_duplicates(subset=['Airport ID'], keep='first')
    
    # Supprimer les lignes avec ID manquant
    df = df.dropna(subset=['Airport ID'])
    
    # Nettoyer les espaces
    df = df.apply(lambda x: x.str.strip() if x.dtype == 'object' else x)
    
    return df

def clean_countries():
    """Nettoyer le dataset des pays"""
    df = load_dataset("countries.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons
    df = df.drop_duplicates(subset=['code'], keep='first')
    
    # Supprimer les lignes avec code manquant
    df = df.dropna(subset=['code'])
    
    # Nettoyer les espaces
    df = df.apply(lambda x: x.str.strip() if x.dtype == 'object' else x)
    
    return df

def clean_routes():
    """Nettoyer le dataset des routes"""
    df = load_dataset("routes.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons
    df = df.drop_duplicates(keep='first')
    
    # Supprimer les lignes avec colonnes essentielles manquantes
    df = df.dropna(subset=['Airline', 'Source airport', 'Destination airport'])
    
    return df

def clean_runways():
    """Nettoyer le dataset des pistes"""
    df = load_dataset("runways.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons
    df = df.drop_duplicates(keep='first')
    
    # Supprimer les lignes avec ID manquant
    df = df.dropna(subset=['airport_ident'])
    
    return df

def clean_airplanes():
    """Nettoyer le dataset des avions"""
    df = load_dataset("airplanes.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons
    df = df.drop_duplicates(keep='first')
    
    return df

def clean_landing_facilities():
    """Nettoyer le dataset des installations d'atterrissage"""
    df = load_dataset("Aircraft_Landing_Facilities.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons
    df = df.drop_duplicates(keep='first')
    
    return df

def clean_regions():
    """Nettoyer le dataset des régions"""
    df = load_dataset("regions.csv")
    
    # Remplacer les valeurs manquantes
    df = df.replace('\\N', np.nan)
    
    # Supprimer les doublons
    df = df.drop_duplicates(keep='first')
    
    return df

# Dictionnaire de nettoyage pour tous les datasets
cleaning_functions = {
    'airlines.csv': ('airlines_clean.csv', clean_airlines),
    'airports.csv': ('airports_clean.csv', clean_airports),
    'countries.csv': ('countries_clean.csv', clean_countries),
    'routes.csv': ('routes_clean.csv', clean_routes),
    'runways.csv': ('runways_clean.csv', clean_runways),
    'airplanes.csv': ('airplanes_clean.csv', clean_airplanes),
    'Aircraft_Landing_Facilities.csv': ('landing_facilities_clean.csv', clean_landing_facilities),
    'regions.csv': ('regions_clean.csv', clean_regions),
}

def process_all_datasets():
    """Nettoyer et sauvegarder tous les datasets"""
    for raw_filename, (processed_filename, clean_func) in cleaning_functions.items():
        try:
            print(f"Nettoyage de {raw_filename}...")
            df_clean = clean_func()
            output_path = os.path.join(processed_dir, processed_filename)
            df_clean.to_csv(output_path, index=False)
            print(f"✓ {processed_filename} sauvegardé ({len(df_clean)} lignes)")
        except Exception as e:
            print(f"✗ Erreur lors du nettoyage de {raw_filename}: {e}")

if __name__ == "__main__":
    process_all_datasets()
    print("\nNettoyage terminé!")

