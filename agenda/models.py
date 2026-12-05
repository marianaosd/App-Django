from django.db import models


class Profissional(models.Model):
    nome = models.CharField(max_length=120)
    especialidade = models.CharField(max_length=100)
    registro_conselho = models.CharField(max_length=40, blank=True)

    def __str__(self):
        return self.nome


class Paciente(models.Model):
    nome = models.CharField(max_length=120)

    def __str__(self):
        return self.nome


class Consulta(models.Model):
    class Status(models.TextChoices):
        AGENDADO = "Agendado", "Agendada"
        CONCLUIDO = "Concluido", "Concluída"
        CANCELADO = "Cancelado", "Cancelada"

    profissional = models.ForeignKey(
        Profissional, on_delete=models.PROTECT, related_name="consultas"
    )
    paciente = models.ForeignKey(Paciente, on_delete=models.PROTECT)
    clinica = models.CharField(max_length=120)
    data_consulta = models.DateField()
    horario_inicio = models.TimeField()
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.AGENDADO
    )

    class Meta:
        ordering = ["data_consulta", "horario_inicio"]
        constraints = [
            models.UniqueConstraint(
                fields=["profissional", "data_consulta", "horario_inicio"],
                name="consulta_horario_unico_profissional",
            )
        ]

    def __str__(self):
        return f"{self.paciente} - {self.data_consulta} {self.horario_inicio}"
