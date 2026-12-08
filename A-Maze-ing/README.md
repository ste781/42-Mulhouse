*This project has been created as part of the 42 curriculum by snannett, jloechle.*

# A-Maze-ing

## Description

**A-Maze-ing** est un générateur de labyrinthes écrit en Python.
À partir d'un fichier de configuration, le programme génère un labyrinthe
(parfait ou imparfait), l'affiche dans le terminal en ASCII coloré, et
sauvegarde le résultat dans un fichier au format hexadécimal.

Le projet inclut également :
- Une **résolution automatique** du labyrinthe (plus court chemin via BFS).
- Un **pattern "42"** placé au centre du labyrinthe sous forme de murs incassables.
- Un **module Python réutilisable** (`mazegen`) packagé en `.tar.gz`, qui
  permet de réutiliser toute la logique de génération dans d'autres projets.

---

## Instructions

### Installation

Le projet fournit un `Makefile` qui s'occupe de tout :

```bash
make install
```

Cette commande installe :
- les dépendances de développement (`flake8`, `mypy`, `pytest`, `build`),
- le module `mazegen` depuis l'archive locale `mazegen-1.0.0.tar.gz`.

### Lancer le programme

```bash
make run
python3 a_maze_ing.py config.txt
```

### Autres règles utiles

| Commande              | Description                                                    |
|-----------------------|----------------------------------------------------------------|
| `make run`            | Lance le programme avec `config.txt`.                          |
| `make debug`          | Lance le programme dans `pdb` (debugger Python).               |
| `make lint`           | Vérifie le code avec `flake8` et `mypy`.                       |
| `make lint-strict`    | Lint en mode `mypy --strict`.                                  |
| `make clean`          | Supprime les caches (`__pycache__`, `.mypy_cache`, etc.).      |
| `make build-pkg`      | Reconstruit l'archive `mazegen-1.0.0.tar.gz`.                  |


## Fichier de configuration

Le fichier de configuration est un simple fichier texte (`config.txt` par défaut)
contenant une paire `KEY=VALUE` par ligne.

### Règles de syntaxe

- Une paire `KEY=VALUE` par ligne.
- Les espaces autour de `=` et autour des valeurs sont tolérés.
- Les lignes commençant par `#` sont des commentaires et sont ignorées.
- Les lignes vides sont ignorées.

### Clés disponibles

| Clé           | Obligatoire | Type           | Description                                    | Exemple              |
|---------------|-------------|----------------|------------------------------------------------|----------------------|
| `WIDTH`       | ✅          | `int > 0`      | Largeur du labyrinthe (nombre de colonnes).    | `WIDTH=30`           |
| `HEIGHT`      | ✅          | `int > 0`      | Hauteur du labyrinthe (nombre de lignes).      | `HEIGHT=30`          |
| `ENTRY`       | ✅          | `x,y`          | Coordonnées de l'entrée.                       | `ENTRY=0,0`          |
| `EXIT`        | ✅          | `x,y`          | Coordonnées de la sortie.                      | `EXIT=29,29`         |
| `OUTPUT_FILE` | ✅          | `str`          | Nom du fichier de sortie.                      | `OUTPUT_FILE=Maze.txt` |
| `PERFECT`     | ✅          | `bool`         | `True` = labyrinthe parfait, `False` = avec boucles. | `PERFECT=True`  |
| `SEED`        | ❌          | `int`          | Graine aléatoire pour reproductibilité.        | `SEED=42`            |

### Exemple complet

```ini
# Configuration de test
WIDTH = 30
HEIGHT = 30
ENTRY = 0,0
EXIT = 29,29
OUTPUT_FILE = Maze.txt
PERFECT = True
SEED = 42
```

### Validation

Le programme valide la configuration avant la génération :
- présence de toutes les clés obligatoires,
- types corrects,
- `WIDTH` et `HEIGHT` strictement positifs,
- `ENTRY` et `EXIT` dans les bornes du labyrinthe,
- `ENTRY ≠ EXIT`.

En cas d'erreur, un message clair est affiché et le programme s'arrête
proprement (jamais de crash inattendu).

## Algorithme de génération

### Algorithme choisi : DFS (Depth-First Search) itératif avec back-tracking

À partir d'une cellule de départ, l'algorithme :
1. Marque la cellule courante comme visitée.
2. Choisit aléatoirement un voisin **non visité**.
3. Ouvre le mur entre la cellule courante et ce voisin.
4. Empile la cellule courante et continue depuis le voisin.
5. Si aucun voisin disponible : dépile (back-track) jusqu'à trouver une cellule avec voisins libres.
6. Termine quand toutes les cellules sont visitées.

L'implémentation est **itérative** (et non récursive) pour éviter
les `RecursionError` sur de grands labyrinthes.

### Mode `PERFECT=False`

Quand le mode parfait est désactivé, l'algorithme casse ensuite
des murs supplémentaires **aléatoirement**, en vérifiant qu'aucune
zone ouverte de 3×3 ne soit créée. Cela ajoute plusieurs chemins possibles 
entre l'entrée et la sortie tout en
gardant un rendu qui reste lisible.

### Pattern "42"

Avant la génération, un motif représentant **"42"** est placé au
centre du labyrinthe sous forme de murs **incassables** (jamais
ouverts par le DFS). Le générateur contourne automatiquement
ce pattern.

### Résolution : BFS

Une fois le labyrinthe généré, le **plus court chemin** entre
l'entrée et la sortie est calculé via un **BFS (Breadth-First Search)**,
qui garantit l'optimalité en nombre de cellules traversées.

### Pourquoi DFS ?

DFS est l'algorithme le plus simple et le plus accessible pour générer
un labyrinthe parfait. Il produit des couloirs longs et sinueux qui
donnent un rendu agréable, et son implémentation se prête bien à un
back-tracking explicite avec une pile.

---

## Code réutilisable : le module `mazegen`

Toute la logique de génération est isolée dans un **package Python
autonome** : `mazegen`. Il est packagé sous forme de tarball
(`mazegen-1.0.0.tar.gz`) et peut être installé indépendamment du
projet principal :

```bash
pip install mazegen-1.0.0.tar.gz
```

### Utilisation

```python
from mazegen import maze, MazeConfig

config: MazeConfig = {
    "WIDTH": 20,
    "HEIGHT": 20,
    "ENTRY": (0, 0),
    "EXIT": (19, 19),
    "PERFECT": True,
    "SEED": 42,
    "OUTPUT_FILE": "maze.txt",
}

grid, solution = maze(config)
```
- `maze(config)` : génère le labyrinthe et renvoie la grille + la solution.
- `MazeConfig` : type de configuration (TypedDict).

Le sous-projet possède aussi son **propre `README.md`** dans le dossier
`mazegen/`, dédié à l'utilisation du package en tant que bibliothèque.

---

## Équipe et gestion du projet

### Répartition des rôles

| Membre       | Rôles                                                                 |
|--------------|-----------------------------------------------------------------------|
| **snannett** | Génération du labyrinthe (DFS, pattern "42"), affichage ASCII coloré, écriture du fichier de sortie (hors directions WESN), rédaction du `README.md` principal. |
| **jloechle** | Parsing & validation du fichier de configuration, résolution BFS (chemin + directions WESN), packaging du module `mazegen` (`.tar.gz`), `Makefile`, lint (`flake8`, `mypy`), tests, `README.md` du package. |

### Planning

- **Phase 1** : snannett a commencé sa partie (génération, affichage, sortie).
- **Phase 2** : jloechle a ensuite finalisé le projet de son côté (config, BFS, packaging, outillage).

Le travail a été essentiellement **séquentiel** plutôt que parallèle,
ce qui a permis à chacun de se concentrer entièrement sur ses parties
sans conflit de merge, mais a rendu la phase finale d'intégration plus dense.

### Ce qui a bien marché

- Découpage **clair des responsabilités** entre les deux membres.
- Isolation propre de la logique de génération dans le package `mazegen`,
  ce qui le rend **réutilisable** pour de futurs projets.
- Mise en place d'un **Makefile complet** (install, run, debug, lint, clean, build).
- Code typé et vérifié avec `mypy` (mode strict supporté).

### Ce qui pourrait être amélioré

- L'affichage **ASCII** est fonctionnel mais limité ; un rendu via
  **MiniLibX (MLX)** offrirait un résultat graphique beaucoup plus lisible.
- Une phase d'intégration en parallèle plutôt que strictement séquentielle.

### Outils utilisés

- **Git** pour la gestion de version.
- **Make** pour l'automatisation des tâches.
- **flake8** et **mypy** pour le lint et la vérification de types.
- **build** (PEP 517) pour la création du package `mazegen`.

---

## Resources

### Références sur la génération de labyrinthes

- Vidéo YouTube sur la génération de labyrinthes (DFS).
- *Solving Mazes with Depth-First Search* — Medium :
  <https://medium.com/swlh/solving-mazes-with-depth-first-search-e315771317ae>

### Utilisation de l'IA

L'IA **Claude (Anthropic)** a été utilisée pour :
- la rédaction et la mise en forme de ce `README.md`,
- de l'aide ponctuelle sur la **génération de l'algorithme** (DFS itératif),
- du **debug** pendant le développement.