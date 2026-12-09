# Assistente financeiro em Python com inteligência artificial

Prova de conceito desenvolvida em um Trabalho de Conclusão de Curso de Sistemas de Informação da Universidade de Araraquara (UNIARA).

O protótipo recebe uma planilha financeira, calcula indicadores localmente e permite consultar um resumo dos dados por meio de perguntas em linguagem natural, utilizando a API Gemini, do Google.

## Autores

- Gabrielle Spinelli Gagliardi Mauri.
- Felipe Dallilo — coautor e orientador.

## Funcionalidades

- Leitura de uma planilha por vez, nos formatos CSV ou XLSX.
- Validação dos campos obrigatórios e dos valores financeiros.
- Seleção de um mês ou de todos os registros disponíveis.
- Cálculo de receitas, despesas e saldo dos lançamentos.
- Apresentação de totais por categoria.
- Consulta à IA utilizando a pergunta e um resumo do período selecionado.

Os cálculos são realizados pelo Python, com valores representados em centavos inteiros. O modelo de linguagem recebe os resultados para elaborar uma resposta textual.

## Arquivos

| Arquivo | Finalidade |
|---|---|
| `aplicativo.py` | Interface desenvolvida com Streamlit. |
| `financeiro.py` | Leitura, validação, cálculos e comunicação com a API. |
| `requirements.txt` | Bibliotecas e versões utilizadas no projeto. |
| `planilha_exemplo.xlsx` | Base sintética para demonstração. |
| `avaliacao_validacao.csv` | Registros históricos de testes funcionais. |
| `avaliacao_ia.csv` | Registros históricos de consultas e respostas da IA. |

## Requisitos

O projeto foi desenvolvido no Windows com Python 3.13.4.

As dependências estão especificadas em `requirements.txt`:

- Streamlit 1.67.0.
- pandas 3.1.1.
- openpyxl 3.1.5.

Para consultar a IA, também são necessários acesso à internet e uma chave da API Gemini.

A disponibilidade de modelos, cotas e eventual modalidade gratuita depende das condições do provedor e da conta utilizada.

## Instalação no Windows

Baixe o repositório em **Code → Download ZIP**, extraia os arquivos e abra o CMD na pasta extraída.

Crie o ambiente virtual:

```bat
python -m venv .venv
```

Ative o ambiente:

```bat
.venv\Scripts\activate
```

Instale as dependências:

```bat
python -m pip install -r requirements.txt
```

## Execução

Com o ambiente virtual ativado e o terminal na pasta do projeto, execute:

```bat
python -m streamlit run aplicativo.py
```

Abra no navegador o endereço exibido pelo Streamlit.

## Como utilizar

1. Envie `planilha_exemplo.xlsx` ou outra planilha compatível.
2. Selecione o período desejado no filtro.
3. Confira os indicadores e os totais por categoria.
4. Abra a configuração de acesso à IA e informe sua chave.
5. Digite uma pergunta sobre o período selecionado.
6. Confirme o envio da pergunta e do resumo ao Google.
7. Envie a consulta e confira a resposta nos indicadores e nas tabelas.

Sem uma planilha carregada, a aplicação apresenta indicadores zerados e solicita o envio de um arquivo. Esses zeros não representam uma análise financeira.

Cada consulta é independente. Perguntar sobre outro mês não altera automaticamente o filtro.

## Estrutura da planilha

A planilha deve conter estas colunas:

| Coluna | Descrição | Exemplo |
|---|---|---|
| `data` | Data do lançamento. | `2026-01-05` |
| `tipo` | Natureza da movimentação: `receita` ou `despesa`. | `receita` |
| `categoria` | Classificação do lançamento. | `Vendas` |
| `valor` | Valor positivo, com até duas casas decimais. | `5000,00` |

As datas podem ser informadas nos formatos `AAAA-MM-DD` ou `DD/MM/AAAA`.

Em arquivos XLSX, é utilizada a primeira aba. Para CSV, recomenda-se UTF-8, ponto e vírgula como separador e vírgula decimal.

Exemplo de CSV:

```csv
data;tipo;categoria;valor
2026-01-05;receita;Vendas;5000,00
2026-01-06;despesa;Aluguel;1200,00
```

O código aceita de 1 a 5.000 lançamentos e até 30 categorias. A interface limita o arquivo a aproximadamente 2 MB. Esses limites foram definidos para a demonstração.

## Base sintética

A planilha de exemplo contém 18 lançamentos fictícios, distribuídos entre janeiro e março de 2026.

| Período | Receitas | Despesas | Saldo dos lançamentos |
|---|---:|---:|---:|
| Janeiro de 2026 | R$ 6.500,00 | R$ 3.400,00 | R$ 3.100,00 |
| Fevereiro de 2026 | R$ 8.000,00 | R$ 4.050,00 | R$ 3.950,00 |
| Março de 2026 | R$ 5.000,00 | R$ 4.230,00 | R$ 770,00 |
| Todos | R$ 19.500,00 | R$ 11.680,00 | R$ 7.820,00 |

O saldo corresponde à diferença entre receitas e despesas dos registros selecionados. Não inclui saldo inicial e não representa necessariamente saldo bancário ou lucro contábil.

## Configuração da inteligência artificial

Na versão de `financeiro.py` disponibilizada:

- Provedor: Google, pela API Gemini.
- Identificador padrão do modelo: `gemini-3.1-flash-lite`.
- Interface da API: `v1beta`.
- Método: `generateContent`.
- Temperatura: `0.1`.
- Limite de saída: `1200` tokens.
- Tempo limite de comunicação: `40` segundos.

O identificador do modelo não constitui um registro imutável de sua revisão interna. Mudanças no serviço hospedado podem afetar a disponibilidade e as respostas.

O texto integral das instruções está na variável `orientacao`, dentro da função `perguntar_ia`, em `financeiro.py`.

A requisição envia a pergunta e um resumo estruturado do período. O arquivo original e a lista completa dos lançamentos individuais não são incluídos nessa requisição.

## Avaliações históricas

Segundo informação da autora, os testes históricos foram realizados entre **15 e 23 de novembro de 2026**.

Os CSVs não registram data e hora de cada tentativa, revisão interna do modelo ou versão das instruções por execução.

- `avaliacao_validacao.csv` contém quatro cenários preenchidos de testes funcionais.
- `avaliacao_ia.csv` contém oito registros preenchidos, correspondentes a sete perguntas distintas e um reteste de previsão, além de duas linhas vazias.
- A consulta sobre saldo bancário discutida no artigo não consta nesse CSV; sua análise foi baseada em capturas de execução.
- A coluna `correta` registra o atendimento ao critério definido para cada consulta. Um resultado marcado como `0` pode conter informação parcialmente correta.

Esses registros foram produzidos durante o desenvolvimento, com alterações nas instruções. Não constituem uma avaliação padronizada com repetições na mesma configuração e não devem ser usados para apresentar uma taxa geral de acerto do sistema.

As novas repetições padronizadas solicitadas na revisão do artigo ainda não estão incluídas nesses arquivos.

## Avaliação padronizada de dezembro de 2026

Em 08/12/2026, foram registradas 24 tentativas nas condições previstas, três por pergunta, incluindo três consultas complementares. Foram obtidas 21 respostas textuais: 16 atenderam integralmente aos critérios, duas parcialmente e três não atenderam. Houve três falhas técnicas, mantidas no conjunto. Os resultados estão em avaliacao_repeticoes.csv; o protocolo, os critérios e o registro completo de 27 execuções também estão disponíveis neste repositório. As três execuções com filtro divergente foram excluídas apenas da análise principal.

## Limitações

- O protótipo é uma demonstração acadêmica, sem validação para uso financeiro empresarial real.
- Não realiza previsões, integração bancária ou recomendações de investimento.
- Não consolida automaticamente várias planilhas.
- Não mantém memória de conversa.
- A validação estrutural não comprova a veracidade dos registros nem elimina lançamentos duplicados.
- As respostas da IA podem ser incompletas ou interpretar incorretamente os indicadores.
- Foi observado um caso em que o saldo dos lançamentos foi apresentado como resposta a uma pergunta sobre saldo bancário.
- A disponibilidade da consulta depende da API e da conexão.
- Não houve avaliação com participantes nem medição de ganho de produtividade.

Os resultados se restringem aos casos executados e não garantem comportamento equivalente em novas consultas.

## Privacidade e credenciais

O processamento financeiro é realizado localmente, mas a consulta à IA transmite a pergunta e o resumo financeiro ao serviço externo do Google.

Utilize a base fictícia para demonstrações. A aplicação não implementa anonimização automática dos conteúdos enviados.

Informe a chave da API somente no campo apropriado da aplicação. Não publique chaves, arquivos de credenciais ou a pasta `.venv` no repositório.

## Relação com o artigo

Este repositório reúne os artefatos do projeto para apoiar a consulta ao código e a reprodutibilidade da demonstração descrita no artigo.

A existência do repositório não substitui a avaliação experimental nem comprova a confiabilidade das respostas da IA.
