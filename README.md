# Agenda profissional em Django

Esta é **uma página individual** do PI Desafila: a agenda do profissional de saúde. O projeto React em `saude-palma-mao/` serviu como referência de tema, campos e aparência e está ignorado pelo Git desta atividade. Esta implementação Django funciona separadamente e consulta seu próprio banco SQLite local.

## O que a página faz

- A rota `/profissional/agenda/` abre a agenda do primeiro profissional cadastrado.
- A view consulta a tabela de consultas pela data selecionada e por esse profissional, ordenando os horários.
- O template mostra paciente, clínica, horário e status. Ao mudar a data, uma nova consulta ao banco gera a lista e o total atualizados.
- O link **Gerenciar dados** abre o Django Admin, onde é possível cadastrar ou alterar os registros depois de criar um superusuário.

O uso do primeiro profissional é uma simplificação **apenas para a demonstração local**. O sistema completo precisaria associar o profissional à conta autenticada antes de exibir dados reais. Os nomes criados pelo comando de demonstração são fictícios.

## Como executar no Windows

No terminal, entre na raiz deste repositório (`atv-django`) e execute:

```powershell
python3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py criar_dados_demo
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000 --noreload
```

O terminal permanece ocupado enquanto o servidor está ativo. Abra `http://127.0.0.1:8000/profissional/agenda/` no navegador e use `Ctrl+C` para parar o servidor. Se a `.venv` e o banco já estiverem prontos, execute apenas a última linha.

Para conferir a configuração e os testes, use outro terminal:

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

Para acessar o Admin, crie uma conta em outro terminal com `.\.venv\Scripts\python.exe manage.py createsuperuser` e entre em `http://127.0.0.1:8000/admin/`. **Não há usuário ou senha padrão** no banco. O link **Gerenciar dados** na agenda também abre o Admin.

Neste computador, o atalho `python` do Windows abre a instalação da Microsoft Store, mas `python3.13` funciona. Por isso, a primeira linha usa `python3.13`. Após criar a `.venv`, os outros comandos usam diretamente o Python dela.

Para corrigir também o comando curto `python`, abra **Configurações > Aplicativos > Configurações avançadas do aplicativo > Aliases de execução do aplicativo**. Desative o alias `python.exe` do **App Installer** e ative o da instalação **Python 3.13**; depois abra um novo terminal e teste `python --version`.

## Validação ponta a ponta

Em um banco recém-criado, `criar_dados_demo` insere três consultas na data de execução do comando e uma no dia seguinte.

1. Abra a agenda na data em que os dados foram criados. Confira os três pacientes, seus horários e o total exibido.
2. Use **Próximo** ou o campo **Escolher data** para consultar o dia seguinte. Confira a consulta restante. Escolha uma data sem registros e confira a mensagem de lista vazia.
3. No Admin, cadastre uma consulta fictícia para o profissional da agenda, com data e horário ainda não ocupados. Atualize a agenda nessa data: o registro deve aparecer e o total deve aumentar em um. Se quiser, exclua depois esse registro de teste.
4. Execute `manage.py check` e `manage.py test` com os comandos acima. O resultado esperado é nenhum problema de configuração e três testes aprovados.

## Texto para a entrega individual

**Tela:** Agenda do profissional de saúde.

**Funcionalidade:** consultar as consultas de um profissional por data e visualizar horário, paciente, clínica e status.

**Banco de dados:** os modelos `Profissional`, `Paciente` e `Consulta` são persistidos no SQLite por meio do ORM do Django. A view filtra `Consulta` por profissional e data; o resultado aparece no template junto com o total de registros.

## Capturas da execução

As duas imagens mostram a agenda do profissional em 05/12/2026, com os dados exibidos pela consulta ao banco.

**Imagem 1 — agenda com cinco consultas:**

![Agenda do profissional com cinco consultas em 05/12/2026](image-1.png)

**Imagem 2 — agenda com quatro consultas:**

![Agenda do profissional com quatro consultas em 05/12/2026](image-2.png)
