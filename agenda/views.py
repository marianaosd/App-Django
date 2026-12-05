from datetime import date, timedelta

from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.utils import timezone

from .models import Consulta, Profissional


def inicio(request):
    return redirect("agenda_profissional")


def agenda_profissional(request):
    data_param = request.GET.get("data")
    if data_param:
        try:
            if len(data_param) != 10 or data_param[4] != "-" or data_param[7] != "-":
                raise ValueError
            data_selecionada = date.fromisoformat(data_param)
        except ValueError:
            return HttpResponseBadRequest("Data inválida. Use AAAA-MM-DD.")
    else:
        data_selecionada = timezone.localdate()

    profissional = Profissional.objects.order_by("id").first()
    consultas = (
        Consulta.objects.filter(
            profissional=profissional, data_consulta=data_selecionada
        )
        .select_related("paciente")
        .order_by("horario_inicio")
        if profissional
        else Consulta.objects.none()
    )

    return render(
        request,
        "agenda/agenda_profissional.html",
        {
            "profissional": profissional,
            "consultas": consultas,
            "data_selecionada": data_selecionada,
            "data_anterior": (
                (data_selecionada - timedelta(days=1)).isoformat()
                if data_selecionada > date.min else None
            ),
            "data_proxima": (
                (data_selecionada + timedelta(days=1)).isoformat()
                if data_selecionada < date.max else None
            ),
            "hoje": timezone.localdate(),
        },
    )
