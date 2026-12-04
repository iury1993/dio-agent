# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um agente vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Com Git:

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

Depois, abra a pasta do projeto no harness escolhido.

### 3️⃣ Converse

Fale naturalmente, com suas próprias palavras. O agente identifica a necessidade e utiliza as instruções e Skills correspondentes.

---

## 🧩 As Skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses." |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Ajuda a resolver desafios sem entregar respostas prontas | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Pesquisa informações atuais e apresenta fontes | "Qual a versão estável do Python hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Avalia portfólios e projetos do GitHub | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Identifica, avalia e orienta a correção de vulnerabilidades em aplicações e infraestruturas | "Analise este código e identifique possíveis vulnerabilidades." |

---

## 🔐 Especialização em Segurança da Informação

O DIO Agent também possui conhecimentos e habilidades voltados para Segurança da Informação, incluindo:

- Fundamentos de Segurança da Informação.
- Tríade CIA.
- Análise de vulnerabilidades.
- SQL Injection.
- Segurança de aplicações (AppSec).
- Avaliação de riscos e severidade.
- Recomendações de correção.
- Referências técnicas como OWASP, CWE e CVE.

Seu objetivo é ajudar o estudante a compreender vulnerabilidades, desenvolver raciocínio técnico e aprender práticas de segurança defensiva.

Os testes devem ser realizados somente em ambientes próprios, autorizados ou de laboratório.

---

## 📝 Modelos de prompt

**🗺️ Plano de estudos**

```text
Quero montar um plano de estudos.
- Meu objetivo:
- Meu nível atual:
- Tempo disponível:
```

**🔓 Destravar desafio**

```text
Estou travado em um desafio da DIO.
- O que o desafio pede:
- Onde estou com dificuldade:
- Meu código:
Me ajude a resolver sem entregar a resposta pronta.
```

**💡 Explicar conceito**

```text
Me explique o conceito de [assunto].
Meu nível: iniciante.
Utilize exemplos práticos.
```

**🔐 Análise de vulnerabilidades**

```text
Quero analisar uma aplicação em busca de vulnerabilidades.

- Ambiente: laboratório autorizado.
- Tecnologia: Python e SQLite.
- Objetivo: identificar possíveis falhas.
- Quero entender os riscos e como corrigir.
```

---

## 🔄 Mantenha o DIO Agent atualizado

Se você utilizou Git, execute:

```bash
git pull
```

---

## 🗂️ Estrutura do projeto

```text
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── app.py
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── explain-concept/
│   ├── web-search/
│   ├── portfolio-review/
│   ├── ai-builder-path/
│   └── vulnerability-analysis/
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## 🤝 Contribua

Tem uma ideia de Skill? Consulte [como criar uma Skill](skills/README.md).

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar estudantes em seus Bootcamps e Formações da DIO.

A proposta é unir inteligência artificial, aprendizado prático e orientação técnica para ajudar cada estudante a desenvolver suas habilidades.

Bons estudos! 🚀
