Tu travailles dans /home/hic/Documents/ARMSX2-master : le code d'ARMSX2 (émulateur PS2 sous GPLv3, fork de PCSX2). Je veux en faire une version Kreyol IA pour Android. Réponds-moi en français.

Fichiers fournis dans le dossier kreyol-ia/ :
- ht.json : traduction kreyòl complète (2 852 phrases, jamais testée dans l'application)
- ajout-kreyol.patch : ajoute la langue dans I18n.kt
- logo-kreyol-ia.png : mon logo (colibri, fond blanc, avec le texte KREYOL IA)

Commence par lire platforms/android/README.md et platforms/android/app/build.gradle.kts. Si le dossier n'est pas un dépôt git, fais un commit initial avant toute modification. Fais ensuite un commit par étape.

1. Kreyòl : copie ht.json dans platforms/android/app/src/main/assets/i18n/ht.json et applique le patch. Vérifie que le JSON est valide et que la langue apparaît dans la liste.
2. Identité : nom affiché "Kreyol IA Emu" (strings.xml), applicationId com.kreyolia.emu (propriété armsx2.applicationId, sans renommer le namespace). Crée les icônes mipmap, y compris l'icône adaptative, à partir du médaillon avec le colibri seulement : sans le texte, sans le badge IA s'il devient illisible, fond blanc retiré. Couleurs : bleu nuit, or, turquoise.
3. Mises à jour : désactive le système de mise à jour intégré (IN_APP_UPDATER et la permission REQUEST_INSTALL_PACKAGES), sinon l'application proposera d'installer l'ARMSX2 original.
4. Sécurité : RetroAchievementsHostOverrideReceiver est exporté sans permission. N'importe quelle application peut rediriger RetroAchievements vers un serveur local et recevoir le jeton ou le mot de passe. Retire-le de la version release, ou protège-le, et explique ton choix.
5. Discord : ne l'intègre pas. Compile sans le SDK Discord et masque la section Amis.
6. Licence : conserve les crédits PCSX2 et ARMSX2 et le fichier COPYING.GPLv3. Ajoute dans « À propos » que c'est une version modifiée par Kreyol IA, avec le lien vers le code source. N'ajoute aucun BIOS ni jeu.
7. Compilation : mon ordinateur est un petit portable, ne lance pas la compilation native en local. Prépare un workflow GitHub Actions qui produit un APK arm64 de test (variante githubDebug, NDK indiqué dans build.gradle.kts). Vérifie ce dont le workflow a besoin avant de l'écrire.

Demande-moi mon accord avant de créer un dépôt GitHub ou de pousser du code. À la fin, dis clairement ce qui a été vérifié et ce qui reste à tester sur un téléphone.
