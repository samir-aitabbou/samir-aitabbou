# Profile cards — setup

The cards in `assets/generated/` are rebuilt every day by `.github/workflows/profile-cards.yml`,
which runs `scripts/build_profile_cards.py` against the GitHub GraphQL API.

## Include private repositories

1. Create a classic personal access token: **Settings → Developer settings → Personal access tokens → Tokens (classic)**,
   scopes `repo` and `read:user`, expiration of your choice (renew it before it expires).
2. In this repository: **Settings → Secrets and variables → Actions → New repository secret**,
   name `PROFILE_STATS_TOKEN`, value the token.
3. Optional, for private contributions in the activity heatmap:
   **Settings → Public profile → Contributions & activity → Include private contributions on my profile**.

Without the secret the workflow falls back to its own token and shows public data only.
Private repositories are only counted: their names never appear in the cards.

## Change the featured repositories

Edit `FEATURED` at the top of `scripts/build_profile_cards.py` and the matching `<picture>` blocks in `README.md`.

## Run it now

**Actions → Update profile cards → Run workflow.**
