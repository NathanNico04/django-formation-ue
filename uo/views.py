from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from uo.models import *
from uo.forms import *


# /about (question 2)
def about(request):
    return render(request, "uo/about.html")


def formation(request, formation_id):
    formation = Formation.objects.get(pk=formation_id)
    ues = UE.objects.filter(formations=formation)
    return render(
        request,
        "uo/formation.html",
        {"formation": formation, "ues": ues},
    )


def ue(request, ue_id):
    ue = get_object_or_404(UE, pk=ue_id)
    formations = ue.formations.all()
    return render(request, "uo/ue.html", {"ue": ue, "formations": formations})


def all_formation(request):
    formations = Formation.objects.all()
    return render(request, "uo/all_formation.html", {"all_formation": formations})


def all_ue(request):
    ues = UE.objects.all()
    responsables = User.objects.filter(ue_responsables__isnull=False).distinct()
    return render(
        request,
        "uo/all_ue.html",
        {"all_ue": ues, "responsables": responsables},
    )


@login_required
def new_ue(request):
    if not Formation.objects.filter(responsable=request.user).exists():
        return redirect("all_ue")
    if request.method == "POST":
        form = UEForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("all_ue")  # Redirige vers la liste des UE après l'ajout
    else:
        form = UEForm()
    return render(request, "uo/new_ue.html", {"form": form})


def index(request):
    return render(request, "uo/index.html")


@login_required
def edit_ue(request, ue_id):
    ue = get_object_or_404(UE, pk=ue_id)
    user_is_responsible = ue.responsables.filter(pk=request.user.pk).exists()
    user_is_formation_responsible = ue.formations.filter(
        responsable=request.user
    ).exists()

    if not (user_is_responsible or user_is_formation_responsible):
        return redirect("all_ue")

    if request.method == "POST":
        form = UEForm(request.POST, instance=ue)
        if form.is_valid():
            form.save()
            return redirect("ue", ue_id=ue_id)
    else:
        form = UEForm(instance=ue)
    return render(request, "uo/edit_ue.html", {"form": form, "ue": ue})


@login_required
def delete_ue(request, ue_id):
    ue = get_object_or_404(UE, pk=ue_id)
    user_is_formation_responsible = ue.formations.filter(
        responsable=request.user
    ).exists()
    if not user_is_formation_responsible:
        return redirect("all_ue")
    if request.method == "POST":
        ue.delete()
        return redirect("all_ue")
    return render(request, "uo/delete_ue.html", {"ue": ue})


@login_required
def details(request, formation_id):
    formation = get_object_or_404(Formation, pk=formation_id)

    if request.user != formation.responsable:
        return redirect("index")  # Redirige si l'utilisateur n'est pas le responsable

    ues = formation.ues.all()
    total_cm = sum(ue.cm for ue in ues)
    total_td = sum(ue.td for ue in ues)
    total_tp = sum(ue.tp for ue in ues)
    total_ects = sum(ue.credits for ue in ues)

    # Calcul du volume total en heures équivalent TD
    total_heures_equiv_td = total_cm * 1.5 + total_td + total_tp

    # Liste des responsables d'UE, triée par ordre alphabétique de nom
    responsables = sorted(
        {responsable for ue in ues for responsable in ue.responsables.all()},
        key=lambda user: user.last_name,
    )

    context = {
        "formation": formation,
        "total_ue": ues.count(),
        "responsables": responsables,
        "total_cm": total_cm,
        "total_td": total_td,
        "total_tp": total_tp,
        "total_heures_equiv_td": total_heures_equiv_td,
        "total_ects": total_ects,
    }

    return render(request, "uo/details.html", context)
