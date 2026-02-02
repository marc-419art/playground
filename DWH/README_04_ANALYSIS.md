# Phase 4: Analyse et Visualisations - Guide d'Utilisation

## 📚 Vue d'ensemble

Le notebook `04_analysis.ipynb` complète le pipeline ETL en fournissant une analyse approfondie des données de routes aériennes avec visualisations professionnelles.

---

## 🚀 Démarrage Rapide

### Ouvrir le Notebook
```bash
# Depuis VS Code
# Ouvrir: DWH/notebook/04_analysis.ipynb
```

### Exécuter le Notebook
1. Les bibliothèques sont automatiquement importées
2. La connexion à la base de données est établie
3. Les données sont chargées depuis `/DWH/data/03_final/final_data.db`
4. Exécuter les cellules dans l'ordre

---

## 📊 Structure du Notebook

### Section 1: Initialisation (Cellules 1-2)
- Importe les bibliothèques: pandas, numpy, matplotlib, seaborn
- Configure matplotlib pour les visualisations
- Établit la connexion à la base de données SQLite

### Section 2: Chargement des Données (Cellule 3)
- Charge les 5 tables principales
- Affiche un résumé des données chargées

### Section 3: Analyse des Compagnies (Cellules 4-5)
- Identifie les 20 compagnies avec le plus de routes
- Génère un graphique en barres horizontal
- **Key Finding:** Ryanair domine avec 2,484 routes

### Section 4: Analyse des Aéroports (Cellules 6-7)
- Analyse les aéroports les plus connectés
- Compte les connexions (source + destination)
- **Key Finding:** Atlanta est le hub le plus connecté avec 1,826 connexions

### Section 5: Analyse des Routes (Cellules 8-9)
- Étudie la distribution des arrêts
- Compare routes directes vs connexions
- **Key Finding:** 99.98% des routes sont directes

### Section 6: Analyse des Pistes (Cellules 10-11)
- Identifie les aéroports avec le plus de pistes
- Analyse la capacité d'infrastructure
- **Key Finding:** Middle Georgia Regional a 9 pistes (maximum)

### Section 7: Analyse Géographique (Cellules 12-13)
- Compte les compagnies par pays
- Identifie les pays dominants
- **Key Finding:** USA domine avec 1,099 compagnies

### Section 8: Résumé (Cellule 14)
- Affiche un résumé exécutif complet

---

## 📈 Visualisations Générées

### 1. Top 20 Compagnies
- **Type:** Graphique en barres horizontal
- **Données:** Nombre de routes par compagnie
- **Interprétation:** Ryanair est clairement leader, suivie d'American Airlines

### 2. Top 20 Aéroports Connectés
- **Type:** Graphique en barres horizontal
- **Données:** Total connexions (source + destination)
- **Interprétation:** Atlanta domine, suivie de Chicago et Beijing

### 3. Distribution des Arrêts
- **Type:** Graphique en barres + Pie chart
- **Données:** Routes directes vs connexions
- **Interprétation:** Presque 100% des routes sont directes

### 4. Aéroports par Pistes
- **Type:** Graphique en barres horizontal
- **Données:** Nombre de pistes
- **Interprétation:** Variation de 5 à 9 pistes selon l'aéroport

### 5. Pays par Compagnies
- **Type:** Graphique en barres horizontal
- **Données:** Nombre de compagnies par pays
- **Interprétation:** USA domine largement

---

## 🔍 Points d'Intérêt Clés

### Statistiques Globales
```
Total Records:      123,530
Compagnies:         6,162
Aéroports:          7,698
Routes:             67,663
Modèles d'avions:   246
Pistes:             41,761
Pays:               276
```

### Top Performers
| Rang | Compagnie | Routes |
|------|-----------|--------|
| 1 | Ryanair | 2,484 |
| 2 | American Airlines | 2,354 |
| 3 | United Airlines | 2,180 |
| 4 | Delta Air Lines | 1,981 |
| 5 | US Airways | 1,960 |

### Hubs Aériens
| Rang | Aéroport | Connexions |
|------|----------|-----------|
| 1 | Atlanta (ATL) | 1,826 |
| 2 | Chicago (ORD) | 1,108 |
| 3 | Beijing (PEI) | 1,069 |
| 4 | Londres (LHR) | 1,051 |
| 5 | Paris (CDG) | 1,041 |

---

## 🛠️ Personnalisation

### Modifier les Visualisations
```python
# Changer le nombre de top items
top_airlines = top_airlines.head(30)  # Au lieu de 20

# Modifier les couleurs
colors = plt.cm.viridis(np.linspace(0, 1, len(top_airlines)))

# Ajouter des étiquettes personnalisées
ax.set_xlabel('Mon Label Personnalisé')
```

### Ajouter de Nouvelles Analyses
```python
# Exemple: Analyser les avions les plus utilisés
aircraft_usage = fact_routes.groupby('aircraft').size()
aircraft_usage.plot(kind='barh')
plt.show()
```

### Exporter les Résultats
```python
# Exporter en CSV
top_airlines.to_csv('top_airlines.csv', index=False)

# Exporter les graphiques
plt.savefig('chart.png', dpi=300, bbox_inches='tight')
```

---

## 💾 Dépendances

Le notebook utilise les packages suivants (déjà installés):
- **pandas**: Manipulation de données
- **numpy**: Calculs numériques
- **matplotlib**: Visualisations statiques
- **seaborn**: Thèmes visuels avancés
- **sqlite3**: Connexion à la base de données

---

## 🔗 Intégration avec le Pipeline

### Données Utilisées
- Source: `final_data.db`
- Tables: 
  - `dim_compagnies`
  - `dim_aeroport`
  - `dim_avion`
  - `dim_pistes`
  - `fact_routes`

### Résultats Produits
- Visualisations dans le notebook
- Résumé dans ANALYSIS_SUMMARY.md
- Variables en mémoire pour analyses futures

---

## ❓ Troubleshooting

### Erreur de Connexion BD
```
sqlite3.OperationalError: unable to open database file
```
**Solution:** Vérifier le chemin de la base de données:
```python
db_path = Path('/home/marc-aurele/jupyter/DWH/data/03_final/final_data.db')
```

### Colonnes Introuvables
```
KeyError: 'airline_name'
```
**Solution:** Les noms de colonnes sont en majuscules (ex: 'Airline ID', 'Name')

### Graphiques Non Affichés
**Solution:** Ajouter `plt.show()` après le graphique:
```python
plt.show()
```

---

## 📝 Notes d'Utilisation

1. **Performance:** Le notebook charge toutes les données en mémoire (~9.4 MB)
2. **Temps d'Exécution:** ~5-10 secondes pour toutes les cellules
3. **Mémoire:** Requiert ~500 MB de RAM libre
4. **Python:** Compatible avec Python 3.8+

---

## 🔄 Prochaines Étapes

1. **Analyse Avancée:** Ajouter des analyses prédictives
2. **Dashboard Interactif:** Migrer vers Plotly/Dash
3. **Rapports Automatisés:** Générer des rapports PDF/HTML
4. **API REST:** Exposer les données via une API

---

## 📞 Support

Pour des questions ou issues:
1. Vérifier la documentation du notebook
2. Consulter ANALYSIS_SUMMARY.md pour les insights
3. Examiner les erreurs dans les cellules

---

## ✅ Checklist de Validation

- [x] Connexion à la base de données établie
- [x] Données chargées avec succès
- [x] Analyses complétées
- [x] Visualisations générées
- [x] Résumé exécutif généré
- [x] Documentation complète

---

**Dernière Mise à Jour:** 2024  
**Version:** 1.0  
**Statut:** ✅ Production Ready
