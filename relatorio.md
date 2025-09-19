
# Relatório dos Testes

Este relatório resume a execução dos testes, cobertura e eventuais correções.

## Resultado da Execução (nesta máquina)
(Será preenchido automaticamente abaixo quando os testes forem executados neste ambiente.)

## Cobertura de Código
Sugerido usar `coverage.py` (veja README). Abaixo segue um cálculo aproximado usando `trace` da biblioteca padrão quando disponível.

## Problemas Encontrados e Soluções
- Nenhum bug funcional encontrado após implementação conforme o enunciado.
- Melhorias: extraímos uma função privada `_valida_num` para reduzir duplicação e manter a regra de tipagem consistente.

## Lições Aprendidas
- **Testes de Unidade** validam entradas/saídas, tipos e limites de forma isolada por método.
- **Testes de Integração** validam o funcionamento em cadeia e a interface entre métodos (`historico` e `resultado`).
- Testes de mensagens de erro garantem UX melhor ao usuário, com mensagens claras.
- Cobertura auxilia a identificar trechos não exercitados pelos testes.

    ---
    ## Resultado da Execução (automático)

    - Testes executados: 24
    - Falhas: 0
    - Erros: 0
    - Skips: 0

    ### Saída do runner
    ```
    test_integracao_historico_resultado (test_integracao.TestCalculadoraIntegracao.test_integracao_historico_resultado) ... ok
test_integracao_limpeza_historico_no_meio (test_integracao.TestCalculadoraIntegracao.test_integracao_limpeza_historico_no_meio) ... ok
test_operacoes_sequenciais (test_integracao.TestCalculadoraIntegracao.test_operacoes_sequenciais) ... ok
test_consistencia_historico (test_unidade.TestCalculadoraUnidade.test_consistencia_historico) ... ok
test_consistencia_ultimo_resultado (test_unidade.TestCalculadoraUnidade.test_consistencia_ultimo_resultado) ... ok
test_divisao_por_zero (test_unidade.TestCalculadoraUnidade.test_divisao_por_zero) ... ok
test_entrada_saida_potencia (test_unidade.TestCalculadoraUnidade.test_entrada_saida_potencia) ... ok
test_entrada_saida_soma (test_unidade.TestCalculadoraUnidade.test_entrada_saida_soma) ... ok
test_entrada_saida_subtrair_multiplicar_dividir (test_unidade.TestCalculadoraUnidade.test_entrada_saida_subtrair_multiplicar_dividir) ... ok
test_fluxos_divisao (test_unidade.TestCalculadoraUnidade.test_fluxos_divisao) ... ok
test_fluxos_operacoes_mistas (test_unidade.TestCalculadoraUnidade.test_fluxos_operacoes_mistas) ... ok
test_inicializacao (test_unidade.TestCalculadoraUnidade.test_inicializacao) ... ok
test_inicializacao_limpar_nao_reseta_resultado (test_unidade.TestCalculadoraUnidade.test_inicializacao_limpar_nao_reseta_resultado) ... ok
test_limite_inferior (test_unidade.TestCalculadoraUnidade.test_limite_inferior) ... ok
test_limite_inferior_negativos (test_unidade.TestCalculadoraUnidade.test_limite_inferior_negativos) ... ok
test_limite_superior (test_unidade.TestCalculadoraUnidade.test_limite_superior) ... ok
test_limite_superior_float (test_unidade.TestCalculadoraUnidade.test_limite_superior_float) ... ok
test_mensagens_erro (test_unidade.TestCalculadoraUnidade.test_mensagens_erro) ... ok
test_mensagens_erro_tipagem (test_unidade.TestCalculadoraUnidade.test_mensagens_erro_tipagem) ... ok
test_modificacao_historico (test_unidade.TestCalculadoraUnidade.test_modificacao_historico) ... ok
test_modificacao_historico_formatacao (test_unidade.TestCalculadoraUnidade.test_modificacao_historico_formatacao) ... ok
test_potencia_valor_invalido (test_unidade.TestCalculadoraUnidade.test_potencia_valor_invalido) ... ok
test_tipagem_invalida (test_unidade.TestCalculadoraUnidade.test_tipagem_invalida) ... ok
test_tipagem_invalida_todas_operacoes (test_unidade.TestCalculadoraUnidade.test_tipagem_invalida_todas_operacoes) ... ok

----------------------------------------------------------------------
Ran 24 tests in 0.001s

OK
    ```

    ## Cobertura (estimativa via trace)
    - Arquivo: src/calculadora.py
    - Linhas executáveis: 48
    - Linhas cobertas: 37
    - Cobertura aproximada: 77.08%
