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

Les deux dernières lignes installent aussi la skill dans Codex, Gemini CLI, Cursor, GitHub Copilot et OpenCode s'ils sont installés. Pour Claude web ou bureau, ChatGPT, Gemini ou toute autre IA de chat : collez cette ligne dans le chat : `install this skill https://github.com/mayureshkhamkar16-arch/one-for-all`. L'IA installe la skill elle-même ; vous n'avez rien à télécharger.

Tapez ensuite `/ofa-go <votre idée>`. Aucune connaissance en code nécessaire : écrivez-la approximativement, dans votre langue, ou collez la transcription d'un message vocal.

Le style de sortie (ADHD + ponytail + caveman) s'active au début de chaque session, et l'installateur ajoute de lui-même les skills compagnes ponytail, caveman et i-have-adhd. Pour désactiver : `OFA_NO_COMPANIONS=1`.

## Ce qu'il contient

| Quoi | Nombre |
|---|---:|
| Agents spécialistes | 85 |
| Commandes slash | 106 |
| Packs de référence (chargés seulement au besoin) | 90 |
| Jurys d'experts | 9 |
| Portes de mise en production | 14 |
| Personas de test | 200 |
| Juridictions avec repères juridiques | 37+ |
| Dépendances | 0 |

## Le pipeline

1. Entrée : toute langue ; voix ou vidéo converties en texte
2. Affiner : le prompt brouillon devient une ébauche de brief, sans questions pour l'instant
3. Recherche : concurrents, tendances, écart de mots-clés, vérification juridique ; puis un seul message avec toutes les questions ouvertes, chacune avec une réponse recommandée (répondez, "yes" ou passez)
4. Plan : architecture, UML, carte des fichiers, revu par un critique
5. Design : une direction, de vraies paires de polices, vérifié contre la liste des signes d'IA ; critique 98/100, jury 9,8/10
6. Construction : tests d'abord pour paiements, auth et données ; slop-guard après chaque écriture
7. Vérification : 14 portes de release, l'essaim de 200 personas et correction automatique ; avant le lancement, un audit de sécurité et une vérification vie privée et juridique (`/ofa-prelaunch`)
8. Livraison : déploiement, variables d'environnement, runbook, conseils juridiques
9. Apprentissage : décisions et erreurs gardées dans le cerveau du projet

## Nouveautés de la 3.6

- Questions une seule fois : après la recherche, toutes les questions dans un message avec réponses recommandées ; vous répondez, dites "yes" ou passez, et rien n'est redemandé
- Passation en direct : `.ofa/handoff.md` est mis à jour après chaque réponse sans jetons du modèle, pour qu'une session nouvelle ou compactée reprenne sans relire le chat ; dans les IA de chat, `/ofa-handoff`
- Audit avant lancement : sécurité en 4 étapes plus vérification vie privée, droit de la consommation et risque de procès, avec le droit actuel de chaque pays vérifié en direct sur les sources officielles (`/ofa-prelaunch`)
- Exigence de design relevée : critique 98/100, jury 9,8/10 et une bibliothèque d'environ 150 sources de design par couche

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
