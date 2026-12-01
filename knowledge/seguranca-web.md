
# Segurança em Aplicações Web

## 1. Definição

Segurança em aplicações web é o conjunto de práticas, tecnologias e procedimentos utilizados para proteger sistemas acessados por navegadores ou outras aplicações conectadas à internet.

Seu objetivo é garantir a confidencialidade, integridade e disponibilidade das informações.

## 2. Princípios fundamentais da segurança

### 2.1 Confidencialidade

Garantir que somente pessoas ou sistemas autorizados tenham acesso às informações.

### 2.2 Integridade

Garantir que os dados não sejam modificados de maneira indevida ou não autorizada.

### 2.3 Disponibilidade

Garantir que os sistemas e serviços estejam acessíveis quando necessários.

Esses três princípios formam a chamada tríade CIA (Confidentiality, Integrity and Availability).

## 3. Principais vulnerabilidades web

### 3.1 SQL Injection (SQLi)

Ocorre quando entradas fornecidas pelo usuário são incorporadas de maneira insegura às consultas SQL.

Possíveis impactos:
- Acesso indevido ao banco de dados.
- Exposição de informações.
- Modificação ou exclusão de registros.

Prevenção:
- Consultas parametrizadas.
- Validação de entradas.
- Princípio do menor privilégio.

### 3.2 Cross-Site Scripting (XSS)

Ocorre quando uma aplicação permite a execução de scripts maliciosos no navegador de outros usuários.

Possíveis impactos:
- Roubo de informações acessíveis ao navegador.
- Manipulação de conteúdo exibido.
- Ações realizadas em nome de usuários.

Prevenção:
- Codificação adequada de saídas.
- Sanitização de dados quando apropriada.
- Content Security Policy (CSP).
- Uso de frameworks com mecanismos seguros de renderização.

### 3.3 Cross-Site Request Forgery (CSRF)

Ocorre quando um usuário autenticado é induzido a realizar uma ação não desejada em uma aplicação na qual possui uma sessão ativa.

Prevenção:
- Tokens anti-CSRF.
- Cookies com atributo SameSite.
- Verificação de origem das requisições.
- Reautenticação para operações sensíveis.

### 3.4 Broken Access Control

Ocorre quando uma aplicação não aplica corretamente as permissões de acesso.

Possíveis impactos:
- Acesso a informações de outros usuários.
- Alteração de dados sem autorização.
- Execução de operações restritas.

Prevenção:
- Verificação de autorização no servidor.
- Princípio do menor privilégio.
- Controle de acesso por função.
- Validação das permissões em cada operação.

### 3.5 Falhas de autenticação

Ocorrem quando mecanismos de identificação e verificação de usuários são implementados de maneira insegura.

Possíveis impactos:
- Acesso indevido a contas.
- Sequestro de sessões.
- Comprometimento de credenciais.

Prevenção:
- Senhas armazenadas com algoritmos seguros de hash, como Argon2id.
- Autenticação multifator.
- Limitação de tentativas de login.
- Gerenciamento seguro de sessões.

## 4. Mecanismos de proteção

Uma aplicação web segura deve implementar:

- HTTPS para proteger a comunicação.
- Autenticação segura.
- Autorização adequada.
- Validação de entradas no servidor.
- Tratamento seguro de erros.
- Proteção de sessões.
- Atualização de dependências.
- Monitoramento de atividades suspeitas.
- Registro de eventos relevantes.

## 5. Processo de análise de segurança

Durante uma análise autorizada, o agente deverá:

1. Identificar a aplicação e seu ambiente.
2. Confirmar a autorização para os testes.
3. Identificar funcionalidades e pontos de entrada.
4. Investigar possíveis vulnerabilidades.
5. Coletar evidências.
6. Avaliar os impactos.
7. Classificar os riscos.
8. Recomendar medidas corretivas.
9. Validar as correções.

## 6. Classificação de riscos

A classificação deve considerar:

- Probabilidade de exploração.
- Impacto sobre os dados.
- Impacto sobre os usuários.
- Impacto sobre os serviços.
- Complexidade da exploração.

O agente não deve classificar uma vulnerabilidade como confirmada sem evidências suficientes.

## 7. Orientações para o agente

Ao analisar aplicações web:

- Trabalhar somente em ambientes autorizados.
- Não acessar informações reais de terceiros.
- Não executar ações destrutivas.
- Não inventar evidências.
- Registrar as limitações dos testes.
- Explicar os riscos encontrados.
- Priorizar recomendações práticas de correção.

## 8. Referências

OWASP Top 10:
https://owasp.org/www-project-top-ten/

OWASP Web Security Testing Guide:
https://owasp.org/www-project-web-security-testing-guide/

OWASP Cheat Sheet Series:
https://cheatsheetseries.owasp.org/
