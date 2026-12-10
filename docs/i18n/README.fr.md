# one-for-all

**Tapez l'idée. Obtenez un produit testé et déployable. Toute langue, toute stack, tout pays.**

[Documentation complète (English)](../../README.md)

one-for-all (OFA) est une seule skill qui mène un projet d'une idée brute à un produit livré. Elle réécrit votre prompt, fait la recherche, planifie avec des diagrammes, conçoit sans l'aspect IA, écrit du code court et réutilisable, attaque son propre travail avec 200 utilisateurs simulés, corrige ce qui casse et remet la documentation. Uniquement du Markdown et la bibliothèque standard Python : rien à installer, aucune télémétrie.

## Installation (une ligne)

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

Tapez ensuite `/ofa-go <votre idée>`. Aucune connaissance en code nécessaire : écrivez-la approximativement, dans votre langue, ou collez la transcription d'un message vocal.

## Le pipeline

1. Entrée : toute langue ; voix ou vidéo converties en texte
2. Affiner : le prompt brouillon devient un brief précis que vous validez
3. Recherche : concurrents, tendances, écart de mots-clés, vérification juridique
4. Plan : architecture, UML, carte des fichiers, revu par un critique
5. Design : une direction, de vraies polices, vérifié contre la liste des signes d'IA
6. Construction : tests d'abord pour paiements, auth et données ; slop-guard après chaque écriture
7. Vérification : 14 portes de release et l'essaim de 200 personas, correction automatique
8. Livraison : déploiement, variables d'environnement, runbook, conseils juridiques
9. Apprentissage : décisions et erreurs gardées dans le cerveau du projet

## Nouveautés de la 3.0

- Essaim de tests à 200 personas : clients, accessibilité, mobile, bug bounty, pentesters, charge et chaos ; rapport et correction automatique (`/ofa-swarm`)
- Porte anti-slop pour l'UI et le code avec un détecteur de copier-coller qui impose la réutilisation (`/ofa-slop`)
- Cerveau de projet compatible Obsidian : graphe du code et vos préférences (`/ofa-brain`)
- Économie de tokens : on compresse ce que lit le modèle, jamais ce que vous recevez (`/ofa-squeeze`)
- Mode hackathon : pipeline minuté pour 48 heures, démo d'abord (`/ofa-hack`)
- Écart de mots-clés face aux concurrents (`/ofa-seo-gap`)
- Mise à jour automatique avec sources vérifiées (`/ofa-update`)

## Sécurité

Les tests de sécurité ne visent que votre propre application ou une cible autorisée. Aucun secret dans le code, les logs ou les URL. Les sorties juridiques sont des conseils, pas l'avis d'un avocat.

Licence : MIT
