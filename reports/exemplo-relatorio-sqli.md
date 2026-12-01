# Exemplo fictício de relatório de análise de vulnerabilidade

> **Material exclusivamente didático.** Aplicação, cenário e evidências abaixo são fictícios e não correspondem a uma análise real. Nenhuma aplicação foi acessada e nenhum teste de vulnerabilidade foi executado. A suspeita não está confirmada.

## Identificação

- **Aplicação:** Portal Exemplo (fictício)
- **Ambiente:** hipotético; não acessado
- **Vulnerabilidade investigada:** possível SQL Injection (SQLi)
- **Status:** suspeita didática, não confirmada
- **Data:** exemplo sem data de execução

## 1. Identificação da vulnerabilidade

Possível SQL Injection em uma funcionalidade hipotética de busca de registros, caso dados fornecidos pelo usuário sejam incorporados diretamente à estrutura de uma consulta SQL.

## 2. Descrição técnica

SQL Injection pode ocorrer quando dados não confiáveis são incorporados diretamente a uma consulta SQL. Um padrão de implementação potencialmente vulnerável é montar a consulta por concatenação de strings em vez de enviar os valores separadamente como parâmetros.

Neste cenário fictício, a hipótese seria que o valor de busca recebido pela aplicação participa da montagem da consulta. Isso, por si só, não representa uma observação da aplicação real nem confirma a falha.

## 3. Nível de risco e justificativa

**Médio — classificação provisória e exclusivamente didática; não representa uma avaliação real.**

A classificação considera que o impacto potencial descrito para SQLi pode ser significativo, mas a probabilidade, a implementação real, a exposição da funcionalidade e as permissões do banco são desconhecidas. Como não houve inspeção nem teste, não é possível confirmar a vulnerabilidade nem estimar sua explorabilidade. A classificação deve ser revista com evidências obtidas em ambiente autorizado.

## 4. Possíveis impactos

Se uma SQLi fosse confirmada e explorável, os impactos possíveis descritos nos materiais de referência incluem:

- Acesso não autorizado ou leitura de informações, inclusive dados confidenciais.
- Alteração ou exclusão de registros e comprometimento da integridade do banco.
- Execução de operações administrativas, dependendo das permissões concedidas à conta da aplicação.

Esses são impactos possíveis, não resultados observados neste exemplo.

## 5. Evidências hipotéticas — todas fictícias

**As afirmações a seguir foram inventadas apenas para ilustrar o formato de um relatório. Não foram coletadas, observadas ou verificadas em uma aplicação real.**

- **Cenário fictício:** uma revisão hipotética do código encontraria uma consulta de busca montada por concatenação de uma entrada do usuário.
- **Cenário fictício:** a mesma revisão hipotética não encontraria parâmetros vinculados nessa consulta.
- **Cenário fictício:** a aplicação poderia apresentar mensagens internas do banco em caso de erro.

Não há capturas de tela, registros, trechos de código real, respostas da aplicação ou resultados de teste associados a este relatório. Portanto, não se afirma que a vulnerabilidade exista.

## 6. Recomendações de correção

Caso uma revisão autorizada confirme a hipótese:

1. Substituir a concatenação por consultas parametrizadas, enviando os valores separadamente da estrutura SQL.
2. Validar as entradas no servidor; essa medida complementa a parametrização, mas não a substitui.
3. Revisar consultas SQL dinâmicas, inclusive as usadas em procedimentos armazenados.
4. Aplicar o princípio do menor privilégio à conta usada pela aplicação no banco.
5. Evitar expor mensagens internas do banco de dados; tratar erros de forma segura.
6. Validar a correção somente em ambiente autorizado: verificar o uso de parâmetros, confirmar que entradas são tratadas como valores e verificar que o comportamento esperado foi preservado. Não há validação realizada neste exemplo.

## 7. Referências consultadas

- `knowledge/sql-injection.md` — definição, causas, impactos, identificação, prevenção e exemplo de consulta parametrizada.
- `knowledge/mitigacoes.md` — medidas de mitigação e orientações para validar correções de SQL Injection.
- `knowledge/seguranca-web.md` — classificação de risco considerando probabilidade e impacto, e regras para registrar limitações sem inventar evidências.
