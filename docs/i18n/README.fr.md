# one-for-all

**La seule skill dont un vibe coder a besoin pour livrer une app web ou mobile prête pour la production.**

D'un prompt bancal à du code déployé, dans n'importe quel pays et n'importe quelle langue, sans AI slop et avec un test de 200 personas.

*Apprend de vous. S'améliore toute seule. Amène tous les spécialistes à chaque tâche et ne réveille que ceux qui servent.*

[Documentation complète (English)](../../README.md)

one-for-all (OFA) est une seule skill qui mène un projet d'une idée brute à un produit livré. Elle réécrit votre prompt, fait la recherche, planifie avec des diagrammes, conçoit sans l'aspect IA, écrit du code court et réutilisable, attaque son propre travail avec 200 utilisateurs simulés, corrige ce qui casse et remet la documentation. Uniquement du Markdown et la bibliothèque standard Python : rien à installer, aucune télémétrie.

## Installation (une ligne)

```text
install this skill https://github.com/mayureshkhamkar16-arch/one-for-all
```

Enregistrez-la une fois dans Claude (Settings, Capabilities, Skills) : elle marche dans chaque chat et dans Claude Code avec le même compte. L'installateur dépose `one-for-all.zip` dans votre dossier Downloads. Toute commande se lance ainsi : `/one-for-all go <task>`. Le même fichier marche dans ChatGPT et Gemini : importez-le une fois depuis la page Skills (Create, Upload).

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

Les deux dernières lignes installent aussi la skill dans Codex, Gemini CLI, Cursor, GitHub Copilot et OpenCode s'ils sont installés. Pour Claude web ou bureau, ChatGPT ou toute IA de chat qui accepte les fichiers : téléchargez [`one-for-all-claude-ai.zip`](https://github.com/mayureshkhamkar16-arch/one-for-all/releases/latest/download/one-for-all-claude-ai.zip) et importez-le (dans Claude : Paramètres, Capacités, Skills), ou joignez-le et écrivez : "Décompresse ceci, lis one-for-all/SKILL.md et suis-le."

Tapez ensuite `/ofa-go <votre idée>`. Aucune connaissance en code nécessaire : écrivez-la approximativement, dans votre langue, ou collez la transcription d'un message vocal.

Le style de sortie (ADHD + ponytail + caveman) s'active au début de chaque session, et l'installateur ajoute de lui-même les skills compagnes ponytail, caveman et i-have-adhd. Pour désactiver : `OFA_NO_COMPANIONS=1`.

## Ce qu'il contient

| Quoi | Nombre |
|---|---:|
| Agents spécialistes | 83 |
| Commandes slash | 77 |
| Packs de référence (chargés seulement au besoin) | 89 |
| Jurys d'experts | 9 |
| Portes de mise en production | 14 |
| Personas de test | 200 |
| Juridictions avec repères juridiques | 37+ |
| Dépendances | 0 |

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
- Moteur de vitesse : trouve la fonction lente sur une vraie exécution, la réécrit plus vite et ne valide que si tous les cas enregistrés et de nouvelles entrées donnent les mêmes réponses et que le code est mesurablement plus rapide ; un hook renvoie les appels N+1 et les E/S bloquantes après chaque modification (`/ofa-speed`)
- Porte anti-slop pour l'UI et le code avec un détecteur de copier-coller qui impose la réutilisation (`/ofa-slop`)
- Cerveau de projet compatible Obsidian : graphe du code et vos préférences (`/ofa-brain`)
- Économie de tokens : on compresse ce que lit le modèle, jamais ce que vous recevez (`/ofa-squeeze`)
- Mode hackathon : pipeline minuté pour 48 heures, démo d'abord (`/ofa-hack`)
- Écart de mots-clés face aux concurrents (`/ofa-seo-gap`)
- Mise à jour automatique avec sources vérifiées (`/ofa-update`)
- Tout le pipeline ou une seule pièce : OFA ne charge que les fichiers utiles à la tâche (`/ofa-go` ou une seule commande)
- Quand quelque chose échoue, il vous pose une question avec des options, la recommandée en premier
- Style de sortie actif au début de chaque session ; skills compagnes installées automatiquement

## Sécurité

Les tests de sécurité ne visent que votre propre application ou une cible autorisée. Aucun secret dans le code, les logs ou les URL. Les sorties juridiques sont des conseils, pas l'avis d'un avocat.

Licence : MIT
