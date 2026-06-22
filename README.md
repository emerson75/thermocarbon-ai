# ThermoCarbon AI - Painel de Observabilidade

Sistema autônomo de orquestração cognitiva e simulação de sensores para reengenharia molecular carbonácea.

## 🚀 Como Executar

### 1. Painel de Observabilidade (Interface Streamlit)
A interface gráfica é construída em Streamlit. Para iniciá-la, execute:
```bash
streamlit run app.py
```
> **Nota de Inicialização**: O Streamlit é carregado sob demanda. O orquestrador autônomo é executado em segundo plano em uma thread separada (`daemon`), iniciada assim que o primeiro cliente se conecta ao painel via navegador (geralmente em `http://localhost:8501`).

### 2. Executar o Orquestrador Manualmente (Sem Interface)
Se desejar rodar apenas a inteligência artificial cognitiva e as simulações dos sensores em segundo plano gravando dados continuamente no `state.json`, execute:
```bash
python orchestrator.py
```

---

## 📂 Estrutura do Projeto

* `app.py`: Interface de observabilidade e fragmentos de exibição em tempo real (Streamlit).
* `orchestrator.py`: Loop de controle contínuo que integra a IA com as leituras físicas.
* `state.json`: Arquivo dinâmico que mantém o estado da última leitura e tomada de decisão cognitiva (ignorado no Git).
* `core/`: Camada cognitiva e regras de negócio:
  * `engine.py`: Orquestração do ciclo da IA.
  * `interpreter.py`: Análise e classificação de riscos a partir dos sensores.
  * `formulator.py`: Cálculo de formulação adaptativa.
  * `controller.py`: Geração de setpoints operacionais.
  * `predictor.py`: Predição de qualidade final do carvão.
  * `reporter.py`: Gerador de relatórios técnicos automatizados.
  * `memory.py` / `database.py`: Armazenamento local de registros cognitivos e banco de matérias-primas.
* `sensors/`:
  * `simulator.py`: Simulador matemático de estado físico dos reatores.

---

## ⚙️ Controle de Versão (Git)

O repositório está configurado para desconsiderar arquivos de runtime e caches através do `.gitignore`:
* Pasta `__pycache__/` e arquivos `.pyc` (compilados do Python)
* Arquivo de estado dinâmico `state.json` (gerado a cada ciclo do simulador/IA)
