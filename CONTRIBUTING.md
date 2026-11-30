# Contribuer à gestion-notes

## Branches (GitFlow)

- `main` : version publiée. On n'y touche que par une release ou un hotfix.

- `develop` : version en construction.

- `feature/<numéro>-<sujet>` ou `fix/<numéro>-<sujet>` : une branche par issue, créée depuis `develop`.

- `release/<version>` et `hotfix/<version>` : publication et correctifs.

Personne ne pousse directement sur `main` ni sur `develop`.

## Messages de commit

Format Conventional Commits : `type(portée): description`.

Types : feat, fix, docs, style, refactor, test, chore, ci.

Exemple : `feat(notes): moyenne pondérée`.

Un commit = une modification logique.

## Activer les hooks (obligatoire, une seule fois)

    git config core.hooksPath .githooks

Les hooks refusent les messages mal formés, les fichiers `.env`, les clés privées et les fichiers de plus de 5 Mo.

## Pull requests

1. Nettoyer sa branche avant la revue : `git rebase -i origin/develop`.

2. La PR vise `develop` et contient `Closes #<numéro>`.

3. Signaler l'usage d'une IA dans la description.

4. Au moins une approbation d'un autre membre, avec un vrai commentaire.

5. La CI doit être verte avant la fusion.

## Interdits

- `git push --force` sur une branche partagée (seulement `--force-with-lease` sur sa propre branche).

- Tout secret dans le dépôt.

