# Le Comptoir — consignes pour l'agent

Application Django de carte de fidélité pour un café (cours 8INF228, UQAC). Le projet grandit devoir après devoir : les énoncés sont dans `docs/enonces/` (`devoir1.md`, `devoir2.md`, `devoir3.md`). **L'énoncé du devoir en cours est la seule source des exigences.**

## Façon de travailler

- **Les besoins d'abord, le plan ensuite, le code en dernier.** Pour chaque devoir : lister les exigences, les zones grises et les questions ; attendre mes décisions ; proposer un plan par petites étapes ; attendre mon accord.
- **Ne tranche jamais une zone grise toi-même.** Présente 2 ou 3 options avec ce que chacune coûte, puis demande. Mes décisions vont dans un ADR (`docs/adr/`, gabarit de Nygard), jamais seulement dans le code.
- **Rien de ce qui n'est pas demandé.** Pas de paiement (jamais), pas d'API, pas d'application supplémentaire, pas de dépendance nouvelle sans me le demander. Si une idée te semble utile, propose-la et explique ce qu'elle coûte.
- **Petites étapes.** Une étape = un changement cohérent + ses tests + un commit.
- **Prouve, n'affirme pas.** « Ça marche » veut dire : tu as lancé la commande et tu montres la sortie.

## Architecture

- Une seule application Django : `loyalty`. Les vues sont minces ; **les règles d'affaires vivent dans `loyalty/services.py`** (couche de services). Les gabarits n'en contiennent aucune.
- Les permissions sont vérifiées **côté serveur**, jamais seulement dans l'affichage.
- Configuration **par variables d'environnement** (`.env.example` documente chacune). Aucun secret dans le dépôt, jamais.

## Code

- Python 3.13, Django, dépendances gérées avec **uv** (`pyproject.toml`, `uv.lock`).
- Code, identifiants et commentaires de code **en anglais** ; documentation et messages à l'utilisateur **en français**.
- Formatage et analyse : `uv run ruff format .` puis `uv run ruff check .`.

## Tests et définition de « terminé »

- Tests avec **pytest** et pytest-django : `uv run pytest`. Chaque règle d'affaires et chaque zone grise tranchée a son test.
- **Ne modifie jamais un test existant pour le faire passer** sans me le dire et m'expliquer pourquoi la règle a changé.
- Une étape est terminée quand : `uv run pytest` passe, `uv run python manage.py makemigrations --check --dry-run` ne trouve rien, et ruff ne signale rien.

## Base de données et migrations

- **Ne modifie ni ne supprime jamais une migration déjà livrée** (présente dans une étiquette `v*`). Pour changer le schéma : une nouvelle migration. Pour transformer les données : une migration de données.
- Après chaque changement de modèle, vérifie qu'une base de la version précédente se met à jour **sans perte** (commande `balances` à partir du devoir 2).

## Git et GitHub

- Commits courts, messages en français, à l'impératif.
- **Les étiquettes (`v1.0.0`…) et les fusions dans `main` sont faites par moi.** Ne pousse pas sur `main` ; travaille sur une branche et ouvre une *pull request* avec `gh` quand je le demande.

## Documentation à tenir à jour

- `README.md` : installation à suivre **à la lettre** sur une machine propre, comptes de démonstration, commande des tests.
- `docs/conception.md` : modèle de domaine, décisions, et la section « Ce que nous savons fragile ».
- `AI-USAGE.md` : une section par devoir — ce que l'IA a produit, ce que j'ai **refusé ou corrigé**, et pourquoi.
