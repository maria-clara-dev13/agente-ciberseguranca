
# Mitigações e Correções de Vulnerabilidades

## 1. Objetivo

Este documento apresenta medidas de segurança para prevenir, reduzir e corrigir vulnerabilidades em aplicações web.

O agente deverá utilizar estas informações para recomendar soluções técnicas durante suas análises.

## 2. Correção de SQL Injection

### Problema

A aplicação constrói consultas SQL utilizando diretamente dados fornecidos pelo usuário.

### Mitigação

- Utilizar consultas parametrizadas.
- Evitar concatenação de strings em comandos SQL.
- Validar entradas recebidas.
- Aplicar o princípio do menor privilégio ao usuário do banco.
- Evitar exposição de mensagens internas do banco de dados.

### Exemplo em Python

Código inseguro:

```python
query = "SELECT * FROM usuarios WHERE nome = '" + usuario + "'"
```

Código corrigido:

```python
query = "SELECT * FROM usuarios WHERE nome = ?"
resultado = conexao.execute(query, (usuario,))
```

### Validação da correção

- Verificar se a consulta utiliza parâmetros.
- Testar entradas comuns e entradas com caracteres especiais.
- Confirmar que os dados são tratados como valores, não como comandos SQL.
- Verificar se o comportamento esperado da aplicação foi preservado.

## 3. Correção de Cross-Site Scripting (XSS)

### Problema

A aplicação apresenta conteúdo fornecido pelo usuário sem o tratamento adequado.

### Mitigação

- Realizar codificação de saída conforme o contexto.
- Evitar inserir conteúdo não confiável diretamente no HTML.
- Utilizar mecanismos seguros de renderização.
- Implementar Content Security Policy (CSP).
- Sanitizar HTML quando a aplicação realmente precisar aceitar conteúdo HTML.

### Validação da correção

- Verificar como os dados são apresentados no navegador.
- Confirmar que conteúdos não confiáveis não são executados como scripts.
- Avaliar a política CSP configurada.

## 4. Correção de Cross-Site Request Forgery (CSRF)

### Problema

A aplicação permite que requisições sejam realizadas sem verificar adequadamente sua origem e legitimidade.

### Mitigação

- Implementar tokens anti-CSRF.
- Configurar cookies com atributo SameSite.
- Verificar a origem das requisições quando apropriado.
- Exigir reautenticação em operações sensíveis.

### Validação da correção

- Confirmar que operações protegidas exigem tokens válidos.
- Verificar o comportamento de requisições sem token.
- Avaliar a configuração dos cookies.

## 5. Correção de Broken Access Control

### Problema

A aplicação permite que usuários executem operações ou acessem recursos sem a autorização necessária.

### Mitigação

- Implementar verificações de autorização no servidor.
- Aplicar o princípio do menor privilégio.
- Validar permissões em todas as operações sensíveis.
- Utilizar controle de acesso baseado em funções quando apropriado.
- Negar acesso por padrão.

### Validação da correção

- Testar diferentes níveis de acesso.
- Confirmar que usuários não acessam recursos de terceiros.
- Verificar se as permissões são aplicadas no servidor.

## 6. Correção de falhas de autenticação

### Problema

Mecanismos de autenticação apresentam falhas que podem permitir acessos indevidos.

### Mitigação

- Armazenar senhas utilizando algoritmos seguros de hash, como Argon2id.
- Implementar autenticação multifator.
- Limitar tentativas de autenticação.
- Utilizar gerenciamento seguro de sessões.
- Implementar recuperação de senha segura.
- Proteger credenciais durante a transmissão com HTTPS.

### Validação da correção

- Verificar o armazenamento das senhas.
- Testar mecanismos de autenticação.
- Avaliar o encerramento e a expiração de sessões.
- Verificar a proteção contra tentativas excessivas de login.

## 7. Processo de validação das correções

Após implementar uma correção, o agente deverá:

1. Identificar a vulnerabilidade original.
2. Registrar a evidência inicial.
3. Aplicar ou recomendar a medida corretiva.
4. Executar testes em ambiente autorizado.
5. Comparar os resultados anteriores e posteriores.
6. Verificar se a funcionalidade original continua funcionando.
7. Registrar o resultado da validação.

Uma correção somente deverá ser considerada validada quando existirem evidências suficientes.

## 8. Estrutura de recomendação

Para cada vulnerabilidade identificada, o agente deverá apresentar:

- Nome da vulnerabilidade.
- Descrição do problema.
- Possíveis impactos.
- Nível de risco.
- Medida recomendada.
- Exemplo de correção, quando aplicável.
- Procedimento de validação.
- Resultado dos testes.

## 9. Regras de segurança

- Não executar correções diretamente em sistemas de produção sem autorização.
- Não realizar testes destrutivos.
- Não acessar informações confidenciais.
- Não apresentar correções como validadas sem testes.
- Priorizar soluções seguras e documentadas.
- Registrar limitações e resultados inconclusivos.

## 10. Referências

OWASP Cheat Sheet Series:
https://cheatsheetseries.owasp.org/

OWASP SQL Injection Prevention:
https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html

OWASP Cross Site Scripting Prevention:
https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

OWASP CSRF Prevention:
https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html
