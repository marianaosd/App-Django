from datetime import time, timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from agenda.models import Consulta, Paciente, Profissional


class Command(BaseCommand):
    help = "Cria profissional, pacientes e consultas fictícias para demonstrar a agenda."

    def handle(self, *args, **options):
        profissional, _ = Profissional.objects.get_or_create(
            nome="Dr. Rafael Mendes",
            defaults={
                "especialidade": "Clínica Geral",
                "registro_conselho": "CRM 142889/PE",
            },
        )
        hoje = timezone.localdate()
        exemplos = [
            ("Marina Oliveira", hoje, time(9, 0), "Clínica Boa Vida", Consulta.Status.AGENDADO),
            ("Carlos Ferreira", hoje, time(11, 30), "Clínica Boa Vida", Consulta.Status.AGENDADO),
            ("Ana Beatriz Lima", hoje, time(14, 0), "Unidade Centro", Consulta.Status.CONCLUIDO),
            ("João Santos", hoje + timedelta(days=1), time(10, 0), "Unidade Centro", Consulta.Status.AGENDADO),
        ]

        for nome, data, horario, clinica, status in exemplos:
            paciente, _ = Paciente.objects.get_or_create(nome=nome)
            Consulta.objects.get_or_create(
                profissional=profissional,
                data_consulta=data,
                horario_inicio=horario,
                defaults={
                    "paciente": paciente,
                    "clinica": clinica,
                    "status": status,
                },
            )

        self.stdout.write(self.style.SUCCESS("Dados fictícios criados. Abra /profissional/agenda/."))
