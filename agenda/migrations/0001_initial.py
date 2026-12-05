from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Paciente",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome", models.CharField(max_length=120)),
            ],
        ),
        migrations.CreateModel(
            name="Profissional",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nome", models.CharField(max_length=120)),
                ("especialidade", models.CharField(max_length=100)),
                ("registro_conselho", models.CharField(blank=True, max_length=40)),
            ],
        ),
        migrations.CreateModel(
            name="Consulta",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("clinica", models.CharField(max_length=120)),
                ("data_consulta", models.DateField()),
                ("horario_inicio", models.TimeField()),
                ("status", models.CharField(choices=[("Agendado", "Agendada"), ("Concluido", "Concluída"), ("Cancelado", "Cancelada")], default="Agendado", max_length=10)),
                ("paciente", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="agenda.paciente")),
                ("profissional", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="consultas", to="agenda.profissional")),
            ],
            options={"ordering": ["data_consulta", "horario_inicio"]},
        ),
        migrations.AddConstraint(
            model_name="consulta",
            constraint=models.UniqueConstraint(fields=("profissional", "data_consulta", "horario_inicio"), name="consulta_horario_unico_profissional"),
        ),
    ]
