-- ====================================================================
-- REQUÊTES SQL DE TEST - DATA WAREHOUSE
-- Date: 20 janvier 2026
-- Description: Collection de requêtes pour tester et analyser
--              la base de données du data warehouse
-- ====================================================================

-- ====================================================================
-- 1. REQUÊTES DE VÉRIFICATION - VOLUME DES DONNÉES
-- ====================================================================

-- Vérifier le nombre de lignes dans chaque table
-- Utilisée pour valider l'intégrité des données
SELECT 
    'dim_compagnies' as table_name, 
    COUNT(*) as row_count 
FROM dim_compagnies
UNION ALL
SELECT 'dim_aeroport', COUNT(*) FROM dim_aeroport
UNION ALL
SELECT 'dim_avion', COUNT(*) FROM dim_avion
UNION ALL
SELECT 'dim_pistes', COUNT(*) FROM dim_pistes
UNION ALL
SELECT 'fact_routes', COUNT(*) FROM fact_routes;

-- ====================================================================

-- Afficher les premières lignes de chaque table
-- Compagnies aériennes
SELECT * FROM dim_compagnies LIMIT 5;

-- Aéroports
SELECT * FROM dim_aeroport LIMIT 5;

-- Types d'avions
SELECT * FROM dim_avion LIMIT 5;

-- Pistes d'atterrissage
SELECT * FROM dim_pistes LIMIT 5;

-- Routes
SELECT * FROM fact_routes LIMIT 5;

-- ====================================================================
-- 2. REQUÊTES D'ANALYSE - COMPAGNIES AÉRIENNES
-- ====================================================================

-- Top 10 Compagnies avec le Plus de Routes
SELECT 
    c.Name as 'Compagnie',
    c.Country as 'Pays',
    COUNT(*) as 'Nombre de routes',
    COUNT(DISTINCT f.source_airport_id) as 'Aéroports source',
    COUNT(DISTINCT f.destination_airport_id) as 'Aéroports destination'
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
GROUP BY f.airline_id
ORDER BY COUNT(*) DESC
LIMIT 10;

-- ====================================================================

-- Compagnies Actives vs Inactives
SELECT 
    c.Active,
    COUNT(*) as 'Nombre de compagnies',
    COUNT(DISTINCT f.airline_id) as 'Compagnies avec routes'
FROM dim_compagnies c
LEFT JOIN fact_routes f ON c.Airline_ID = f.airline_id
GROUP BY c.Active;

-- ====================================================================

-- Compagnies avec Routes sans Arrêts (Routes Directes)
SELECT 
    c.Name as 'Compagnie',
    c.IATA as 'Code IATA',
    COUNT(*) as 'Routes directes'
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
WHERE f.num_stops = 0
GROUP BY f.airline_id
ORDER BY COUNT(*) DESC
LIMIT 15;

-- ====================================================================
-- 3. REQUÊTES D'ANALYSE - AÉROPORTS
-- ====================================================================

-- Top 15 Aéroports les Plus Connectés (Routes Sortantes)
SELECT 
    a.Name as 'Aéroport',
    a.City as 'Ville',
    a.Country as 'Pays',
    a.IATA as 'Code IATA',
    COUNT(*) as 'Routes sortantes',
    COUNT(DISTINCT f.destination_airport_id) as 'Destinations uniques'
FROM fact_routes f
JOIN dim_aeroport a ON f.source_airport_id = a.Airport_ID
GROUP BY f.source_airport_id
ORDER BY COUNT(*) DESC
LIMIT 15;

-- ====================================================================

-- Top 15 Aéroports les Plus Connectés (Routes Entrantes)
SELECT 
    a.Name as 'Aéroport',
    a.City as 'Ville',
    a.Country as 'Pays',
    a.IATA as 'Code IATA',
    COUNT(*) as 'Routes entrantes',
    COUNT(DISTINCT f.source_airport_id) as 'Sources uniques'
FROM fact_routes f
JOIN dim_aeroport a ON f.destination_airport_id = a.Airport_ID
GROUP BY f.destination_airport_id
ORDER BY COUNT(*) DESC
LIMIT 15;

-- ====================================================================

-- Aéroports par Continent
SELECT 
    continent as 'Continent',
    COUNT(*) as 'Nombre d''aéroports',
    COUNT(DISTINCT country) as 'Pays',
    COUNT(DISTINCT CASE WHEN Timezone IS NOT NULL THEN 1 END) as 'Avec fuseau'
FROM dim_aeroport
GROUP BY continent
ORDER BY COUNT(*) DESC;

-- ====================================================================

-- Aéroports par Pays (Top 20)
SELECT 
    Country as 'Pays',
    COUNT(*) as 'Nombre d''aéroports',
    COUNT(DISTINCT city) as 'Villes'
FROM dim_aeroport
GROUP BY Country
ORDER BY COUNT(*) DESC
LIMIT 20;

-- ====================================================================
-- 4. REQUÊTES D'ANALYSE - ROUTES
-- ====================================================================

-- Distribution des Routes par Nombre d'Arrêts
SELECT 
    num_stops as 'Nombre d''arrêts',
    COUNT(*) as 'Nombre de routes',
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM fact_routes), 2) as 'Pourcentage (%)'
FROM fact_routes
GROUP BY num_stops
ORDER BY num_stops;

-- ====================================================================

-- Routes avec Partage de Code
SELECT 
    COUNT(*) as 'Routes en partage de code',
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM fact_routes), 2) as 'Pourcentage (%)',
    COUNT(DISTINCT airline_id) as 'Compagnies',
    COUNT(DISTINCT source_airport_id) as 'Aéroports source',
    COUNT(DISTINCT destination_airport_id) as 'Aéroports destination'
FROM fact_routes
WHERE is_codeshare = 'Y';

-- ====================================================================

-- Routes Directes vs Routes avec Arrêts
SELECT 
    CASE WHEN num_stops = 0 THEN 'Routes directes' ELSE 'Routes avec arrêts' END as 'Type',
    COUNT(*) as 'Nombre de routes',
    COUNT(DISTINCT airline_id) as 'Compagnies',
    COUNT(DISTINCT source_airport_id) as 'Aéroports source'
FROM fact_routes
GROUP BY CASE WHEN num_stops = 0 THEN 'Routes directes' ELSE 'Routes avec arrêts' END;

-- ====================================================================

-- Routes par Type d'Avion
SELECT 
    aircraft_types as 'Type d''avion',
    COUNT(*) as 'Nombre de routes'
FROM fact_routes
WHERE aircraft_types IS NOT NULL AND aircraft_types != ''
GROUP BY aircraft_types
ORDER BY COUNT(*) DESC
LIMIT 20;

-- ====================================================================
-- 5. REQUÊTES D'ANALYSE - PISTES D'ATTERRISSAGE
-- ====================================================================

-- Pistes par Type de Surface (Top 10)
SELECT 
    surface as 'Surface',
    COUNT(*) as 'Nombre de pistes',
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM dim_pistes), 2) as 'Pourcentage (%)',
    AVG(length_ft) as 'Longueur moyenne (pieds)',
    AVG(width_ft) as 'Largeur moyenne (pieds)'
FROM dim_pistes
WHERE surface IS NOT NULL
GROUP BY surface
ORDER BY COUNT(*) DESC
LIMIT 10;

-- ====================================================================

-- Pistes Éclairées vs Non Éclairées
SELECT 
    lighted as 'Éclairage',
    COUNT(*) as 'Nombre de pistes',
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM dim_pistes), 2) as 'Pourcentage (%)'
FROM dim_pistes
GROUP BY lighted;

-- ====================================================================

-- Pistes Fermées vs Ouvertes
SELECT 
    closed as 'Fermée',
    COUNT(*) as 'Nombre de pistes',
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM dim_pistes), 2) as 'Pourcentage (%)'
FROM dim_pistes
GROUP BY closed;

-- ====================================================================

-- Statistiques des Longueurs de Pistes
SELECT 
    'Longueur (pieds)' as 'Mesure',
    MIN(length_ft) as 'Minimum',
    MAX(length_ft) as 'Maximum',
    ROUND(AVG(length_ft), 2) as 'Moyenne',
    ROUND(AVG(width_ft), 2) as 'Largeur moyenne'
FROM dim_pistes
WHERE length_ft IS NOT NULL AND length_ft > 0;

-- ====================================================================
-- 6. REQUÊTES COMPLEXES - ANALYSE MULTI-TABLES
-- ====================================================================

-- Analyse Complète d'une Route Spécifique
SELECT 
    f.route_id,
    c.Name as 'Compagnie',
    c.Country as 'Pays compagnie',
    sa.Name as 'Aéroport départ',
    sa.City as 'Ville départ',
    sa.Country as 'Pays départ',
    da.Name as 'Aéroport arrivée',
    da.City as 'Ville arrivée',
    da.Country as 'Pays arrivée',
    f.num_stops as 'Arrêts',
    f.is_codeshare as 'Partage de code',
    f.aircraft_types as 'Types d''avion'
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
JOIN dim_aeroport sa ON f.source_airport_id = sa.Airport_ID
JOIN dim_aeroport da ON f.destination_airport_id = da.Airport_ID
LIMIT 10;

-- ====================================================================

-- Compagnies par Pays avec Routes et Aéroports
SELECT 
    c.Country as 'Pays',
    COUNT(DISTINCT c.Airline_ID) as 'Nombre de compagnies',
    COUNT(DISTINCT f.route_id) as 'Nombre de routes',
    COUNT(DISTINCT f.source_airport_id) as 'Aéroports source',
    COUNT(DISTINCT f.destination_airport_id) as 'Aéroports destination'
FROM dim_compagnies c
LEFT JOIN fact_routes f ON c.Airline_ID = f.airline_id
GROUP BY c.Country
ORDER BY COUNT(DISTINCT f.route_id) DESC
LIMIT 20;

-- ====================================================================

-- Routes Internationales par Pays Source
SELECT 
    a.Country as 'Pays',
    COUNT(*) as 'Routes internationales',
    COUNT(DISTINCT f.airline_id) as 'Compagnies',
    COUNT(DISTINCT f.destination_airport_id) as 'Destinations'
FROM fact_routes f
JOIN dim_aeroport a ON f.source_airport_id = a.Airport_ID
WHERE a.Country != (SELECT Country FROM dim_aeroport WHERE Airport_ID = f.destination_airport_id LIMIT 1)
GROUP BY a.Country
ORDER BY COUNT(*) DESC
LIMIT 20;

-- ====================================================================

-- Paires d'Aéroports les Plus Connectées (Routes)
SELECT 
    sa.Name as 'Aéroport départ',
    sa.IATA as 'IATA départ',
    da.Name as 'Aéroport arrivée',
    da.IATA as 'IATA arrivée',
    COUNT(DISTINCT f.airline_id) as 'Nombre compagnies',
    COUNT(*) as 'Nombre de routes'
FROM fact_routes f
JOIN dim_aeroport sa ON f.source_airport_id = sa.Airport_ID
JOIN dim_aeroport da ON f.destination_airport_id = da.Airport_ID
GROUP BY f.source_airport_id, f.destination_airport_id
ORDER BY COUNT(*) DESC
LIMIT 20;

-- ====================================================================
-- 7. REQUÊTES DE RECHERCHE
-- ====================================================================

-- Rechercher les Routes d'une Compagnie Spécifique
-- Remplacer 'Air France' par le nom souhaité
SELECT 
    sa.Name as 'Départ',
    sa.IATA as 'IATA',
    da.Name as 'Arrivée',
    da.IATA as 'IATA',
    f.num_stops as 'Arrêts'
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
JOIN dim_aeroport sa ON f.source_airport_id = sa.Airport_ID
JOIN dim_aeroport da ON f.destination_airport_id = da.Airport_ID
WHERE c.Name LIKE '%Air%'
ORDER BY sa.Name, da.Name
LIMIT 20;

-- ====================================================================

-- Rechercher les Routes Départ d'un Aéroport Spécifique
-- Remplacer 'Paris' par la ville souhaitée
SELECT 
    c.Name as 'Compagnie',
    da.Name as 'Destination',
    da.City as 'Ville',
    da.Country as 'Pays',
    f.num_stops as 'Arrêts'
FROM fact_routes f
JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
JOIN dim_aeroport sa ON f.source_airport_id = sa.Airport_ID
JOIN dim_aeroport da ON f.destination_airport_id = da.Airport_ID
WHERE sa.City LIKE '%Paris%'
ORDER BY c.Name, da.Name
LIMIT 30;

-- ====================================================================

-- Rechercher les Aéroports d'un Pays Spécifique
-- Remplacer 'France' par le pays souhaité
SELECT 
    Name as 'Aéroport',
    City as 'Ville',
    IATA as 'IATA',
    ICAO as 'ICAO',
    Altitude as 'Altitude (pieds)',
    Timezone as 'Fuseau horaire'
FROM dim_aeroport
WHERE Country LIKE '%France%'
ORDER BY Name;

-- ====================================================================
-- 8. STATISTIQUES GLOBALES
-- ====================================================================

-- Statistiques Globales du Data Warehouse
SELECT 
    'Total compagnies' as 'Métrique', COUNT(DISTINCT Airline_ID) as 'Valeur' FROM dim_compagnies
UNION ALL
SELECT 'Total aéroports', COUNT(*) FROM dim_aeroport
UNION ALL
SELECT 'Total types avions', COUNT(*) FROM dim_avion
UNION ALL
SELECT 'Total pistes', COUNT(*) FROM dim_pistes
UNION ALL
SELECT 'Total routes', COUNT(*) FROM fact_routes
UNION ALL
SELECT 'Routes directes', COUNT(*) FROM fact_routes WHERE num_stops = 0
UNION ALL
SELECT 'Routes avec arrêts', COUNT(*) FROM fact_routes WHERE num_stops > 0
UNION ALL
SELECT 'Routes en partage code', COUNT(*) FROM fact_routes WHERE is_codeshare = 'Y';

-- ====================================================================

-- Résumé par Continent
SELECT 
    continent as 'Continent',
    COUNT(*) as 'Aéroports',
    COUNT(DISTINCT city) as 'Villes',
    COUNT(DISTINCT country) as 'Pays'
FROM dim_aeroport
WHERE continent IS NOT NULL
GROUP BY continent
ORDER BY COUNT(*) DESC;

-- ====================================================================
-- 9. REQUÊTES DE PERFORMANCE
-- ====================================================================

-- Vérifie les Indices Créés
-- SELECT * FROM sqlite_master WHERE type='index' AND tbl_name IN ('fact_routes', 'dim_compagnies', 'dim_aeroport');

-- ====================================================================

-- Vérifier l'Intégrité Référentielle (Clés Étrangères)
-- Compagnies orphelines (dans les routes mais pas en dimension)
SELECT COUNT(*) as 'Routes avec airline_id invalide'
FROM fact_routes f
LEFT JOIN dim_compagnies c ON f.airline_id = c.Airline_ID
WHERE c.Airline_ID IS NULL;

-- Aéroports source orphelins
SELECT COUNT(*) as 'Routes avec source_airport_id invalide'
FROM fact_routes f
LEFT JOIN dim_aeroport a ON f.source_airport_id = a.Airport_ID
WHERE a.Airport_ID IS NULL;

-- Aéroports destination orphelins
SELECT COUNT(*) as 'Routes avec destination_airport_id invalide'
FROM fact_routes f
LEFT JOIN dim_aeroport a ON f.destination_airport_id = a.Airport_ID
WHERE a.Airport_ID IS NULL;

-- ====================================================================
-- FIN DES REQUÊTES
-- ====================================================================
