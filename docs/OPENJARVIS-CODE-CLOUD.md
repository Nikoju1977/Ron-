# RON — OpenJarvis et Code Mode Pro Cloud

## OpenJarvis (local)
Source officielle : https://github.com/open-jarvis/OpenJarvis (Apache-2.0).
Installation : https://open-jarvis.github.io/OpenJarvis/getting-started/installation/
Suivre la procédure officielle et contrôler les scripts avant exécution. Sur une machine équipée d'Ollama, choisir un modèle déjà installé adapté à la RAM.
Générer une clé locale via `jarvis auth generate-key` conformément à la documentation OpenJarvis ; configurer OPENJARVIS_API_KEY ou server.auth.api_key avant le démarrage.
```sh
jarvis serve --host 127.0.0.1 --port 8765 --engine ollama --model NOM_DU_MODELE_INSTALLE --agent simple
```
Dans RON Présence : Réglages > OpenJarvis ; saisir le jeton local, actualiser le catalogue, choisir le modèle puis Enregistrer et tester. Le mode simple évite une double orchestration : RON conserve ses propres agents. Le serveur doit être accessible au navigateur, avec les autorisations CORS appropriées. Ne pas exposer le port sur Internet ; la PWA sur téléphone ne peut pas accéder au loopback du PC. Pas d'installation automatique, pas de fork créé par cette intégration. Le mode zéro euro suppose que le serveur OpenJarvis utilise réellement un moteur local.

## Code Mode Pro Cloud
Réglages > Code Mode Pro Cloud : indiquer un dépôt public Studio Niko et une mission non confidentielle. Cocher l'accord puis ouvrir AutoCoder. Le fragment de l'URL transmet uniquement le dépôt et la mission ; le récepteur doit être déployé (branche upgrade/ron-cloud-handoff d'AutoCoder). Ne jamais placer un secret dans le fragment. Le récepteur efface le fragment après lecture, préremplit les champs, conserve le budget économique et désactive tout consentement. Sélectionner les fichiers, vérifier le jeton et le fournisseur, autoriser puis lancer dans AutoCoder. Les appels peuvent consommer un quota ou être facturés. Pas d'exécution ou de publication automatique par RON.

## Validation
Tests de régression à exécuter dans la CI ; aucun appel OpenJarvis ni fournisseur cloud réel n'est établi par les commits. Les propositions restent soumises à revue et tests.
