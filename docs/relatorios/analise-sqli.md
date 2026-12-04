# Análise de Vulnerabilidade — SQL Injection

## 1. Identificação

Aplicação: DIO Agent - Laboratório de SQL Injection
Tecnologia: Python e SQLite
Vulnerabilidade: SQL Injection (SQLi)
Classificação: CWE-89
Categoria: OWASP Top 10 - Injection

## 2. Descrição

A aplicação possuía uma vulnerabilidade de SQL Injection
na função de autenticação.

O problema ocorria porque os dados fornecidos pelo usuário
eram inseridos diretamente na consulta SQL por meio de
formatação de strings.

## 3. Evidência da exploração

Payload utilizado:

' OR '1'='1' OR 'a'='a

Resultado antes da correção:

Login realizado com sucesso!

O teste demonstrou que era possível manipular a consulta
SQL e realizar a autenticação sem conhecer a senha correta.

## 4. Correção aplicada

A consulta vulnerável foi substituída por uma consulta
parametrizada utilizando placeholders (?).

Código corrigido:

cursor.execute(query, (usuario, senha))

Dessa forma, os valores fornecidos pelo usuário são
tratados como dados, e não como comandos SQL.

## 5. Validação após a correção

Login legítimo:
Resultado: Login realizado com sucesso!

Tentativa de SQL Injection:
Resultado: Usuário ou senha incorretos.

## 6. Conclusão

A vulnerabilidade foi reproduzida em ambiente local
controlado e posteriormente corrigida.

Os testes confirmaram que a consulta parametrizada
impediu a exploração do SQL Injection utilizado
durante o laboratório.

## 7. Referências

CWE-89: SQL Injection
OWASP Top 10: Injection
OWASP SQL Injection Prevention Cheat Sheet
