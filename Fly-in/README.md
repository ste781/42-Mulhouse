*This project has been created as part of the 42 curriculum by snannett.*

## Description
**Fly-in** est un projet de simulation logistique et de routage dont l'objectif est de coordonner et déplacer une flotte de drones à travers un réseau de zones interconnectées. Chaque zone possède ses propres paramètres restrictifs (capacités, conditions d'accès) et chaque drone maintient ses propres liaisons et contraintes de communication avec ses pairs. Le but principal du programme est de planifier, d'optimiser et d'exécuter le déplacement de ces drones d'un point A à un point B sans collision, tout en respectant la topologie dynamique du réseau de zones.

## Instructions

### Compilation et Installation
Le projet intègre un système de gestion de types strict avec `mypy` pour garantir la robustesse du code. Aucune installation complexe n'est requise en dehors d'un interpréteur compatible.

### Exécution de la simulation
Vous pouvez lancer une simulation unique ou exécuter des batteries de tests automatisées triées par niveau de difficulté grâce aux règles du `Makefile` :

*   **Exécuter une carte spécifique :**
    ```bash
    make run MAP=chemin/vers/la_map.txt
    ```
*   **Exécuter toutes les cartes simples :**
    ```bash
    make run_all_simple
    ```
*   **Exécuter toutes les cartes de niveau moyen :**
    ```bash
    make run_all_medium
    ```
*   **Exécuter toutes les cartes difficiles :**
    ```bash
    make run_all_hard
    ```
*   **Exécuter l'intégralité des cartes disponibles :**
    ```bash
    make run_all
    ```

## Algorithm & Implementation Strategy

La stratégie de routage de **Fly-in** repose sur une variante avancée et optimisée de l'algorithme de parcours en largeur (**BFS - Breadth-First Search**), couplée à un gestionnaire de priorités dynamique.

1. **Découverte initiale (Fast-path) :** L'algorithme BFS s'exécute d'abord pour trouver instantanément un premier chemin valide. Cela garantit qu'une solution de base est rapidement disponible.
2. **Exploration exhaustive et multi-chemins :** Contrairement à un BFS classique qui s'arrête au premier succès, notre implémentation continue son exploration afin de répertorier l'ensemble des chemins alternatifs viables sous forme de liste.
3. **Réordonnancement par priorité :** Une fois la liste des chemins générée, le programme évalue les contraintes des zones et les liaisons inter-drones. Si un chemin s'avère critique ou prioritaire (par exemple, pour éviter un goulot d'étranglement ou respecter une urgence de transit), la liste est dynamiquement réordonnée pour privilégier la trajectoire optimale globale plutôt que la plus courte en apparence.

## Visual Representation & User Experience

L'affichage et le rendu de la simulation sont entièrement gérés **au sein du terminal**. 

Bien que textuel, le rendu visuel a été pensé pour maximiser l'expérience utilisateur (UX) et faciliter le débogage :
*   **Suivi étape par étape :** Le terminal affiche l'état du réseau de zones et la position des drones à chaque unité de temps (tick).
*   **Lisibilité des conflits :** Les déplacements prioritaires et les changements de trajectoire sont mis en évidence afin de permettre aux pairs et aux correcteurs de comprendre immédiatement l'arbre de décision de l'algorithme.
*   **Diagnostic clair :** Le rendu textuel sépare distinctement la phase de parsing, la planification des chemins et le déroulement de la simulation.

## Examples

### Exemple d'entrée (Fichier de carte)
Un fichier texte structuré définissant les zones (avec leurs paramètres), les liaisons et la position initiale des drones.
```text
# Zones: [Nom] [Capacité]
ZONE_A 2
ZONE_B 1
ZONE_C 2

# Liaisons entre zones
ZONE_A <-> ZONE_B
ZONE_B <-> ZONE_C

# Drones: [Id] [Départ] [Destination]
DRONE_0 ZONE_A ZONE_C
DRONE_1 ZONE_A ZONE_C
```

### Sortie attendue (Simulation dans le terminal)
Le programme affiche les étapes successives jusqu'à ce que tous les drones aient atteint leur objectif.
```text
[Parsing] Fichier chargé avec succès. 3 zones et 2 drones détectés.
[Planning] Calcul des trajectoires via BFS amélioré...
[Planning] Chemins prioritaires assignés.

--- TICK 1 ---
DRONE_0 se déplace : ZONE_A -> ZONE_B
DRONE_1 reste en attente à ZONE_A (Zone B saturée, capacité: 1)

--- TICK 2 ---
DRONE_0 se déplace : ZONE_B -> ZONE_C [Objectif Atteint]
DRONE_1 se déplace : ZONE_A -> ZONE_B

--- TICK 3 ---
DRONE_1 se déplace : ZONE_B -> ZONE_C [Objectif Atteint]

Simulation terminée avec succès en 3 ticks.
```

## Resources & AI Disclosure

### Références académiques
*   *Breadth-First Search (BFS)* : Documentation d'introduction aux algorithmes de parcours de graphes et de gestion des files d'attente (FIFO).
*   *Gestion des files de priorité* : Concepts de tri de listes appliqués au routage réseau.

### Utilisation de l'Intelligence Artificielle
Conformément aux règles de transparence du projet, l'usage de l'IA a été strictement limité et encadré :
*   **Tâches effectuées par l'IA :** Assistance à la configuration et à la résolution des erreurs strictes levées par le linter statique `mypy`. Aide au débogage final sur les derniers correctifs de bugs mineurs du script de simulation.
*   **Parties du projet concernées :** Uniquement la couche de typage des données (type hinting) et la correction finale du code sans impact sur la conception logique de l'algorithme BFS personnalisé.
