from pathlib import Path 
import re

from django.conf import settings
from django.shortcuts import render


# ============================================================
# DOSSIER PRINCIPAL DU COURS
# ============================================================

COURS_ROOT = Path(settings.MEDIA_ROOT) / (
    "Udemy - Les bases d'un backend en python avec FastAPI et PostgreSQL (2025)"
)


# ============================================================
# FONCTION POUR RÉCUPÉRER LE NUMÉRO AU DÉBUT DU NOM
# ============================================================

def numero(nom):
    """
    Récupère le premier nombre présent au début du nom.

    Exemples :
        "1 - Introduction" -> 1
        "8 - Authentification" -> 8
        "10 - JWT" -> 10
        "13 - Finitions" -> 13
    """

    resultat = re.match(r"^\s*(\d+)", nom)

    if resultat:
        return int(resultat.group(1))

    # Les dossiers/fichiers sans numéro seront placés à la fin
    return 999999


# ============================================================
# ACCUEIL
# ============================================================

def accueil(request):

    sections = []

    if COURS_ROOT.exists():

        # Récupérer tous les dossiers
        dossiers = [
            dossier
            for dossier in COURS_ROOT.iterdir()
            if dossier.is_dir()
        ]

        # Trier les dossiers par numéro
        dossiers.sort(
            key=lambda dossier: numero(dossier.name)
        )

        # Parcourir les sections
        for dossier in dossiers:

            # Récupérer les vidéos MP4
            videos = [
                video
                for video in dossier.iterdir()
                if video.is_file()
                and video.suffix.lower() == ".mp4"
            ]

            # Trier les vidéos par numéro
            videos.sort(
                key=lambda video: numero(video.name)
            )

            sections.append({
                "nom": dossier.name,
                "videos": videos,
                "nombre_videos": len(videos),
            })

    return render(
        request,
        "cours/accueil.html",
        {
            "sections": sections,
        }
    )


# ============================================================
# AFFICHER UNE SECTION
# ============================================================

def section(request, section_name):

    dossier = COURS_ROOT / section_name

    if not dossier.exists() or not dossier.is_dir():

        return render(
            request,
            "cours/404.html",
            status=404
        )

    # Récupérer les vidéos
    videos = [
        video
        for video in dossier.iterdir()
        if video.is_file()
        and video.suffix.lower() == ".mp4"
    ]

    # Trier les vidéos par numéro
    videos.sort(
        key=lambda video: numero(video.name)
    )

    return render(
        request,
        "cours/section.html",
        {
            "section": dossier.name,
            "videos": videos,
        }
    )

# ============================================================
# LECTURE D'UNE VIDÉO
# ============================================================

def video(request, section_name, video_name):

    dossier = COURS_ROOT / section_name

    video_path = dossier / video_name

    # Vérifier que la vidéo existe
    if not video_path.exists() or not video_path.is_file():

        return render(
            request,
            "cours/404.html",
            status=404
        )

    # Récupérer toutes les vidéos du même dossier
    videos = [
        video
        for video in dossier.iterdir()
        if video.is_file()
        and video.suffix.lower() == ".mp4"
    ]

    # Trier les vidéos par numéro
    videos.sort(
        key=lambda video: numero(video.name)
    )

    return render(
        request,
        "cours/video.html",
        {
            "section": dossier.name,
            "video": video_path,
            "videos": videos,
            "video_actuelle": video_path.name,
        }
    )