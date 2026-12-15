# RPP-1 — Guia de início em português

Este guia acompanha o [README principal em inglês](README.md) e apresenta os primeiros passos para navegar e estudar o projeto.

## O que é o RPP-1?

O **RPP-1 — Rocket Prototype Project** é um laboratório conceitual de pesquisa e aprendizado organizado pela **SWEEPS Aerospace Technologies**. O projeto usa um conceito em formato de foguete como contexto para estudar software, dados simulados, sensores, sistemas embarcados, telemetria, processamento de imagens e documentação de experimentos.

> **Importante:** o RPP-1 está em fase de conceito, pesquisa e aprendizado. Este repositório não representa um foguete operacional, um sistema pronto para voo ou uma tecnologia aeroespacial validada.

## Como interpretar os estados

- **Confirmado:** informação explicitamente estabelecida.
- **Proposto:** ideia que ainda precisa ser avaliada.
- **Em estudo:** assunto pesquisado, sem decisão final.
- **Implementado:** código ou recurso que existe e foi verificado.
- **Pendente de confirmação:** informação incompleta, conflitante ou ainda não validada.

Atualmente, o primeiro exemplo implementado é um programa em Python que gera leituras fictícias e as salva em CSV. Não é necessário possuir sensores ou qualquer hardware para executá-lo.

## Por onde começar

1. `docs/01-project-overview/PROJECT_OVERVIEW.md` — visão geral do projeto.
2. `docs/01-project-overview/GLOSSARY.md` — glossário para iniciantes.
3. `docs/02-requirements/SCOPE_AND_STATUS.md` — o que está confirmado, proposto e pendente.
4. `docs/04-hardware/HARDWARE_REGISTER.md` — categorias de componentes em estudo.
5. `docs/11-roadmap/ROADMAP.md` — sequência sugerida de aprendizado.

## Executar o primeiro programa

Requisitos: Python 3.10 ou mais recente. Não é necessário instalar bibliotecas adicionais.

Abra um terminal na pasta principal do repositório e execute:

```bash
python simulation/examples/generate_sensor_data.py
```

O programa cria o arquivo:

```text
data/generated/sensor_readings.csv
```

Para gerar cinco registros com valores aleatórios reproduzíveis:

```bash
python simulation/examples/generate_sensor_data.py --count 5 --seed 42
```

Todas as linhas possuem `data_status=SIMULATED` e `source=synthetic_generator`. Isso significa que são dados fictícios, não medições de sensores físicos.

## Executar os testes

```bash
python -m unittest discover -s tests -v
```

## Como registrar um experimento

Copie um dos modelos em `experiments/templates/` e preencha objetivo, data, equipamentos ou software usados, procedimento, resultado esperado, resultado observado, limitações e próximos passos. Não registre resultados que não foram observados.

## Sobre as imagens conceituais

Cinco imagens históricas foram revisadas e catalogadas em `assets/concept-art/`. Os arquivos binários das imagens ainda não estão na árvore Git atual porque a integração de envio disponível aceita apenas arquivos de texto; os originais permanecem no pacote ZIP local do projeto. Algumas artes contêm marcas, nomes e anotações de versões anteriores. Não são fotografias de um protótipo construído nem desenhos de engenharia aprovados. Dimensões, componentes e demais anotações continuam sujeitos a confirmação. Consulte o registro em `assets/concept-art/README.md`.

## Próximo passo recomendado

Comece pelo simulador de dados em Python. Aprenda a executar o programa, abrir o CSV e entender cada coluna. Depois, estude Python básico, arquivos, Git e fundamentos de sensores antes de avançar para qualquer integração física.
