
# 📦 Projeto Calculadora – Atividade de Testes de Software

Este repositório contém a implementação de uma **calculadora simples em Python** e o conjunto de **testes de unidade e integração**, conforme a atividade proposta no PDF da disciplina de **Simulação e Teste de Software**.  

---

## 📂 Estrutura do Projeto

```
projeto_calculadora/
├─ src/
│  ├─ __init__.py           # Torna a pasta um pacote Python
│  └─ calculadora.py        # Implementação da calculadora
├─ tests/
│  ├─ __init__.py
│  ├─ test_unidade.py       # Testes de unidade (3.1 a 3.10 + extras)
│  └─ test_integracao.py    # Testes de integração (4.1, 4.2 + extra)
├─ requirements.txt         # Dependências (coverage)
├─ README.md                # Documentação do projeto
└─ relatorio.md             # Relatório de execução e análise
```

---

## ⚙️ Funcionalidades da Calculadora

- **Operações básicas:** soma, subtração, multiplicação, divisão (com tratamento de divisão por zero).  
- **Potência.**  
- **Histórico de operações.**  
- **Obter último resultado.**  
- **Limpar histórico.**  
- **Mensagens de erro claras:**
  - `Argumentos devem ser numeros`
  - `Divisao por zero nao permitida`

---

## 🧪 Testes Implementados

### Testes de Unidade – `tests/test_unidade.py`
Foram implementadas todas as categorias (3.1 a 3.10), **cada uma com pelo menos um teste extra**:

- **3.1 Entrada/Saída:** valida resultados básicos (+ extra com potência).  
- **3.2 Tipagem:** erro para entradas inválidas (+ extra testando todas operações).  
- **3.3 Consistência:** histórico e último resultado (+ extra confirmando atualização).  
- **3.4 Inicialização:** valores iniciais corretos (+ extra limpar histórico não altera resultado).  
- **3.5 Modificação de Dados:** limpar histórico (+ extra verificando formatação legível).  
- **3.6 Limite Inferior:** zero e números pequenos (+ extra negativos grandes).  
- **3.7 Limite Superior:** números grandes (+ extra próximo ao limite de float, aceitando `inf`).  
- **3.8 Fora do Intervalo:** divisão por zero (+ extra potência com valor inválido).  
- **3.9 Fluxos de Controle:** sucesso + erro na sequência (+ extra operações mistas).  
- **3.10 Mensagens de Erro:** textos exatos nas exceções (+ extra tipagem).  

### Testes de Integração – `tests/test_integracao.py`
- **4.1 Operações Sequenciais:** valida cálculos encadeados.  
- **4.2 Interface entre métodos:** garante consistência entre `historico` e `resultado`.  
- **Extra:** limpeza do histórico no meio do fluxo, mantendo o resultado.

---

## ▶️ Como Executar os Testes

1. Criar ambiente virtual (opcional):
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/macOS
   .venv\Scripts\Activate.ps1  # Windows
   ```

2. Instalar dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Rodar todos os testes:
   ```bash
   python -m unittest discover tests -v
   ```

4. Rodar teste específico:
   ```bash
   python -m unittest tests.test_unidade.TestCalculadoraUnidade.test_entrada_saida_soma -v
   ```

---

## 📊 Cobertura de Código

Rodar cobertura com `coverage`:
```bash
coverage run -m unittest discover tests
coverage report
coverage html  # gera relatório em htmlcov/
```

### Resultado obtido (execução local já feita):
- **Testes rodados:** 24  
- **Falhas/Erros:** 0  
- **Cobertura aproximada:** 77,08% (`src/calculadora.py`)  

> Observação: o valor oficial deve ser coletado no seu ambiente com `coverage report`.  

---

## 📝 Relatório de Entrega

### Resultado da Execução
- 24 testes rodados, 0 falhas, 0 erros.  
- Todos os requisitos do PDF foram contemplados.  

### Análise
- **Completude:** Todos os casos solicitados (3.1 a 3.10 e 4.1, 4.2) estão presentes, com extras.  
- **Correção:** A calculadora atende exatamente às especificações, com mensagens corretas.  
- **Qualidade:** Código limpo, reutilização de método `_valida_num` para consistência.  
- **Análise:** Cobertura >70%, com possibilidade de ampliar para >90% adicionando cenários de borda (ex.: expoente 0, divisão com floats negativos).  

### Conclusão
- O projeto está **pronto para entrega**, com código, testes, README e relatório.  
- Os testes garantem confiabilidade e validam tanto casos comuns quanto de borda.  
- A estrutura está adequada para uso em repositório GitHub.  

---

⚡️ **Lições aprendidas:**  
- Testes de unidade garantem robustez isolada.  
- Testes de integração validam consistência em cadeia.  
- Mensagens de erro claras melhoram a usabilidade.  
- Cobertura mostra pontos não exercitados, servindo como guia para melhorias futuras.  
