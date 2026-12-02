# RON — export vocal local Pocket TTS

Alternative à OmniVoice : les poids OmniVoice sont signalés non commerciaux. Pocket TTS (Kyutai) : code MIT, poids CC BY 4.0, attribution requise. Voix française Estelle : source developpeuse-3.wav, collection unmute-prod-website (CC0 selon la fiche des voix). Ne pas utiliser les collections non commerciales ni cloner de voix sans consentement.

Sources :
- https://github.com/kyutai-labs/pocket-tts
- https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- https://huggingface.co/kyutai/tts-voices/blob/main/README.md
- https://huggingface.co/kyutai/tts-voices/blob/main/unmute-prod-website/developpeuse-3.wav
- https://creativecommons.org/licenses/by/4.0/

Installer volontairement une version compatible de Pocket TTS (binaire officiel ou pip, voir le dépôt). Initialiser le cache avec le modèle français et Estelle, après vérification de la licence et des conditions de la version installée :

```sh
pocket-tts generate --language french --voice estelle --text "Bonjour, je suis RON."
```

Le téléchargement initial des modèles/voix peut nécessiter Internet. Le script RON exige ensuite le cache hors ligne (HF_HUB_OFFLINE=1; ce paramètre n'est pas un pare-feu). Aucune API payante. Limite de 3000 caractères par export, un processus à la fois par invocation, délai maximal 180 s, sortie WAV sans écrasement.

```sh
node ron-tools/pocket-voice.mjs narration.wav < texte.txt
```

Sous PowerShell : Get-Content -Raw texte.txt | node ron-tools/pocket-voice.mjs narration.wav (UTF-8). Le texte est transmis en argument au processus local et peut être visible par les autres processus autorisés sur la machine. Ne pas traiter de secrets sur un poste partagé. Le fichier WAV est contrôlé par taille et signature seulement, pas écouté ni validé acoustiquement.

Le module est un outil compagnon CLI, pas encore connecté au bouton vocal de la PWA. La synthèse navigateur existante reste inchangée. Aucun modèle ou binaire inclus dans le dépôt. Tests simulés : node --test ron-tests/pocket-voice.test.mjs. Qualité, vitesse, mémoire sur PC 4 Go et exécution réelle restent à vérifier.
