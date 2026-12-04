# Campagne Parcours citoyen — prête à réviser, non activée

Dossier de production du 4 décembre 2026. **Aucune campagne payante n'a été créée ni activée.** Aucun accès Google Ads authentifié n'était disponible ; le plafond strict de 50 € ne peut pas être garanti par un simple budget moyen de 5 €/jour sur une campagne App.

## Livrables

- 24 images PNG : six concepts × quatre formats dans `images/`.
- 9 vidéos MP4 : trois messages × horizontal, carré et vertical dans `videos/`.
- Sources éditables et captures réelles : `editable-sources/` ; relancer `python3 editable-sources/render.py` sur un système doté de Python/Pillow et FFmpeg Flatpak KDE 6.11. Le script peut être adapté à un FFmpeg système.
- Landing page responsive et quiz de démonstration : `landing-page/index.html`. Elle est préparée mais non publiée. Adapter l'URL canonique à la vraie URL de déploiement.
- Copies : `ad-copy.json` ; configuration en pause : `google-ads-config.json` ; mots-clés éditoriaux : `keywords.csv`.
- Analyse : `campaign-strategy.md`, `competitor-analysis.md` ; suivi : `reports/daily-template.csv` ; provenance : `licenses/README.md`.

## Mise en ligne contrôlée

1. Vérifier les droits sur les captures et l'identité AUDELA/developer dans Play Console.
2. Publier les vidéos sur une chaîne YouTube contrôlée en mode non répertorié, si nécessaire pour les assets Google Ads.
3. Créer une seule campagne App Android en **pause**, importer les titres, descriptions et assets compatibles. Le format image 1080×1920 est destiné aux stories/placements compatibles et n'est pas listé parmi les formats image App campaign principaux par Google.
4. Confirmer l'installation Google Play comme conversion et contrôler les dates.
5. Ne pas activer sans mécanisme attesté de plafond total ferme à 50 €.

## Références

Voir `campaign-strategy.md` pour les sources officielles et la limite budgétaire. Les créatifs ne promettent pas la réussite et précisent le caractère indépendant de l'application.
