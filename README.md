# 🤖 DIO Agent — Especialização em Segurança da Informação

Agente de Inteligência Artificial educacional baseado no projeto DIO Agent, especializado em **Segurança da Informação, AppSec e análise de vulnerabilidades**.

O objetivo deste projeto é transformar o DIO Agent em um mentor capaz de orientar estudantes na identificação, compreensão, avaliação e correção de vulnerabilidades, utilizando instruções especializadas e uma base de conhecimento em Markdown.

## 🎯 Objetivo do projeto

Demonstrar como arquivos de instruções, conhecimentos e Skills podem especializar o comportamento de um agente de IA, sem necessidade de treinar um novo modelo.

A especialização foi direcionada à Segurança da Informação, permitindo aplicar conhecimentos técnicos em situações práticas e desenvolver raciocínio investigativo.

## 🔐 Especialização em Segurança da Informação

O agente foi preparado para orientar atividades de:

- Fundamentos de Segurança da Informação.
- Tríade CIA: Confidencialidade, Integridade e Disponibilidade.
- Identificação e análise de vulnerabilidades.
- Segurança de aplicações (AppSec).
- SQL Injection.
- Avaliação de riscos e severidade.
- Recomendações de correção e validação.
- Referências técnicas como OWASP, CWE, CVSS e MITRE ATT&CK.

O agente deve compreender o contexto antes de recomendar procedimentos técnicos, diferenciar evidências de hipóteses e priorizar medidas defensivas.

## 🧩 Arquivos utilizados na especialização

### 1. Skill de análise de vulnerabilidades

Arquivo: `skills/vulnerability-analysis/SKILL.md`

Define o processo que o agente deve seguir durante uma análise de segurança, incluindo:

- Entendimento do ambiente e da autorização.
- Identificação de vulnerabilidades.
- Avaliação de impacto e probabilidade.
- Classificação de severidade.
- Referências técnicas.
- Recomendações de correção.
- Validação dos resultados.

O arquivo `skills/vulnerability-analysis/README.md` apresenta a finalidade da habilidade.

### 2. Base de conhecimento

Arquivo: `agent/knowledge/security-basics.md`

Reúne conceitos fundamentais de Segurança da Informação, incluindo:

- Tríade CIA.
- Vulnerabilidade, ameaça e risco.
- SQL Injection.
- Boas práticas de segurança.
- Referências técnicas.

### 3. Persona do agente

Arquivo: `agent/persona.md`

Define a especialização do DIO Agent como mentor de Segurança da Informação, com comportamento investigativo, didático e orientado à segurança defensiva.

### 4. Instruções gerais

Arquivo: `AGENTS.md`

Contém as instruções gerais do agente, referencia a base de conhecimento e registra a nova Skill na tabela de habilidades disponíveis.

## 🧪 Laboratório prático: SQL Injection

Foi desenvolvido um laboratório local em Python e SQLite para demonstrar uma vulnerabilidade de SQL Injection.

Foram utilizados dois arquivos:

- `app_vulnerable.py`: versão intencionalmente vulnerável, com concatenação de entradas na consulta SQL.
- `app.py`: versão corrigida, utilizando consultas parametrizadas.

### Etapas realizadas

1. Criação de uma aplicação simples de autenticação.
2. Demonstração da vulnerabilidade por meio de uma entrada SQL manipulada.
3. Análise estática do código pelo Hermes Agent.
4. Identificação e classificação da vulnerabilidade como CWE-89.
5. Apresentação de uma correção utilizando consultas parametrizadas.
6. Aplicação da correção pelo agente, mediante autorização.
7. Testes para verificar a manutenção do login legítimo e o bloqueio da SQL Injection.

### Como reproduzir o laboratório

Execute os comandos a partir da pasta do projeto.

**1. Testar a versão vulnerável:**

```bash
python3 app_vulnerable.py "' OR '1'='1' OR 'a'='a" teste
```

Resultado esperado antes da correção:

```text
Login realizado com sucesso!
```

**2. Testar o login legítimo na versão corrigida:**

```bash
python3 app.py admin 123456
```

Resultado esperado:

```text
Login realizado com sucesso!
```

**3. Testar a SQL Injection na versão corrigida:**

```bash
python3 app.py "' OR '1'='1' OR 'a'='a" teste
```

Resultado esperado:

```text
Usuário ou senha incorretos.
```

O laboratório foi executado localmente, em ambiente controlado e com finalidade educacional.

### Relatório técnico

A análise, as evidências, os riscos e a correção estão documentados em:

`docs/relatorios/analise-sqli.md`

## 🚀 Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/iury1993/dio-agent.git
```

### 2. Acessar a pasta

```bash
cd dio-agent
```

### 3. Abrir o agente com Hermes

Com o Hermes instalado e configurado conforme sua documentação oficial, execute o comando a partir da pasta do projeto:

```bash
hermes
```

Documentação: https://hermes-agent.nousresearch.com/docs

## 💬 Exemplos de solicitações para testar o agente

### Análise de código

```text
Atue como especialista em AppSec.
Analise este código Python e identifique possíveis vulnerabilidades.
Explique as evidências, os riscos e como corrigir.
```

### Análise de infraestrutura

```text
Tenho um servidor Ubuntu exposto à internet.
Quero avaliar sua segurança.
Antes de sugerir comandos, faça as perguntas necessárias
para compreender o ambiente e as autorizações disponíveis.
```

### Validação de correção

```text
Analise novamente este código após a correção.
Verifique se a vulnerabilidade identificada anteriormente
foi mitigada e explique as evidências.
```

## 🔒 Segurança e responsabilidade

Os testes devem ser realizados somente em sistemas próprios, ambientes de laboratório ou ambientes para os quais exista autorização.

O agente deve priorizar análises defensivas, evitar procedimentos destrutivos sem autorização explícita e explicar os riscos antes de recomendar ações que possam afetar sistemas.

O arquivo `app_vulnerable.py` contém código intencionalmente vulnerável e deve ser utilizado exclusivamente para fins educacionais em ambiente controlado.

## 📚 Estrutura do projeto

```text
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── app.py
├── app_vulnerable.py
├── .gitignore
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── README.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── web-search/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    └── relatorios/
        └── analise-sqli.md
```

## 🚀 Melhorias propostas

Como evolução do projeto, podem ser implementadas:

- Padronização dos relatórios com avaliação de impacto, probabilidade e severidade.
- Análise de configurações de infraestrutura.
- Ampliação da base de conhecimento em Segurança da Informação.
- Integração de verificações de segurança ao fluxo de desenvolvimento (DevSecOps).

## 👨‍💻 Projeto educacional

Este repositório demonstra a especialização de um agente de IA por meio de instruções, Skills e arquivos de conhecimento.

A proposta é unir Inteligência Artificial e Segurança da Informação para tornar o aprendizado mais prático, responsável e acessível.
