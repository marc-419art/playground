-- ====================================================================
-- SCHÉMA EN ÉTOILE - DATA WAREHOUSE (Data Warehouse Architecture)
-- Date: 20 janvier 2026
-- Description: Tables de dimensions et table de fait pour le système
--              de gestion des routes aériennes
-- ====================================================================

-- ====================================================================
-- TABLES DE DIMENSION
-- ====================================================================

-- 1. Dimension: Compagnies Aériennes
-- Description: Référentiel des compagnies aériennes du monde
CREATE TABLE IF NOT EXISTS dim_compagnies (
    Airline_ID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Alias TEXT,
    IATA TEXT,
    ICAO TEXT,
    Callsign TEXT,
    Country TEXT,
    Active TEXT
);

CREATE INDEX IF NOT EXISTS idx_airline_name ON dim_compagnies(Name);

-- ====================================================================

-- 2. Dimension: Aéroports
-- Description: Référentiel des aéroports du monde avec informations géographiques
CREATE TABLE IF NOT EXISTS dim_aeroport (
    Airport_ID INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    City TEXT,
    Country TEXT,
    IATA TEXT,
    ICAO TEXT,
    Latitude REAL,
    Longitude REAL,
    Altitude INTEGER,
    Timezone REAL,
    DST TEXT,
    Tz_database_time_zone TEXT,
    Type TEXT,
    Source TEXT,
    id TEXT,
    region_code TEXT,
    region_name TEXT,
    continent TEXT,
    wikipedia_link TEXT,
    keywords TEXT
);

CREATE INDEX IF NOT EXISTS idx_airport_name ON dim_aeroport(Name);

-- ====================================================================

-- 3. Dimension: Types d'Avions
-- Description: Référentiel des modèles d'avions
CREATE TABLE IF NOT EXISTS dim_avion (
    aircraft_id INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    IATA_code TEXT,
    ICAO_code TEXT
);

-- ====================================================================

-- 4. Dimension: Pistes d'Atterrissage
-- Description: Référentiel des pistes d'atterrissage des aéroports
CREATE TABLE IF NOT EXISTS dim_pistes (
    runway_id INTEGER PRIMARY KEY,
    id TEXT,
    airport_ref INTEGER,
    airport_ident TEXT,
    length_ft INTEGER,
    width_ft INTEGER,
    surface TEXT,
    lighted TEXT,
    closed TEXT,
    le_ident TEXT,
    le_latitude_deg REAL,
    le_longitude_deg REAL,
    le_elevation_ft INTEGER,
    le_heading_degT INTEGER,
    le_displaced_threshold_ft INTEGER,
    he_ident TEXT,
    he_latitude_deg REAL,
    he_longitude_deg REAL,
    he_elevation_ft INTEGER,
    he_heading_degT INTEGER,
    he_displaced_threshold_ft INTEGER
);

-- ====================================================================
-- TABLE DE FAIT
-- ====================================================================

-- 5. Fait: Routes Aériennes
-- Description: Table centrale contenant les routes aériennes avec 
--              références aux dimensions (star schema)
CREATE TABLE IF NOT EXISTS fact_routes (
    route_id INTEGER PRIMARY KEY,
    airline_id INTEGER NOT NULL,
    airline_code TEXT,
    source_airport_id INTEGER NOT NULL,
    source_airport_code TEXT,
    destination_airport_id INTEGER NOT NULL,
    destination_airport_code TEXT,
    num_stops INTEGER,
    is_codeshare TEXT,
    aircraft_types TEXT,
    FOREIGN KEY (airline_id) REFERENCES dim_compagnies(Airline_ID),
    FOREIGN KEY (source_airport_id) REFERENCES dim_aeroport(Airport_ID),
    FOREIGN KEY (destination_airport_id) REFERENCES dim_aeroport(Airport_ID)
);

-- Indices pour optimisation des performances
CREATE INDEX IF NOT EXISTS idx_airline_id ON fact_routes(airline_id);
CREATE INDEX IF NOT EXISTS idx_source_airport ON fact_routes(source_airport_id);
CREATE INDEX IF NOT EXISTS idx_dest_airport ON fact_routes(destination_airport_id);

-- ====================================================================
-- VUE DE SYNTHÈSE (OPTIONAL - Pour faciliter les requêtes)
-- ====================================================================

-- Vue: Détail des routes avec informations enrichies
CREATE VIEW IF NOT EXISTS vw_routes_detail AS
SELECT 
    f.route_id,
    c.Name as airline_name,
    c.IATA as airline_iata,
    sa.Name as source_airport_name,
    sa.City as source_city,
    sa.Country as source_country,
    da.Name as destination_airport_name,
    da.City as destination_city,
    da.Country as destination_country,
    f.num_stops,
    f.is_codeshare,
    f.aircraft_types
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
JOIN dim_aeroport sa ON f.source_airport_id = sa.Airport_ID
JOIN dim_aeroport da ON f.destination_airport_id = da.Airport_ID;

-- ====================================================================
-- STATISTIQUES - Requêtes de Vérification
-- ====================================================================

-- Vérifie le nombre de lignes dans chaque table
-- SELECT 
--     'dim_compagnies' as table_name, COUNT(*) as row_count FROM dim_compagnies
-- UNION ALL
-- SELECT 'dim_aeroport', COUNT(*) FROM dim_aeroport
-- UNION ALL
-- SELECT 'dim_avion', COUNT(*) FROM dim_avion
-- UNION ALL
-- SELECT 'dim_pistes', COUNT(*) FROM dim_pistes
-- UNION ALL
-- SELECT 'fact_routes', COUNT(*) FROM fact_routes;

-- ====================================================================
-- FIN DU SCHÉMA
-- ====================================================================
