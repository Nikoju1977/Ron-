# RON — OpenJarvis et Code Mode Pro Cloud

## OpenJarvis (local)
Source officielle : https://github.com/open-jarvis/OpenJarvis (Apache-2.0).
Installation : https://open-jarvis.github.io/OpenJarvis/getting-started/installation/
Suivre la procédure officielle et contrôler les scripts avant exécution. Sur une machine équipée d'Ollama, choisir un modèle déjà installé adapté à la RAM.
Générer une clé locale via `jarvis auth generate-key` conformément à la documentation OpenJarvis ; configurer OPENJARVIS_API_KEY ou server.auth.api_key avant le démarrage.
```sh
jarvis serve --host 127.0.0.1 --port 8765 --engine ollama --model NOM_DU_MODELE_INSTALLE --agent simple
```
Dans RON Présence : Réglages > OpenJarvis ; saisir le jeton local, actualiser le catalogue, choisir le modèle puis Enregistrer et tester. Le mode simple évite une double orchestration : RON conserve ses propres agents. Le serveur doit être accessible au navigateur. La source officielle `src/openjarvis/server/app.py` documente la variable `OPENJARVIS_CORS_ORIGINS` ; son réglage est indispensable pour la PWA distante. Ne pas exposer le port sur Internet ; la PWA sur téléphone ne peut pas accéder au loopback du PC. Pas d'installation automatique, pas de fork créé par cette intégration. Le mode zéro euro suppose que le serveur OpenJarvis utilise réellement un moteur local.

## Code Mode Pro Cloud
Réglages > Code Mode Pro Cloud : indiquer un dépôt public Studio Niko et une mission non confidentielle. Cocher l'accord puis ouvrir AutoCoder. Le fragment de l'URL transmet uniquement le dépôt et la mission ; le récepteur est déployé sur la branche principale d'AutoCoder (PR #27). Ne jamais placer un secret dans le fragment. Le récepteur efface le fragment après lecture, préremplit les champs, conserve le budget économique et désactive tout consentement. Sélectionner les fichiers, vérifier le jeton et le fournisseur, autoriser puis lancer dans AutoCoder. Les appels peuvent consommer un quota ou être facturés. Pas d'exécution ou de publication automatique par RON.

## Validation
Les 17 suites de régression, Chrome, Chromium et WebKit ont réussi sur la PR #30. Le site public a été vérifié sur le commit ae086b83cfa5ad060d99104568e463debde0b2d4. Aucun appel de génération OpenJarvis ni fournisseur cloud réel n'est établi par ces tests. Les propositions restent soumises à revue et tests.

## Configuration Windows (PowerShell)
Après installation officielle d'OpenJarvis et Ollama, dans le terminal qui lancera le serveur :

```powershell
$env:OPENJARVIS_API_KEY = (jarvis auth generate-key)
$env:OPENJARVIS_CORS_ORIGINS = "https://nikoju1977.github.io"
jarvis config set analytics.enabled false
ollama list
# Remplacer NOM_DU_MODELE_INSTALLE par un identifiant local de la liste.
jarvis serve --host 127.0.0.1 --port 8765 --engine ollama --model NOM_DU_MODELE_INSTALLE --agent simple
```
Ne pas utiliser d'origine générique ni exposer le port. OpenJarvis documente un repli automatique de moteur : n'activer ni clé ni fournisseur cloud et désactiver les fonctions de recherche de spécifications/enseignant cloud dans la configuration locale si présentes. Le choix du moteur seul ne garantit pas une facturation nulle. Le navigateur peut demander une permission d'accès au réseau local.

Dans un second terminal, depuis un clone RON :

```powershell
python ron-tools/check-openjarvis.py
# Une fois les fournisseurs cloud désactivés et le modèle local confirmé :
python ron-tools/check-openjarvis.py --generate --model NOM_DU_MODELE_INSTALLE
```
Le script demande la clé locale de manière masquée si elle est absente de l'environnement. Il contrôle le refus d'une requête anonyme, le CORS, le catalogue authentifié et, uniquement avec --generate, une réponse réelle. Il ne prouve pas l'absence de coût côté serveur ni la qualité sémantique du modèle. La clé ne doit jamais être envoyée dans un ticket ni dans un chat.

Sources : https://github.com/open-jarvis/OpenJarvis/blob/main/src/openjarvis/server/app.py ; https://open-jarvis.github.io/OpenJarvis/getting-started/configuration/ .

## Outils natifs et mémoire OpenJarvis dans RON

Dans Réglages > OpenJarvis · outils et mémoire locale, sélectionner d’abord et enregistrer le moteur OpenJarvis authentifié. Trois opérations natives sont disponibles : état (`GET /v1/memory/stats`), recherche (`POST /v1/memory/search`), enregistrement (`POST /v1/memory/store`). Le consentement est demandé pour chaque clic, aucun historique n'est transmis automatiquement. Les résultats sont affichés comme texte, jamais exécutés ni injectés dans le modèle. La note est conservée dans la mémoire du serveur ; ne pas y déposer de secret. La configuration mémoire et la version d'OpenJarvis peuvent rendre ces routes indisponibles. Aucun accès réseau distant ni redirection n’est accepté par ce module.

Pour tester le calculateur et l'orchestrateur **nativement sur la machine locale**, utiliser le CLI officiel après avoir vérifié que le moteur est local et les fournisseurs cloud désactivés :

```sh
jarvis ask --agent orchestrator --tools calculator,think "Calcule 137 * 42"
```

L'usage normal de RON reste sur l'agent simple. Pour une installation OpenJarvis dédiée aux outils natifs, la configuration officielle permet de limiter les outils (`[tools] enabled = ["calculator", "think"]` selon la version ; vérifier le format dans la documentation de la version installée avant de modifier). Ne pas remplacer une configuration existante sans sauvegarde. Ne pas activer shell_exec, file_write, HTTP arbitraire ou MCP tiers sans contrôle des permissions. Une réponse du modèle ne prouve pas qu'un outil a été exécuté : vérifier ses traces natives. L'activation du profil orchestrateur dans RON n'est pas incluse dans ce lot.

Sources : https://open-jarvis.github.io/OpenJarvis/user-guide/tools/ ; https://github.com/open-jarvis/OpenJarvis/blob/main/src/openjarvis/server/api_routes.py ; https://github.com/open-jarvis/OpenJarvis/blob/main/src/openjarvis/cli/serve.py .
