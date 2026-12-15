# Detector de Fake News 🚧

Este projeto tem como objetivo desenvolver um sistema de detecção automática de fake news em português, utilizando **Processamento de Linguagem Natural (PLN)** e **Deep Learning**.

Atualmente, o projeto está passando por uma reestruturação arquitetural, com a migração de uma arquitetura baseada em microserviços para um monólito, visando simplificar o desenvolvimento, facilitar a manutenção e reduzir a complexidade operacional.

## Objetivos futuros

- Investigar e calibrar o comportamento do modelo, especialmente em relação à **overconfidence** (excesso de confiança nas predições) e à falta de calibração das probabilidades.
- Evoluir para uma classificação multiclasse, contemplando as categorias: Fake, Real e Sensacionalista.
- Incorporar técnicas de Visão Computacional para auxiliar na verificação de imagens e vídeos.

## Arquitetura

Inicialmente, o projeto foi desenvolvido utilizando uma arquitetura de microserviços, escolha motivada pelo interesse em explorar e aprofundar os conhecimentos nesse modelo arquitetural.

Entretanto, considerando que se trata de um projeto individual, optou-se pela migração para uma arquitetura monolítica. Essa mudança busca simplificar o desenvolvimento, facilitar a manutenção e reduzir a complexidade operacional, mantendo a separação de responsabilidades entre os módulos da aplicação.

## Modelo de Machine Learning

O modelo utilizado é o **BERTimbau Base** (`neuralmind/bert-base-portuguese-cased`), um modelo baseado na arquitetura BERT, pré-treinado para o processamento de textos em português.

Foi realizado o **fine-tuning** do modelo para a tarefa de classificação binária de notícias, distinguindo entre:

- **Fake News:** notícias classificadas como falsas.
- **Notícias verdadeiras:** notícias classificadas como reais.

O BERTimbau Base possui as seguintes características:

- 12 camadas de *encoders*;
- Arquitetura baseada em Transformer;
- Pré-treinamento em língua portuguesa.

## Frontend

O frontend é responsável por fornecer a interface de interação com o usuário, permitindo a inserção do texto de uma notícia e a visualização do resultado da classificação.

Sua responsabilidade se concentra na captura dos dados de entrada, comunicação com o backend e apresentação das respostas retornadas pela aplicação.

**Tecnologias utilizadas:**

- **React:** biblioteca utilizada para a construção da interface.
- **Axios:** responsável pela realização de requisições HTTP e comunicação com o backend.
- **MUI (Material UI):** biblioteca de componentes que facilita a construção de interfaces consistentes, acessíveis e reutilizáveis.

## Backend

O backend atua como intermediário entre o frontend e o modelo de Machine Learning, concentrando as regras de negócio e a comunicação entre os componentes da aplicação.

Suas principais responsabilidades incluem:

- Receber e validar as requisições HTTP contendo os textos das notícias;
- Acionar o serviço responsável pela inferência do modelo;
- Retornar as predições em formato estruturado;
- Gerenciar a persistência de dados, incluindo o histórico de consultas;
- Centralizar aspectos relacionados à segurança da aplicação.

## Base de dados

A base de dados utilizada consiste em um corpus em português para detecção automática de fake news, apresentado no trabalho acadêmico de Monteiro et al. (2018), publicado no evento PROPOR 2018.

**Referência:**

> Monteiro, R. A., Santos, R. L. S., Pardo, T. A. S., de Almeida, T. A., Ruiz, E. E. S., & Vale, O. A. (2018).
>
> *Contributions to the Study of Fake News in Portuguese: New Corpus and Automatic Detection Results.*
>
> In: Villavicencio, A. et al. (eds.) **Computational Processing of the Portuguese Language (PROPOR 2018)**. Lecture Notes in Computer Science, vol. 11122. Springer, Cham.

## Como executar o projeto

### Pré-requisitos

- Java (versão compatível com o projeto);
- Docker e Docker Compose;
- Git.

### 1. Execução em modo de desenvolvimento

Para executar a aplicação localmente, mantendo o banco de dados PostgreSQL em um container Docker, siga os passos abaixo.

**1. Subir o container do PostgreSQL:**

```bash
docker compose up -d postgres
```

**2. Criar o banco de dados:**

```bash
docker exec -it fake-news-postgres psql -U postgres -c "CREATE DATABASE detector_fake_news;"
```

**3. Executar o backend:**

Carregue as variáveis de ambiente e execute o backend:

```bash
set -a && source .env && set +a && ./gradlew bootRun

``


**4. Executar o modelo:**

Na raiz do diretório do modelo, execute:

```bash
python3 app.py
```

**Obs**: antes de executar o modelo, recomenda-se criar um ambiente virtual e instalar as dependências do requirements.txt.

**5. Executar o frontend:**

Na raiz do diretório do frontend, execute:

```bash
npm run dev
```


### 2. Execução completa com Docker

Para construir as imagens e iniciar os serviços definidos no `docker-compose.yml`, execute:

```bash
docker compose up -d --build
```

Esse comando realiza o build das imagens necessárias e inicia os containers em segundo plano.

Para acompanhar os logs dos serviços:

```bash
docker compose logs -f
```

Para interromper os containers:

```bash
docker compose down
```

---

*Projeto em desenvolvimento. Novas funcionalidades e melhorias arquiteturais estão sendo implementadas continuamente.*