
# SQL Injection (SQLi)

## 1. Definição

SQL Injection é uma vulnerabilidade de segurança que ocorre quando dados não confiáveis são incorporados diretamente à estrutura de uma consulta SQL.

Essa falha permite que uma entrada modifique a lógica da consulta executada pelo banco de dados.

## 2. Como acontece?

A vulnerabilidade geralmente ocorre quando uma aplicação utiliza concatenação de strings para construir comandos SQL com informações fornecidas pelo usuário.

Exemplo de consulta insegura em Python:

```python
usuario = input("Digite seu usuário: ")

query = "SELECT * FROM usuarios WHERE nome = '" + usuario + "'"
```

O problema é que a entrada do usuário é incorporada diretamente ao comando SQL.

## 3. Possíveis impactos

Uma exploração bem-sucedida pode permitir:

- Acesso não autorizado a informações.
- Leitura de dados confidenciais.
- Alteração ou exclusão de registros.
- Comprometimento da integridade do banco.
- Execução de operações administrativas, dependendo das permissões.

## 4. Como identificar?

Durante uma análise autorizada, verificar:

- Consultas construídas por concatenação.
- Ausência de parâmetros vinculados.
- Mensagens de erro do banco expostas.
- Tratamento inadequado das entradas.
- Consultas dinâmicas dentro de procedimentos armazenados.

## 5. Como prevenir?

As principais medidas são:

- Utilizar consultas parametrizadas.
- Validar entradas no servidor.
- Aplicar o princípio do menor privilégio.
- Não expor erros internos do banco.
- Revisar consultas SQL dinâmicas.

## 6. Exemplo de correção em Python

Utilizando SQLite:

```python
import sqlite3

conexao = sqlite3.connect("banco.db")

usuario = input("Digite seu usuário: ")

query = "SELECT * FROM usuarios WHERE nome = ?"

resultado = conexao.execute(query, (usuario,))

print(resultado.fetchall())

conexao.close()
```

O caractere `?` representa um parâmetro.

O valor informado pelo usuário é enviado separadamente da estrutura SQL, impedindo que seja interpretado como parte do comando.

## 7. Orientações para o agente

Ao analisar uma possível SQL Injection:

1. Identificar a origem dos dados.
2. Verificar como a consulta SQL é construída.
3. Procurar concatenação de entradas não confiáveis.
4. Verificar se existem parâmetros vinculados.
5. Registrar evidências.
6. Classificar o risco de acordo com o impacto e as condições observadas.
7. Recomendar uma correção.
8. Validar a correção em ambiente autorizado.

Nunca afirmar que existe uma vulnerabilidade sem evidências suficientes.

## 8. Referências

- OWASP SQL Injection Prevention Cheat Sheet:
  https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html

- OWASP Query Parameterization Cheat Sheet:
  https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html
