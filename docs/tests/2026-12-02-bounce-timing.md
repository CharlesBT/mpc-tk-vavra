# Correction du timing du bounce de Vavra à 4 096 trames

La branche de travail part de `44e2301`. Les WAV, projets et journaux bruts restent dans l’archive locale. Le [rapport A/B précédent](2026-12-02-engine-ab.md) documente la lecture après réouverture, sources coupées, pour ses deux binaires.

Essais du 2 décembre 2026 sur MPC One Gen 2, MPC OS 3.10.1.12, Gearmulator 2.2.28, ARM64 Release. Binaire d’essai SHA-256 `622b66f7a2e21fc3ff116f77983d673ce6991135055bdbbf9e3a9a77ffc709e2`. Cinq copies du projet à deux pistes, quatre mesures, 120 BPM. Empreinte de la fixture `cff6134b25b892560d5364f10716e3afc604f17b665961108cb0586871778991`.

Les notes MIDI arrivent aux mêmes positions dans les prises décalées. La première correction a borné l’avance du DSP pendant les attentes entre le 68k et le DSP, qui laissaient auparavant le DSP avancer sans limite. Cette correction a stabilisé les trois attaques après le début du rendu, avec 56 trames d’écart au maximum. Le départ de certaines prises variait encore jusqu’à 200 trames. Comparaison après la première correction (`../timing-fix/rapport.md`)

Le bref rendu silencieux qui précède le bounce constate quand les files MIDI sont vides. Le firmware peut encore traiter des commandes déjà lues et transmettre des lots au DSP. La seconde correction abaisse à quatre trames le seuil d’avance du DSP en rendu accéléré et ajoute 2 048 trames de préambule avant le démarrage de l’horloge du rendu, après la vidange MIDI. Le préambule est calculé hors du fichier rendu. La publication de l’état audio est synchronisée avec l’attente du 68k.

Pour chaque attaque, la série doit respecter **strictement moins de 2,90 ms** à la fois entre prises et par rapport au WAV 32 768 de référence. Les quatre attaques, le format stéréo 24 bits à 44,1 kHz, la durée de huit secondes et l’absence de trames manquantes sont également contrôlés.

## Cinq bounces dans l’Arrangeur

| WAV | Attaque 1 | Attaque 2 | Attaque 3 | Attaque 4 |
| --- | ---: | ---: | ---: | ---: |
| Référence 32 768 (`../arranger/standard-1.wav`) | 1 289 | 1 297 | 1 305 | 1 297 |
| Prise 01 (`prise-01.wav`) | 1 337 | 1 297 | 1 337 | 1 297 |
| Prise 02 (`prise-02.wav`) | 1 305 | 1 297 | 1 305 | 1 297 |
| Prise 03 (`prise-03.wav`) | 1 313 | 1 337 | 1 297 | 1 289 |
| Prise 04 (`prise-04.wav`) | 1 289 | 1 297 | 1 305 | 1 297 |
| Prise 05 (`prise-05.wav`) | 1 297 | 1 289 | 1 297 | 1 337 |
| Dispersion des cinq prises, en trames | 48 | 48 | 40 | 48 |

Les mesures sont en trames après les positions MIDI nominales à 0, 2, 4 et 6 secondes. La dispersion maximale et l’écart maximal à la référence sont tous deux de **48 trames (1,09 ms)**. Les mesures d’attaque sont identiques aux seuils −70, −60 et −50 dBFS. Les cinq projets sauvegardés placent le clip au tick zéro. Les deux instances signalent zéro événement en retard, événement perdu et trame manquante pour chaque rendu. Le plus long passage sous −90 dBFS simultanément sur les deux canaux dans les notes tenues échantillonnées est de deux trames. Mesures des WAV et des projets (`analyse-wav.txt`) · Comparaison des seuils (`comparaison.txt`) · Trace de la dernière prise (`../arranger/timing-v2-05.log`)

## Vérification du build

Le banc VST embarqué a validé le moteur, le test RAM à 4 096 trames, le bounce explicite et automatique à 44,1 et 48 kHz, ainsi que le retour au jeu direct après annulation. Le build ARM64 reconfiguré sans valeur explicite pour `VAVRA_SMALL_DSP_RINGS` sélectionne 4 096 trames et reproduit le SHA-256 du binaire testé. La configuration `OFF` sélectionne les grands tampons. Le binaire installé avant les essais a été restauré et vérifié par SHA-256. Banc embarqué (`banc.log`) · Vérification du build (`default-build.log`) · Restauration (`restauration.log`)

| Cas | Statut | Périmètre |
| --- | --- | --- |
| AUD-03 / AUD-04 | Pass | Banc VST embarqué et cinq rendus de l’Arrangeur à 44,1 kHz dans la tolérance. |
| AUD-05 | Non exécuté intégralement | Clip au tick zéro dans les projets sauvegardés. La lecture source coupée après réouverture reste à vérifier avec ce binaire corrigé. |
| AUD-06 | Non exécuté | La soustraction échantillon par échantillon entre temps réel et bounce reste à faire. |
