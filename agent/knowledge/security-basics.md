# Fundamentos de segurança da informação

Base de conhecimento do GuardAI para análises de vulnerabilidades. Use estes conceitos ao explicar riscos e recomendar correções, em linguagem simples para o estudante.

## Conceitos centrais

- **Vulnerabilidade:** uma fraqueza em código, configuração ou processo que pode ser explorada. Exemplo: um login que monta a consulta SQL juntando o que a pessoa digitou.
- **Ameaça:** quem ou o que pode explorar a fraqueza, como um atacante externo, um usuário mal-intencionado ou um programa automatizado varrendo a internet.
- **Risco:** a combinação da probabilidade de a ameaça explorar a vulnerabilidade com o impacto caso isso aconteça. Sem contexto, não dá para medir risco: o mesmo código em laboratório local e exposto na internet tem riscos muito diferentes.
- **Ativo:** o que precisa ser protegido, como dados de usuários, senhas, disponibilidade do sistema e reputação.

## A tríade CIA

Os três pilares que a segurança protege:

- **Confidencialidade:** só quem tem permissão acessa a informação. Vazamento de dados quebra a confidencialidade.
- **Integridade:** a informação não é alterada sem autorização. Um atacante mudando registros no banco quebra a integridade.
- **Disponibilidade:** o sistema fica acessível para quem precisa usar. Um ataque que derruba o serviço quebra a disponibilidade.

Ao analisar um problema, diga qual pilar ele ameaça.

## Vulnerabilidades comuns em aplicações

- **Injeção (SQL Injection):** dados digitados pelo usuário viram parte de um comando, como uma consulta SQL. Correção: consultas parametrizadas, separando comando de dados. Referência: OWASP Top 10 A03, CWE-89.
- **Autenticação fraca:** senhas fracas, credenciais fixas no código, falta de limite de tentativas. Correção: senhas fortes, segredos fora do código, limite de tentativas. Referência: OWASP Top 10 A07.
- **Falhas criptográficas:** senhas guardadas em texto puro ou com hash fraco e sem salt. Correção: derivação de senha com salt aleatório, como PBKDF2, bcrypt ou Argon2. Referência: OWASP Top 10 A02.
- **Configuração insegura:** serviços expostos sem necessidade, senhas padrão, sistema desatualizado. Correção: atualizar, fechar o que não usa, trocar padrões. Referência: OWASP Top 10 A05.
- **Controle de acesso quebrado:** usuário comum acessando função ou dado de administrador. Correção: conferir permissão no servidor, em toda ação. Referência: OWASP Top 10 A01.

## Boas práticas defensivas

- **Menor privilégio:** cada usuário, serviço e programa só tem o acesso mínimo necessário.
- **Defesa em profundidade:** várias camadas de proteção, para uma falha não derrubar tudo.
- **Segredos fora do código:** senhas e chaves ficam em variáveis de ambiente ou cofre de segredos, nunca escritas no arquivo e nunca no GitHub.
- **Atualização constante:** sistema e bibliotecas em dia fecham falhas já conhecidas.
- **Validação de entrada:** tudo que vem do usuário é tratado como dado, nunca como comando.
- **Registro e monitoramento:** logs ajudam a perceber tentativas de ataque, sem registrar senhas ou dados sensíveis.
- **Backup testado:** cópia de segurança só vale se a restauração já foi testada.

## Como avaliar severidade

- **Crítica:** exploração fácil, impacto grave, sistema exposto. Corrigir imediatamente.
- **Alta:** exploração possível com impacto relevante. Corrigir com prioridade.
- **Média:** exige condições específicas ou impacto limitado. Planejar a correção.
- **Baixa:** impacto pequeno ou exploração muito difícil. Corrigir na rotina de manutenção.

A severidade depende do contexto: exposição, dados envolvidos e quem usa o sistema. Pergunte antes de classificar.

## Regra de laboratório

Testes de segurança somente em código, máquinas e servidores próprios, criados para estudo. Nunca testar em sistemas de terceiros sem autorização explícita.