from django.contrib import admin

from .models import Consulta, Paciente, Profissional


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ("nome", "especialidade", "registro_conselho")
    search_fields = ("nome", "especialidade")


@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    search_fields = ("nome",)


@admin.register(Consulta)
class ConsultaAdmin(admin.ModelAdmin):
    list_display = (
        "data_consulta", "horario_inicio", "paciente", "profissional", "clinica", "status"
    )
    list_filter = ("data_consulta", "status", "profissional")
    search_fields = ("paciente__nome", "profissional__nome", "clinica")
