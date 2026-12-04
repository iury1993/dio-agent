# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um agente vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, mas qualquer harness da lista funciona.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

- **Com Git:** `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** clique em Code e depois em Download ZIP no GitHub.

Abra a pasta do projeto no harness.

### 3️⃣ Converse

Fale naturalmente com seu mentor e peça ajuda nos estudos.

---

## 🧩 As skills do agente

| Skill | Para que serve |
|-------|----------------|
| Plano de estudos | Organiza o que estudar e em quanto tempo |
| Destravar desafio | Ajuda a solucionar desafios |
| Explicar conceito | Explica conceitos com exemplos |
| Pesquisa na web | Pesquisa informações atuais |
| Revisão de portfólio | Analisa projetos e GitHub |
| Caminho AI Builder | Orienta na carreira de IA |
| Análise de vulnerabilidades | Identifica, avalia e recomenda correções de falhas de segurança |

A análise de vulnerabilidades utiliza a skill `skills/vulnerability-analysis/SKILL.md`.

---

## 🔐 Segurança da Informação e AppSec

Este projeto também possui uma área prática de estudos em Segurança da Informação, com foco em análise de vulnerabilidades e segurança de aplicações.

### Laboratório: SQL Injection (SQLi)

Foi desenvolvido um laboratório local utilizando Python e SQLite para demonstrar uma vulnerabilidade de SQL Injection.

**Atividades realizadas:**

- Análise de uma aplicação com autenticação em Python.
- Identificação de uma consulta SQL vulnerável.
- Exploração controlada da falha de autenticação.
- Correção utilizando consultas parametrizadas (Prepared Statements).
- Testes para validar a correção.
- Documentação técnica da vulnerabilidade.

**Resultado:** a aplicação permitia autenticação indevida antes da correção. Após a implementação de consultas parametrizadas, o mesmo payload passou a ser bloqueado.

**Relatório técnico:** [Análise de SQL Injection](docs/relatorios/analise-sqli.md).

### Conhecimentos aplicados

- Fundamentos de Segurança da Informação.
- Tríade CIA (Confidencialidade, Integridade e Disponibilidade).
- OWASP Top 10.
- CWE-89.
- SQL Injection.
- AppSec (Application Security).
- Identificação, exploração controlada e correção de vulnerabilidades.

Os testes foram realizados em ambiente local e controlado, com finalidade educacional.

---

## 📝 Modelos de prompt

**Plano de estudos**
