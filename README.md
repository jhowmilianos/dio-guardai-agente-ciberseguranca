# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

Projeto do desafio **GuardAI** do Bootcamp Santander Cibersegurança (DIO): transformar o **DIO Agent** em um mentor especialista em cibersegurança e análise de vulnerabilidades, usando apenas arquivos Markdown — sem treinar nenhum modelo.

A ideia central: em vez de responder direto com uma recomendação pronta, o agente aprende a **perguntar o contexto antes de concluir** (laboratório ou produção? exposto na rede? que dados guarda? quem usa?), avaliar **impacto, probabilidade e severidade**, priorizar as correções e só então recomendar — como um analista de AppSec faria.

## O que foi criado ou alterado

| Arquivo | O que mudou |
| --- | --- |
| `skills/vulnerability-analysis/SKILL.md` | **Novo.** Skill de análise de vulnerabilidades: perguntar contexto, classificar (CWE, OWASP Top 10, MITRE ATT&CK quando aplicável), avaliar impacto/probabilidade/severidade, priorizar correções, recomendar a correção defensiva e validar em laboratório. |
| `skills/vulnerability-analysis/README.md` | **Novo.** Explicação da skill para pessoas e a melhoria escolhida. |
| `agent/knowledge/security-basics.md` | **Novo.** Base de conhecimento: vulnerabilidade, ameaça, risco, ativo, tríade confidencialidade/integridade/disponibilidade, vulnerabilidades comuns e boas práticas defensivas. |
| `agent/persona.md` | **Alterado.** Acrescentada a especialização GuardAI ao final, sem apagar a persona original de mentor. |
| `AGENTS.md` | **Alterado.** Registrados o arquivo de conhecimento novo e a skill nova na tabela de skills. |
| `app.py` | **Novo (laboratório).** Login de estudo, primeiro vulnerável a SQL Injection de propósito e depois corrigido. |

## Como rodar

Pré-requisitos: Hermes instalado e um modelo de IA configurado nele.

1. Baixe ou clone este repositório.
2. Abra um terminal **na pasta do projeto** (se abrir em outro lugar, o agente não encontra os arquivos do projeto).
3. Rode:

```bash
hermes
```

4. Peça uma análise, por exemplo:

```text
Analise o arquivo app.py deste projeto quanto a segurança.
```

O agente deve perguntar o contexto antes de concluir e responder no formato padronizado: contexto considerado, vulnerabilidade, impacto/probabilidade/severidade, correção recomendada e validação.

> Testes somente com código e servidores próprios, de laboratório. Nunca testar em sistemas de terceiros.

## O teste: SQL Injection no `app.py`

Para validar a especialização, foi criado um login de laboratório em Python (SQLite em memória, usuário fictício) montando a consulta SQL com f-string, concatenando direto o que a pessoa digita — a forma clássica da falha.

![Estrutura do projeto no VS Code](images/01-estrutura-projeto.png)

![app.py vulnerável](images/03-app-vulneravel.png)

O teste confirmou a falha: com a senha errada o login é recusado, mas digitando `admin' --` como usuário o login entra mesmo com senha errada, porque o `--` comenta o resto da consulta e a conferência da senha é ignorada.

![Teste comprovando o SQL Injection](images/03-app-vulneravel-teste.png)

### Antes da skill

Na primeira análise, o agente classificou corretamente a falha principal como **SQL Injection (CWE-89)**, relacionou com **OWASP Top 10 A03 — Injection** e **MITRE ATT&CK T1190** (com a ressalva de que, sendo script local de laboratório, a técnica só se aplicaria com exposição pela rede), apontou os problemas secundários (senha em texto puro e credencial fixa no código, ligados a A02 e A07) e reescreveu o código de forma segura.

Mas ele foi **direto para a resposta, sem perguntar o contexto antes**. É exatamente esse comportamento que a skill nova ensina a mudar.

![Primeira análise do agente, antes da skill](images/04-analise-antes.png)

### A especialização

![Skill vulnerability-analysis criada](images/05-skill-criada.png)

![Base de conhecimento de segurança](images/06-conhecimento.png)

![Persona com a especialização GuardAI](images/07-persona.png)

![Skill registrada na tabela do AGENTS.md](images/07-agents-tabela.png)

### Correção do `app.py`

A versão corrigida usa **consulta parametrizada** (os dados vão separados do comando, com `?`, então o que a pessoa digita nunca vira parte da ordem para o banco), guarda a senha derivada com **PBKDF2 e salt aleatório**, compara hashes em tempo constante e lê a credencial inicial de variáveis de ambiente (`APP_ADMIN_USER` e `APP_ADMIN_PASSWORD`), sem senha escrita no código.

A validação foi feita executando o programa: o login correto entra (com a senha oculta na digitação) e a mesma tentativa `admin' --` que explorava a falha passou a ser recusada com "Usuário ou senha inválidos". Sem a credencial definida no ambiente, o programa nem inicia.

![Login válido na versão corrigida](images/08-app-corrigido-login.png)

![Tentativa de SQL Injection recusada](images/08-app-corrigido-injecao.png)

### Depois da skill

Com a skill instalada e o Hermes reiniciado na pasta do projeto, o mesmo pedido de análise foi repetido **sem dar o contexto de propósito**. Dessa vez o agente perguntou antes de concluir: laboratório ou produção, exposição à rede, dados protegidos e quantas pessoas usam.

![Agente perguntando o contexto antes de concluir](images/09-analise-depois-pergunta.png)

Informado o contexto (laboratório local, sem rede, dados fictícios, uso individual), ele confirmou as consultas parametrizadas, o PBKDF2 com salt, a comparação segura e a credencial fora do código, apontando como risco residual a falta de limite de tentativas de login, com impacto e probabilidade baixos nesse cenário.

![Nova análise com a skill](images/09-analise-depois.png)

### Cenário de conversa

Num segundo cenário, um servidor Ubuntu de laboratório exposto na internet, o agente novamente perguntou o contexto antes de recomendar: quais serviços estão expostos, qual a versão do Ubuntu e que dados ou usuários existem.

![Perguntas de contexto no cenário Ubuntu](images/10-cenario-ubuntu-pergunta.png)

Com o contexto (Ubuntu Server 24.04, só SSH exposto com login por senha, uso individual, sem dados reais), ele classificou o risco como médio, explicou a probabilidade alta de tentativas automatizadas e priorizou as correções: restringir quem alcança o SSH no firewall, trocar o login por senha por chave SSH, desativar autenticação por senha e login direto do root, ativar o firewall sem se bloquear e manter o sistema atualizado, fechando com a validação de cada medida.

![Recomendações priorizadas para o servidor Ubuntu](images/10-cenario-ubuntu.png)

![Validação das medidas no servidor Ubuntu](images/10-cenario-ubuntu-final.png)

## Melhoria escolhida

**Padronizar a saída da análise** em cinco blocos — contexto considerado; vulnerabilidade; impacto, probabilidade e severidade; correção recomendada (priorizada); validação. Assim o estudante consegue comparar análises, acompanhar a evolução do agente antes/depois da skill e não recebe uma lista solta de recomendações sem prioridade.

![Saída padronizada da análise em cinco blocos](images/11-melhoria.png)

## O que aprendi

- Um agente pode ser especializado só com arquivos de texto: skill (roteiro), conhecimento (conceitos) e persona (jeito de atuar) mudam o comportamento sem treinar modelo nenhum.
- Contexto muda tudo em segurança: o mesmo código em laboratório local e exposto na internet tem riscos completamente diferentes, por isso perguntar antes de concluir.
- SQL Injection se corrige separando comando de dados (consulta parametrizada), e senha não se guarda em texto puro nem escrita no código.
- Evidência importa: cada etapa foi testada e registrada em print, incluindo o antes e o depois do comportamento do agente.
