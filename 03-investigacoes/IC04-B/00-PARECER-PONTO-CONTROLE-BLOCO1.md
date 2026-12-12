# IC04-B — Parecer do ponto de controle do Bloco 1 (texto integral)

Registro: texto colado pelo fundador na sessão de origem em 12/12/2026, transcrito sem alteração abaixo da linha. Vale junto com `00-COMANDO-IC04-B.md` e `00-AUTORIZACAO-IC04-B.md`; as restrições anteriores permanecem.

---

IC04-B — Parecer do ponto de controle e continuidade

O ChatGPT realizou uma revisão independente e direcionada dos materiais do Bloco 1, diretamente no GitHub, incluindo o registro de parâmetros, a metodologia matemática, o motor financeiro e os testes.

O parecer é favorável com ressalvas condicionantes.

Preserve integralmente o Bloco 1 original. Antes de iniciar os cálculos do Bloco 2, realize uma complementação denominada Bloco 1.1.

Ajustes obrigatórios

01 — Remuneração e preços

- Não tratar as faixas hipotéticas como limites das fronteiras econômicas.
- Não converter a referência CCT em remuneração horária observada.
- Corrigir a comparação premium C09, distinguindo R$250 por 4h de R$330 por 8h.
- Comparar escopos e durações equivalentes.
- Preservar o posicionamento B como diretriz aprovada; A e C são comparadores.

02 — Monetização

- Distinguir comissão sobre preço total, comissão sobre preço excluindo reembolsos, acréscimo sobre repasse, taxa fixa e modelos híbridos.
- Explicitar os denominadores dos percentuais.
- Não confundir percentual de comissão com margem ou contribuição.
- Preservar a remuneração da profissional nos descontos financiados pela Marilene. Outros cenários devem ser identificados como contrafactuais, não alternativas aprovadas.

03 — Pagamentos

- Impedir combinações indevidas de tarifas de Stripe, Asaas e outros modelos.
- Garantir que a seleção do fornecedor e do produto determine corretamente todos os componentes de custo.
- Distinguir cobrança, split, conta ativa, repasse, antecipação e estorno.
- Manter lacunas não verificadas explicitamente identificadas.

04 — Registro único

- Garantir que os cenários econômicos sejam efetivamente carregados do registro versionado de parâmetros.
- Identificar e eliminar valores econômicos implícitos ou divergentes nos valores padrão do código.
- Incluir a quantidade de serviços durante a relação com cada profissional, atualmente utilizada como 40 no código, no registro de hipóteses.
- Distinguir valores publicados de pontos médios e outras derivações.
- Testar a detecção de IDs duplicados.

05 — Horas e dimensionamento

Distinguir:

- Esforço estimado.
- Horas contratadas.
- Horas efetivamente trabalhadas.
- Horas remuneradas.
- Horas comprometidas, incluindo deslocamentos, intervalos e espera.

Preservar integralmente D05 e a responsabilidade da Marilene pelos próprios erros.

Testar conclusão antecipada e subdimensionamento efetivos, sem reduzir indevidamente o repasse nem cobrar da cliente pelo erro da Marilene.

06 — Caixa e aquisição

- Separar CAC amortizado na economia unitária do desembolso efetivo de aquisição no fluxo de caixa.
- Verificar possível dupla contagem entre aquisição/qualificação da profissional, segurança documental e entrevista humana.
- Complementar a estimativa média de capital de giro com cenários de descasamento financeiro e picos de necessidade de caixa.

07 — Fronteiras matemáticas

- Revisar a alegação de linearidade das funções.
- Reconhecer que a fórmula de preço com divisão por (1 − taxa) não é linear na taxa.
- Implementar método adequado para fronteiras não lineares e por trechos.
- Validar domínio, existência e precisão das raízes.
- Distinguir fronteiras antes e depois da aquisição e dos custos fixos.
- Não apresentar equilíbrio quando não existir contribuição positiva suficiente.

08 — Custos e delegabilidade

- Distinguir manutenção tecnológica, consumo de IA e mensageria.
- Não generalizar a baixa relevância dos custos variáveis de tecnologia para o custo tecnológico integral.
- Separar funções efetivamente executadas pelo fundador das terceirizadas, inclusive em cenários mistos.
- Evitar dupla contagem de perdas por fraude, cancelamento, retrabalho e exceções.
- Considerar capacidade humana e custos em degraus na expansão.

09 — Testes adicionais

Criar testes específicos para as correções anteriores, incluindo casos extremos, premissas inválidas e situações que possam inverter o sinal da contribuição.

Não limitar a validação à aprovação dos 34 testes anteriores.

Continuidade

Preserve o Bloco 1.1 em commit separado, documentando cada apontamento, sua avaliação, correção ou contraponto fundamentado e os testes correspondentes.

Se os ajustes forem concluídos satisfatoriamente, sem novas lacunas impeditivas ou decisões estratégicas necessárias, está autorizada a continuidade automática para o Bloco 2, sem novo ponto de controle intermediário.

Ao final do Bloco 2, publique os resultados e aguarde autorização expressa antes do Bloco 3.

Autorizadas até 20 buscas gratuitas para o Bloco 2, respeitando o limite acumulado de 40 buscas da IC04-B.

Nenhuma despesa externa está autorizada.

Permanecem válidas todas as restrições anteriores, incluindo preservação dos originais, publicação exclusivamente na branch claude/ic04b-laboratorio, ausência de merge e nenhuma alteração na produção ou na main.
