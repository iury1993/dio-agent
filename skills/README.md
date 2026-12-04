# 🧩 Como criar uma Skill

As Skills são instruções especializadas que permitem ao DIO Agent executar tarefas de maneira estruturada.

Cada Skill possui um arquivo `SKILL.md`, responsável por orientar o comportamento do agente em uma atividade específica.

## 📁 Estrutura de uma Skill

Cada Skill deve ficar em sua própria pasta dentro de `skills/`.

Exemplo:

```text
skills/
└── vulnerability-analysis/
    ├── SKILL.md
    └── README.md
```

- `SKILL.md`: contém as instruções que o agente deve seguir.
- `README.md`: explica aos estudantes o objetivo e a utilização da Skill.

## 🛠️ Como criar uma nova Skill

### 1. Crie uma pasta

Escolha um nome simples, em letras minúsculas e separado por hífens.

Exemplo:

```bash
mkdir -p skills/minha-skill
```

### 2. Crie o arquivo SKILL.md

Toda Skill deve começar com os campos `name` e `description`.

Exemplo:

```yaml
---
name: minha-skill
description: Descreve quando o agente deve utilizar esta habilidade.
---
```

Depois, adicione as instruções que o agente deverá seguir.

### 3. Crie o README.md

Explique:
- O objetivo da Skill.
- Quando ela deve ser utilizada.
- Como funciona.
- Exemplos de solicitações.

### 4. Registre a Skill no AGENTS.md

Adicione uma linha na tabela de Skills disponíveis, informando:
- Nome da Skill.
- Quando deve ser utilizada.
- Caminho do arquivo `SKILL.md`.

### 5. Teste a Skill

Converse com o agente utilizando uma solicitação relacionada à habilidade criada.

Verifique se ele:
- Identifica corretamente a necessidade.
- Segue as instruções definidas.
- Solicita informações quando necessário.
- Apresenta respostas coerentes.
- Respeita as limitações e regras de segurança.

## 🔐 Exemplo: Análise de vulnerabilidades

Este projeto possui uma Skill especializada em Segurança da Informação:

`vulnerability-analysis/SKILL.md`

Ela orienta o agente a:
- Compreender o ambiente e a autorização para testes.
- Identificar possíveis vulnerabilidades.
- Avaliar impacto, probabilidade e severidade.
- Relacionar referências técnicas.
- Recomendar correções.
- Validar as medidas implementadas.

Os testes devem ocorrer somente em ambientes próprios, autorizados ou de laboratório.

## 📚 Boas práticas

- Utilize instruções claras e objetivas.
- Organize as tarefas em etapas.
- Não presuma informações que não foram fornecidas.
- Diferencie evidências de hipóteses.
- Priorize segurança e aprendizado.
- Teste a Skill antes de considerá-la concluída.

Uma boa Skill não é apenas um conjunto de respostas prontas: ela define um processo para ajudar o agente a resolver problemas de maneira consistente.
