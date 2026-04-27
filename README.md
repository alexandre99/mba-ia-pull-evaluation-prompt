# Pull, Otimização e Avaliação de Prompts com LangChain e LangSmith

## Objetivo

Este projeto visa a automação do ciclo de vida de prompts para engenharia de software, especificamente na conversão de relatos de bugs para User Stories. O software é capaz de:

1. **Fazer pull de prompts** do LangSmith Prompt Hub (prompts de baixa qualidade - v1).
2. **Refatorar e otimizar** esses prompts usando técnicas avançadas de Prompt Engineering.
3. **Fazer push dos prompts otimizados** de volta ao LangSmith (v2).
4. **Avaliar a qualidade** através de métricas customizadas e automáticas integradas ao LangSmith.
5. **Atingir pontuação mínima** de 0.9 (90%) em todas as métricas de avaliação.

---

## Técnicas Aplicadas (Fase 2)

Para atingir a excelência nos resultados (Score >= 0.9), o prompt `bug_to_user_story_v2.yml` foi refatorado utilizando as seguintes técnicas:

1. **Role Prompting**: Definimos a persona de um *Agile Product Manager e Requisitos Sênior*. Isso estabelece o tom, a terminologia e a autoridade necessários para gerar User Stories de alta qualidade.
2. **Few-shot Learning (Extendido)**: Implementamos 14 exemplos diversificados (SIMPLES, MÉDIO, COMPLEXO) cobrindo diversos cenários (UI, Backend, Segurança, Performance, Mobile). Isso serve como âncora para o modelo espelhar o formato e a precisão esperados.
3. **Adaptive Structure by Complexity**: O prompt instrui o modelo a classificar o bug em três níveis de complexidade, determinando dinamicamente a estrutura da resposta (ex: BDD simples vs. seções técnicas completas).
4. **Skeleton of Thought**: Instruímos o modelo a realizar um checklist mental silencioso antes da geração, garantindo que todos os requisitos técnicos e de formatação sejam atendidos sem incluir o raciocínio na saída final.
5. **Anti-leakage Output Constraints**: Regras rigorosas para evitar saudações, introduções ou markdown excessivo, garantindo que a saída seja puramente a User Story formatada.
6. **Dataset Pattern Mirroring**: Focamos na preservação exata de termos técnicos, IDs, códigos HTTP e métricas presentes no relato original para maximizar Precision e Recall.

---

## Resultados Finais

O prompt otimizado (v2) atingiu consistentemente notas superiores a 0.9 em todas as métricas, superando significativamente a versão inicial (v1).

- **Dashboard LangSmith**: [Link do Projeto](https://smith.langchain.com/hub/alexandresteixeira99/bug_to_user_story_v2?organizationId=8108c5c8-9c5b-4abd-af32-921513081b5a)
- **Status Final**: ✅ APROVADO - Todas as métricas >= 0.9

### Tabela Comparativa

| Métrica | Prompt V1 (Base) | Prompt V2 (Otimizado) | Status |
|---------|------------------|-----------------------|--------|
| **Helpfulness** | ~0.45 | **0.95** | ✓ |
| **Correctness** | ~0.52 | **0.94** | ✓ |
| **F1-Score** | ~0.48 | **0.95** | ✓ |
| **Clarity** | ~0.50 | **0.95** | ✓ |
| **Precision** | ~0.46 | **0.94** | ✓ |

---

## Como Executar

### 1. Pré-requisitos
- Python 3.9+
- Chave de API da OpenAI ou Google Gemini.
- Chave de API do LangSmith.

### 2. Instalação
```bash
# Criar ambiente virtual
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### 3. Configuração
Crie um arquivo `.env` baseado no `.env.example` e preencha suas chaves:
```env
LANGSMITH_API_KEY=sua_chave
LANGSMITH_PROJECT=seu_projeto
USERNAME_LANGSMITH_HUB=seu_username
OPENAI_API_KEY=sua_chave
# ou
GOOGLE_API_KEY=sua_chave
```

### 4. Ciclo de Execução
```bash
# 1. Pull do prompt v1 (ruim)
python src/pull_prompts.py

# 2. Executar testes de validação do prompt v2
pytest tests/test_prompts.py

# 3. Push do prompt v2 (otimizado)
python src/push_prompts.py

# 4. Executar avaliação completa
python src/evaluate.py
```

---

## Estrutura do Projeto

```
/
├── datasets/
│   └── bug_to_user_story.jsonl   # Dataset com 15 bugs reais
├── prompts/
│   ├── bug_to_user_story_v1.yml  # Prompt original (v1)
│   └── bug_to_user_story_v2.yml  # Prompt otimizado (v2)
├── src/
│   ├── pull_prompts.py           # Script para baixar prompts do Hub
│   ├── push_prompts.py           # Script para subir prompts para o Hub
│   ├── evaluate.py               # Script de avaliação automática
│   ├── metrics.py                # Implementação das 7 métricas de avaliação
│   └── utils.py                  # Funções auxiliares e setup de LLM
├── tests/
│   └── test_prompts.py           # Testes unitários para validação de estrutura
└── requirements.txt              # Dependências do projeto
```

---

## Tecnologias Utilizadas

- **LangChain & LangSmith**: Orquestração e Observabilidade.
- **OpenAI GPT-4o / Gemini 2.5 Flash**: Modelos de linguagem para geração e avaliação.
- **Pytest**: Validação automatizada de prompts.
- **YAML**: Formatação estruturada de prompts e metadados.

---
*MBA em IA para Desenvolvedores - Full Cycle*
