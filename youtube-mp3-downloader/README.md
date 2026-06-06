# YouTube → MP3 downloader

Petit script en ligne de commande qui télécharge la piste audio d'une vidéo
(ou playlist) YouTube, la convertit en MP3 et la range dans un dossier de
ton choix.

Basé sur [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) pour le téléchargement
et `ffmpeg` pour la conversion en MP3.

## Installation

```bash
cd youtube-mp3-downloader
python3 -m venv .venv && source .venv/bin/activate   # optionnel mais conseillé
pip install -r requirements.txt
```

`requirements.txt` installe `yt-dlp` ainsi que `imageio-ffmpeg`, qui fournit
un binaire `ffmpeg` prêt à l'emploi si tu n'en as pas déjà un sur ta machine.
Si `ffmpeg` est déjà installé sur le système (`ffmpeg -version` fonctionne),
le script l'utilisera en priorité.

## Utilisation

```bash
python3 download_mp3.py "https://www.youtube.com/watch?v=XXXXXXXXXXX"
```

Par défaut, les MP3 sont enregistrés dans `~/Music/YouTube` (le dossier est
créé automatiquement s'il n'existe pas).

### Choisir le dossier de destination

```bash
python3 download_mp3.py "https://youtu.be/XXXXXXXXXXX" -o "/chemin/vers/ma/musique"
```

Tu peux aussi fixer un dossier par défaut une fois pour toutes via la
variable d'environnement `YTMP3_OUTPUT_DIR` :

```bash
export YTMP3_OUTPUT_DIR="/chemin/vers/ma/musique"
python3 download_mp3.py "https://youtu.be/XXXXXXXXXXX"
```

### Autres options

```bash
# Qualité MP3 (kbps) — par défaut 192
python3 download_mp3.py "<url>" -q 320

# Télécharger toute une playlist (par défaut, seule la vidéo liée est prise)
python3 download_mp3.py "<url-de-playlist>" --playlist

# Plusieurs liens d'un coup
python3 download_mp3.py "<url-1>" "<url-2>" "<url-3>"
```

Les fichiers sont nommés d'après le titre de la vidéo et les métadonnées
(titre, auteur, etc.) sont intégrées au MP3.

## Notes

- Respecte les droits d'auteur : ne télécharge que du contenu pour lequel tu
  as l'autorisation (musique libre de droits, tes propres morceaux, contenu
  sous licence permettant le téléchargement, etc.).
- Si YouTube change son site, `yt-dlp` peut nécessiter une mise à jour :
  `pip install -U yt-dlp`.
