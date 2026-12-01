# Relatório didático — possível SQL Injection

> Material exclusivamente didático sobre uma aplicação fictícia. O cenário abaixo é hipotético: não representa observações, evidências ou resultados de uma análise real. Nenhuma aplicação foi acessada e nenhum teste foi executado. A vulnerabilidade não está confirmada.

## 1. Identificação do cenário

- **Aplicação:** Portal Acadêmico (fictícia)
- **Ambiente:** hipotético, não acessado
- **Tema da análise:** possível SQL Injection (SQLi)
- **Escopo deste relatório:** explicação conceitual e recomendações preventivas, sem inspeção de código ou testes
- **Status:** hipótese não verificada; não há evidências coletadas

Para fins didáticos, considera-se apenas a possibilidade hipotética de uma funcionalidade do portal receber dados do usuário e usá-los em uma consulta SQL. Não se afirma que essa funcionalidade exista ou que o portal construa consultas dessa maneira.

## 2. Descrição da possível vulnerabilidade

SQL Injection ocorre quando dados não confiáveis são incorporados diretamente à estrutura de uma consulta SQL, podendo alterar a lógica do comando executado pelo banco de dados. Um padrão que pode causar essa falha é construir consultas por concatenação de texto com entradas do usuário, em vez de enviar os valores separadamente por parâmetros vinculados.

No Portal Acadêmico fictício, isso seria uma hipótese a verificar em uma análise autorizada — não um achado. Sem examinar como as consultas são construídas, não é possível afirmar que exista SQLi.

## 3. Classificação de risco — provisória

**Classificação: indeterminada (provisória).** Não há dados ou evidências sobre a implementação, a exposição de uma eventual funcionalidade, a probabilidade de exploração ou as permissões da conta do banco. Portanto, não é possível atribuir de forma fundamentada um nível baixo, médio, alto ou crítico ao Portal Acadêmico.

Caso uma SQLi fosse confirmada, seus impactos poderiam ser significativos; o risco concreto dependeria das condições observadas e deveria ser reavaliado com evidências obtidas em ambiente autorizado. Esta classificação não confirma vulnerabilidade nem representa uma avaliação real do portal.

## 4. Possíveis impactos

Se a vulnerabilidade existisse e fosse explorável, os impactos possíveis descritos na base de conhecimento incluem:

- Acesso não autorizado a informações e leitura de dados confidenciais.
- Alteração ou exclusão de registros e comprometimento da integridade do banco.
- Execução de operações administrativas, dependendo das permissões concedidas à conta usada pela aplicação.

Esses impactos são possibilidades gerais, não efeitos observados no Portal Acadêmico.

## 5. Recomendações de mitigação

Como medidas preventivas ou corretivas, recomenda-se:

1. Usar consultas parametrizadas, mantendo os valores do usuário separados da estrutura SQL.
2. Evitar a concatenação de entradas não confiáveis em comandos SQL.
3. Validar as entradas no servidor; essa validação complementa, mas não substitui, a parametrização.
4. Aplicar o princípio do menor privilégio à conta de banco de dados usada pela aplicação.
5. Não expor mensagens internas ou erros detalhados do banco aos usuários.
6. Revisar consultas SQL dinâmicas, inclusive as utilizadas em procedimentos armazenados.

Uma análise futura, se autorizada, poderia verificar a construção das consultas e a existência de parâmetros vinculados. Nenhuma verificação ou validação foi realizada para este relatório.

## 6. Referências à base de conhecimento

- `knowledge/sql-injection.md` — definição, causas, possíveis impactos, pontos de identificação e prevenção de SQLi.
- `knowledge/mitigacoes.md` — recomendações de correção, incluindo parametrização, validação de entradas, menor privilégio e tratamento de erros.
- `knowledge/seguranca-web.md` — princípios de segurança, impactos gerais de SQLi e critérios para classificar riscos sem afirmar vulnerabilidades sem evidências.
