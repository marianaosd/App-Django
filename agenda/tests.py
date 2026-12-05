from datetime import time, timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Consulta, Paciente, Profissional


class AgendaProfissionalTests(TestCase):
    def setUp(self):
        self.profissional = Profissional.objects.create(
            nome="Dra. Marina", especialidade="Clínica Geral"
        )
        outro = Profissional.objects.create(
            nome="Dr. Rafael", especialidade="Cardiologia"
        )
        paciente = Paciente.objects.create(nome="Paciente da agenda")
        hoje = timezone.localdate()
        Consulta.objects.create(
            profissional=self.profissional,
            paciente=paciente,
            clinica="Clínica Centro",
            data_consulta=hoje,
            horario_inicio=time(9, 0),
        )
        Consulta.objects.create(
            profissional=outro,
            paciente=paciente,
            clinica="Clínica de outro profissional",
            data_consulta=hoje,
            horario_inicio=time(10, 0),
        )
        Consulta.objects.create(
            profissional=self.profissional,
            paciente=paciente,
            clinica="Clínica do dia seguinte",
            data_consulta=hoje + timedelta(days=1),
            horario_inicio=time(11, 0),
        )

    def test_mostra_somente_consultas_do_profissional_e_da_data(self):
        resposta = self.client.get(reverse("agenda_profissional"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Clínica Centro")
        self.assertNotContains(resposta, "Clínica de outro profissional")
        self.assertNotContains(resposta, "Clínica do dia seguinte")

    def test_filtro_por_data_consulta_outro_dia(self):
        amanha = timezone.localdate() + timedelta(days=1)
        resposta = self.client.get(reverse("agenda_profissional"), {"data": amanha.isoformat()})
        self.assertContains(resposta, "Clínica do dia seguinte")
        self.assertNotContains(resposta, "Clínica Centro")

    def test_data_invalida_retorna_erro(self):
        resposta = self.client.get(reverse("agenda_profissional"), {"data": "invalida"})
        self.assertEqual(resposta.status_code, 400)
