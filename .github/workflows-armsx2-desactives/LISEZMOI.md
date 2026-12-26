# Workflows ARMSX2 d'origine (désactivés)

GitHub n'exécute que les fichiers placés dans `.github/workflows/`. Ces workflows d'ARMSX2
(build quotidien, releases signées, builds Windows/macOS/Linux/iOS) ont été déplacés ici pour ne
pas tourner sur le dépôt Kreyol IA : ils demandent des secrets de signature ARMSX2 et des runners
macOS/ARM, et le build quotidien échouerait chaque jour.

Le seul workflow actif est `.github/workflows/kreyolia-android.yml`.
Pour réactiver l'un d'eux, remettez-le dans `.github/workflows/` (avec le dossier `scripts/`).
