# Planejador

Aplicação desenvolvida em Python que utiliza um Large Language Model (LLM) para transformar objetivos descritos em linguagem natural em planos de ação estruturados, divididos em etapas claras, graduais e executáveis.

## Sobre o projeto

O Planejador tem como objetivo auxiliar pessoas que possuem uma tarefa ou objetivo, mas não sabem exatamente por onde começar ou como organizar as ações necessárias para alcançá-lo.

A aplicação recebe uma descrição textual do objetivo do usuário, envia uma solicitação ao modelo de linguagem e apresenta como resultado uma sequência lógica de etapas que orientam sua execução.

O objetivo é facilitar a organização e o planejamento de atividades profissionais, acadêmicas e pessoais.

## Funcionamento

O fluxo da aplicação é composto pelas seguintes etapas:

1. O usuário informa um objetivo por meio do chat.
2. A aplicação recebe o texto e constrói uma solicitação para o LLM.
3. O modelo interpreta o objetivo e elabora um planejamento.
4. A aplicação recebe a resposta e apresenta as etapas ao usuário.

## Exemplo de utilização

**Entrada:**

> Preciso fazer um trabalho sobre o futebol brasileiro, relacionando o esporte com o mercado financeiro.

**Saída esperada:**

Para alcançar esse objetivo, o modelo pode gerar etapas como:

- [ ] Estudar as principais competições nacionais de futebol.
- [ ] Pesquisar os fatores que influenciam o valor de mercado dos jogadores.
- [ ] Entender como funciona a arrecadação financeira dos clubes.
- [ ] Investigar quais agentes econômicos se beneficiam da indústria do futebol.
- [ ] Organizar as informações pesquisadas e estruturar o trabalho.

## Engenharia de Prompt

Para orientar o comportamento do modelo, foi desenvolvido um prompt com instruções específicas para a elaboração dos planejamentos.

**Prompt utilizado:**

```text
Você é um planejador de objetivos especializado em
decompor metas em etapas claras, específicas e executáveis.

Considere o objetivo recebido pelo usuário.

Divida esse objetivo em uma sequência gradual de etapas,
de modo que a conclusão de todas elas permita alcançar
o objetivo final.

Cada etapa deve:
- Representar uma ação concreta.
- Ser clara e compreensível.
- Respeitar a ordem lógica de execução.
- Contribuir diretamente para o objetivo final.

Defina a quantidade de etapas de acordo com a
complexidade do objetivo, evitando etapas redundantes
ou desnecessárias.

Apresente apenas a lista de etapas no formato:
[ ] Etapa
```

### Técnicas utilizadas

- **Role Prompting:** definição do papel do modelo como planejador de objetivos.
- **Context Injection:** fornecimento do objetivo informado pelo usuário como contexto.
- **Task Decomposition:** decomposição do objetivo em etapas menores e executáveis.
- **Output Formatting:** definição de um formato específico para a apresentação da resposta.
- **Constraints:** estabelecimento de critérios e restrições para orientar a geração das etapas.

## Tecnologias utilizadas

- Python 3.12.10.
- LLM disponibilizado pela instituição (Devel).
- Bibliotecas gradio e openai.
- Docker e Docker Desktop.
- Git e GitHub.

## Pré-requisitos

Para executar e preparar o projeto, são necessários:

- Python em uma versão atual.
- pip.
- Docker Desktop instalado e em execução.
- Git.

## Instalação e execução local

Clone o repositório:

```bash
git clone https://github.com/Luiiz-Henrique/TrendsIA-P0-Primeiro_fluxo_com_LLM
```

Acesse a pasta do projeto:

```bash
cd P0
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure as variáveis de ambiente necessárias para acessar o LLM institucional, conforme as orientações da instituição.

Execute a aplicação:

```bash
python main.py
```

## Docker

O projeto utiliza Docker para empacotar a aplicação e suas dependências em uma imagem, permitindo sua execução no ambiente disponibilizado pela instituição.

### 1. Preparação

Certifique-se de que o Docker Desktop esteja instalado e em execução.

Acesse a pasta do projeto, onde se encontra o arquivo `Dockerfile`:

```bash
cd P0
```

### 2. Construção da imagem

Construa a imagem Docker utilizando a arquitetura `linux/amd64`, conforme exigido pelo ambiente de execução da instituição.

```bash
docker build --platform linux/amd64 -t [IDENTIFICADOR_DO_ALUNO] .
```

Substitua `[IDENTIFICADOR_DO_ALUNO]` pelo identificador definido pela instituição, seguindo a regra de nomenclatura.

O ponto final indica que o contexto de construção é o diretório atual, onde está localizado o Dockerfile.

### 3. Verificação da imagem

Verifique se a imagem foi criada:

```bash
docker images
```

### 4. Exportação da imagem

Após a construção, exporte a imagem para um arquivo TAR:

```bash
docker save --platform linux/amd64 -o [IDENTIFICADOR_DO_ALUNO].tar [IDENTIFICADOR_DO_ALUNO]
```

O arquivo TAR gerado será utilizado para enviar a aplicação à plataforma Devel LLM Portal.

### 5. Envio ao Devel LLM Portal

Acesse o portal disponibilizado pela instituição:

[Devel LLM Portal](https://devel-llm.eastus.cloudapp.azure.com/)

Na plataforma:

1. Acesse a opção **Enviar container**.
2. Informe a porta interna utilizada pela aplicação: `8080`.
3. Configure as variáveis de ambiente, caso sejam necessárias.
4. Selecione o arquivo TAR gerado anteriormente.
5. Clique em **Enviar** e aguarde a conclusão do upload.

### 6. Inicialização e acesso

Após o envio:

1. Localize o container no dashboard.
2. Clique em **Iniciar**.
3. Aguarde a inicialização do ambiente.
4. Verifique os logs para identificar possíveis erros.
5. Acesse a aplicação pela porta pública disponibilizada pela plataforma, quando aplicável.

**Observação:** o endereço do LLM institucional é acessível somente às aplicações executadas dentro do ambiente da instituição.

## Estrutura do projeto

```text
P0/
├── Dockerfile
├── main_teste.py
├── main.py
├── README.md
└── requirements.txt
```

## Protótipo e experimentação local (main_teste.py)

Durante o desenvolvimento do projeto, foi criado um protótipo utilizando Python e Gradio com o objetivo de testar a interface de interação com o usuário e estruturar o fluxo de funcionamento do Planejador.

Nessa etapa, foram exploradas instruções (*prompts*) para orientar a decomposição de objetivos em etapas executáveis, além de uma proposta de filtro para identificar mensagens relacionadas a metas.

O protótipo serviu como base para validar a organização da interação e orientar a implementação da versão final, que utiliza a LLM disponibilizada pela instituição.

**Observação:** esse protótipo possui finalidade experimental e não representa necessariamente a implementação utilizada na entrega final.

## Capacitação Trendes IA

Este projeto faz parte do **P0 — Primeiro fluxo com LLM**, desenvolvido durante a capacitação Trendes IA, utilizando a abordagem de Programação Orientada a Projetos (POP).

O objetivo desta etapa é desenvolver uma primeira aplicação funcional em Python, integrando um modelo de linguagem por meio de sua interface programática.

**Nível Atual:** Básico — Primeiro fluxo funcional.

**Tag da entrega:** `p0-basico`
