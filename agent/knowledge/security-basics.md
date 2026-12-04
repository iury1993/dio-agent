# Fundamentos de Segurança da Informação

## 1. Segurança da Informação
Segurança da Informação é a área responsável por proteger informações e sistemas contra acessos, alterações, exposições e interrupções não autorizadas. Seu objetivo é preservar a confidencialidade, integridade e disponibilidade das informações.

## 2. Tríade CIA
### Confidencialidade
Garante que informações sejam acessadas somente por pessoas ou sistemas autorizados.
Exemplos de controles: Controle de acesso, Criptografia, Autenticação, Gerenciamento de permissões.

### Integridade
Garante que informações não sejam alteradas indevidamente.
Exemplos de controles: Hashes criptográficos, Assinaturas digitais, Controle de alterações, Auditoria.

### Disponibilidade
Garante que informações e serviços estejam disponíveis quando necessários.
Exemplos de controles: Backups, Redundância, Monitoramento, Proteção contra negação de serviço.

## 3. Vulnerabilidade, ameaça e risco
### Vulnerabilidade
Uma fraqueza existente em um sistema, aplicação, processo ou configuração.
### Ameaça
Uma situação ou agente capaz de explorar uma vulnerabilidade e causar danos.
### Risco
Possibilidade de uma ameaça explorar uma vulnerabilidade e provocar impactos. O risco deve considerar a probabilidade e as consequências da exploração.

## 4. Análise de vulnerabilidades
Uma análise de vulnerabilidades procura identificar fraquezas que possam comprometer a segurança de aplicações e infraestruturas.
Uma avaliação deve considerar: Ativo afetado, Vulnerabilidade, Evidências, Impacto, Probabilidade, Severidade, Recomendações.

## 5. SQL Injection
SQL Injection é uma vulnerabilidade que ocorre quando dados não confiáveis são incorporados diretamente à estrutura de uma consulta SQL.
Possíveis consequências: Acesso indevido a informações, Alteração de registros, Exclusão de dados, Comprometimento de controles de autenticação.
Principal medida preventiva: Utilizar consultas parametrizadas, separando a estrutura SQL dos dados fornecidos.
Referências: CWE-89, OWASP SQL Injection Prevention Cheat Sheet.

## 6. Boas práticas de segurança
- Utilizar autenticação segura.
- Aplicar o princípio do menor privilégio.
- Manter sistemas atualizados.
- Proteger informações sensíveis.
- Utilizar criptografia adequadamente.
- Validar entradas de usuários.
- Utilizar consultas parametrizadas.
- Realizar backups.
- Monitorar eventos e atividades.
- Realizar avaliações periódicas de segurança.

## 7. Referências
- OWASP Top 10.
- MITRE ATT&CK.
- CWE.
- CVSS.
- NIST Cybersecurity Framework.
