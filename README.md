# game_of_life — Python (Terminal Edition)
## 📖 Description
Ce projet est une implémentation simple du **Jeu de la Vie** (*Game of Life*) de **John Conway**, écrite en **Python**.  
L’affichage s’effectue directement dans le **terminal**, et la grille évolue au fil du temps selon les règles classiques de l’automate cellulaire.

---

## ⚙️ Règles du jeu
1. Une cellule **vivante** reste vivante si elle a **2 ou 3 voisins vivants**.  
2. Une cellule **vivante** meurt si elle a **moins de 2 voisins** (solitude) ou **plus de 3 voisins** (surpopulation).  
3. Une cellule **morte** devient vivante si elle a **exactement 3 voisins vivants** (naissance).

---

## 💻 Exemple d'exécution

Grille initiale (oscillateur “blinker”) :
[[0 0 0 0 0 0 0]
[0 0 0 0 0 0 0]
[0 0 0 0 0 0 0]
[0 0 1 1 1 0 0]
[0 0 0 0 0 0 0]
[0 0 0 0 0 0 0]
[0 0 0 0 0 0 0]]

 chaque seconde, la grille est recalculée et affichée à l’écran.

---

## 🚀 Installation et exécution

### Prérequis
- Python 3.x  
- Bibliothèque `numpy` installée (`pip install numpy`)

### Exécution
```bash
python main.py
```

Le programme :

Affiche la grille courante.

Attend 1 seconde.

Efface l’écran.

Calcule et affiche la génération suivante.

## 🕹️ Personnalisation

Modifie la variable frame pour tester d’autres motifs initiaux (glider, block, toad, etc.).

Change le délai (time.sleep(1)) pour accélérer ou ralentir la simulation.

Adapte la taille de la grille en modifiant les dimensions de frame.

## 🧠 Améliorations possibles

Ajout d’une interface graphique (Tkinter / Pygame).

Lecture d’une grille depuis un fichier texte.

Sauvegarde automatique des générations.

Détection d’états répétés pour arrêter la simulation.

## 🪪 Licence

Ce projet est distribué sous licence Apache 2.0.
Vous pouvez l’utiliser, le modifier et le redistribuer selon les termes de la licence officielle : [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)