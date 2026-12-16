# RPP-1A — Rocket Project Prototype A

**Software · Simulação · Sistemas Embarcados · Análise com IA**

[Read the main README in English](README.md)

---

> **Este repositório é exclusivo do RPP-1A.** Aqui serão mantidos publicamente o código, a lógica das simulações, os códigos e firmwares da eletrônica à medida que forem desenvolvidos, além da documentação técnica desta versão. Os códigos e a lógica internos do RPP-1B e do RPP-1C não fazem parte deste repositório.

## Visão geral

O **RPP-1A (Rocket Project Prototype A)** é a primeira versão de desenvolvimento do programa RPP-1. É um projeto experimental de engenharia focado na integração entre simulação computacional, prototipagem física, eletrônica, software embarcado, aquisição de dados e análise com inteligência artificial.

A proposta é desenvolver modelos computacionais, construir um protótipo físico experimental com seus sistemas eletrônicos e, posteriormente, investigar como os dados medidos podem ser comparados com os resultados das simulações. Técnicas de Machine Learning e Deep Learning serão estudadas quando a quantidade e a qualidade dos dados experimentais justificarem seu uso.

O programa possui três versões:

| Versão | Função | Política do repositório |
|---|---|---|
| **RPP-1A** | Demonstrador tecnológico inicial e base de software/eletrônica experimental | Código, lógica de simulação e documentação públicos neste repositório |
| **RPP-1B** | Versão posterior de pesquisa experimental | Código e lógica internos não fazem parte deste repositório público |
| **RPP-1C** | Versão posterior de pesquisa avançada | Código e lógica internos não fazem parte deste repositório público |

Este repositório cobre **somente o RPP-1A**. As referências às versões posteriores servem apenas para explicar a organização do programa, sem divulgar seus projetos ou implementações.

## Metodologia de desenvolvimento

O RPP-1A está organizado em três etapas conectadas.

### 01 — Simulação computacional

Desenvolver algoritmos e modelos matemáticos/computacionais para executar cenários controlados de simulação.

Atividades planejadas:
- Definir a estrutura do software de simulação.
- Documentar hipóteses, entradas, saídas e unidades dos modelos.
- Implementar e documentar os algoritmos.
- Gerar conjuntos de dados rastreáveis.
- Registrar versões do software, parâmetros e limitações.

### 02 — Prototipagem física e eletrônica

Desenvolver o protótipo físico experimental e a infraestrutura eletrônica e de software associada ao RPP-1A.

Atividades planejadas:
- Desenvolver a arquitetura eletrônica e a instrumentação.
- Programar os subsistemas eletrônicos e microcontroladores selecionados.
- Desenvolver e documentar o firmware do RPP-1A.
- Implementar aquisição de dados de sensores, timestamps, armazenamento e registros de diagnóstico.
- Integrar hardware e software somente após revisão de compatibilidade dos componentes e dos procedimentos de bancada.

O repositório deverá reunir os códigos utilizados para programar **toda a eletrônica do RPP-1A**, conforme os firmwares forem desenvolvidos e verificados. Atualmente, não se afirma que a eletrônica ou o protótipo físico estejam concluídos.

### 03 — Análise e comparação com IA

Investigar métodos para comparar resultados computacionais com medições obtidas em experimentos físicos.

Atividades planejadas:
- Preservar a origem e a rastreabilidade dos dados simulados e medidos.
- Alinhar variáveis comparáveis, unidades, timestamps e condições de teste.
- Estabelecer comparações estatísticas básicas e métricas de erro.
- Avaliar métodos de Machine Learning e Deep Learning quando houver dados suficientes e representativos.
- Documentar hipóteses, metodologia de avaliação e limitações dos modelos.

A IA será uma ferramenta de análise, não um substituto para evidências experimentais. Nenhum modelo de Deep Learning do RPP-1A é declarado como treinado ou validado neste momento.

## Estado atual do repositório

O repositório está em desenvolvimento. Os estados abaixo separam o que já existe do que ainda está planejado.

| Estado | Significado |
|---|---|
| **Confirmado** | Direção ou decisão aprovada para o projeto |
| **Proposto** | Recurso planejado que ainda precisa ser implementado ou revisado |
| **Em estudo** | Tema em pesquisa, sem decisão técnica final |
| **Implementado** | Código ou documentação já presente no repositório |
| **Verificado** | Verificação específica executada e registrada |
| **Pendente de confirmação** | Informação ou decisão ainda não definida |

### Implementado e verificado

- Exemplo em Python que gera leituras fictícias semelhantes a dados de sensores.
- Saída CSV com identificação explícita `SIMULATED` e `synthetic_generator`.
- Arquivo CSV de exemplo com dados sintéticos.
- Testes automatizados básicos do gerador.

### Planejado ou em estudo

- Algoritmos e modelos de simulação computacional do RPP-1A.
- Protótipo físico e arquitetura eletrônica aprovada.
- Firmware e software de todos os subsistemas eletrônicos do RPP-1A.
- Instrumentação e aquisição de dados experimentais.
- Pipeline de dados para comparação rastreável entre simulação e medições.
- Análises com Machine Learning e Deep Learning após a existência de conjuntos de dados experimentais adequados.

O gerador Python atual é um exercício de software e dados. Seus valores fictícios não são medições físicas e não representam um modelo físico validado.

## Estrutura do repositório

```text
rpp-1a/
├── README.md
├── README.pt-BR.md
├── docs/
│   ├── 01-project-overview/
│   ├── 02-requirements/
│   ├── 03-system-architecture/
│   ├── 04-hardware/
│   ├── 05-embedded-software/
│   ├── 06-simulation/
│   ├── 07-telemetry-and-data/
│   ├── 08-computer-vision/
│   ├── 09-testing/
│   ├── 10-decisions-and-risks/
│   ├── 11-roadmap/
│   └── 12-ai-analysis/
├── simulation/
├── embedded/
├── telemetry/
├── computer-vision/
├── data/
├── experiments/
├── assets/
└── tests/
```

Pastas reservadas para trabalhos futuros não significam que os recursos já estejam implementados.

## Como começar

### Requisitos

- Python 3.10 ou superior.
- Git (opcional, para clonar e controlar versões).
- Nenhum hardware físico ou pacote Python de terceiros é necessário para o primeiro exemplo.

### Clonar o repositório

A URL atualmente utilizada é:

```bash
git clone https://github.com/eliabedasilvasantos/sweeps-rpp1.git
cd sweeps-rpp1
```

### Executar o exemplo de dados sintéticos

```bash
python simulation/examples/generate_sensor_data.py
```

Por padrão, o programa cria:

```text
data/generated/sensor_readings.csv
```

Para gerar cinco registros reproduzíveis:

```bash
python simulation/examples/generate_sensor_data.py --count 5 --seed 42
```

### Executar os testes

```bash
python -m unittest discover -s tests -v
```

### Campos dos dados sintéticos

| Campo | Significado |
|---|---|
| `timestamp_utc` | Timestamp sintético em UTC |
| `source` | Origem dos dados; atualmente `synthetic_generator` |
| `data_status` | Classificação da origem; atualmente `SIMULATED` |
| `temperature_c` | Valor fictício semelhante a temperatura |
| `humidity_percent` | Valor fictício semelhante a umidade |
| `pressure_hpa` | Valor fictício semelhante a pressão |

Esses valores são gerados para exercícios de software. Não são leituras de sensores físicos, dados de calibração ou resultados experimentais.

## Documentação

| Documento | Finalidade |
|---|---|
| [Visão geral](docs/01-project-overview/PROJECT_OVERVIEW.md) | Objetivo, limites e política de versões |
| [Glossário](docs/01-project-overview/GLOSSARY.md) | Termos técnicos |
| [Escopo e estado](docs/02-requirements/SCOPE_AND_STATUS.md) | Itens confirmados, propostos e implementados |
| [Arquitetura](docs/03-system-architecture/SYSTEM_ARCHITECTURE.md) | Arquitetura conceitual de software e dados |
| [Registro de hardware](docs/04-hardware/HARDWARE_REGISTER.md) | Categorias de componentes e questões em aberto |
| [Firmware](docs/05-embedded-software/FIRMWARE_STUDY.md) | Plano de software embarcado e firmware da eletrônica |
| [Simulação](docs/06-simulation/SIMULATION_PLAN.md) | Desenvolvimento das simulações |
| [Dados e telemetria](docs/07-telemetry-and-data/DATA_FORMAT.md) | Rastreabilidade e dados simulados/medidos |
| [Visão computacional](docs/08-computer-vision/VISION_PLAN.md) | Estudo de processamento de imagens |
| [Verificação inicial](docs/09-testing/INITIAL_VERIFICATION.md) | Verificações efetivamente executadas |
| [Decisões e riscos](docs/10-decisions-and-risks/DECISION_LOG.md) | Decisões, pendências e riscos |
| [Roadmap](docs/11-roadmap/ROADMAP.md) | Sequência de desenvolvimento |
| [Plano de análise com IA](docs/12-ai-analysis/AI_ANALYSIS_PLAN.md) | Comparação entre dados simulados e experimentais |

## Princípios de engenharia

- **Evidências antes de afirmações:** plano, diagrama ou simulação não equivalem a teste físico.
- **Dados rastreáveis:** cada conjunto deve identificar origem, estado, unidades e condições relevantes.
- **Reprodutibilidade:** registrar versões de software, parâmetros, hipóteses e resultados.
- **Implementação incremental:** desenvolver e verificar um módulo por vez.
- **Separação de versões:** este repositório contém apenas materiais públicos do RPP-1A.
- **Segurança:** nunca enviar senhas, tokens, chaves de API, dados pessoais privados ou outros segredos.

## Limites de escopo e segurança

Este repositório cobre desenvolvimento de software, simulação computacional, instrumentação geral e tratamento de dados, firmware eletrônico para experimentos controlados de bancada e análise de conjuntos de dados experimentais.

Não fornece instruções de propulsão, materiais energéticos, armamento, orientação, controle de voo ou procedimentos operacionais de lançamento/voo. Não se afirma a existência de veículo operacional, sistema pronto para voo ou capacidade aeroespacial validada.

## Disponibilidade pública e reutilização

O repositório do RPP-1A é publicamente acessível e destina-se a documentar o código e a lógica de desenvolvimento desta versão. Uma licença formal de reutilização deverá ser escolhida e adicionada antes que terceiros presumam que podem redistribuir ou incorporar o código em outros projetos. A visibilidade pública, por si só, não concede essas permissões.

---

<p align="center">
  <strong>RPP-1A — Rocket Project Prototype A</strong><br />
  <em>Modelar. Construir. Medir. Comparar.</em>
</p>
