# IC03-v1.1 — Base estruturada de premissas para a IC04 (§7, D07)

**A IC04 não foi iniciada.** Este documento só organiza insumos. Não define preço, remuneração, margem, subsídio nem orçamento de piloto.

## 1. Arquivos (`resultados-v1.1/ic04/`)

| Arquivo | Conteúdo |
|---|---|
| `cenarios_esforco.csv` (168) | Por cenário × modalidade × frequência: os seis candidatos; esforço **menor / intermediário / maior** (bruto e bloco de 30); V3 como controle; limite superior das faixas dos autores; classes nas 5 fronteiras |
| `sensibilidade_erro_dimensionamento.csv` (1.372) | Real = estimado × 0,7…1,3 (H-LAB): minutos que faltam ou sobram em relação ao bloco vendido. Nota D05: término antecipado com escopo cumprido preserva a remuneração |
| `composicoes_demanda_hipoteticas.json` + `composicoes_demanda_resultado.csv` (30) | Três composições H-LAB por porte: A compactos predominantes; B equilibrada; C grandes predominantes. Mostram esforço médio ponderado e fração acima de cada fronteira. **Não são demanda real nem probabilidade** |
| `premissas_e_dependencias.csv` (16) | P-01 a P-16 |

## 2. Premissas e dependências

| Id | Tema | Valor ou faixa | Natureza |
|---|---|---|---|
| P-01 | Esforço por modelo | 6 candidatos + V3 controle | hipótese dos autores; nenhuma medição |
| P-02 | Frequência | Claude ×1,2 avulsa; GPT e Instinct neutros; V3 valor único | regra dos autores |
| P-03 | Pesada e pré-mudança | Claude ×1,75; GPT por componente; V3 7,5; Instinct AUSENTE | regra dos autores; nada validado |
| P-04 | Fronteiras | 8h; 8h30; 9h; 9h30; 10h | analíticas (D04); validação jurídica pendente |
| P-05 | Duas profissionais | sobrecarga 0 / 10 / 25% | H-LAB |
| P-06 | Dois dias | +15 / +30 min por visita | H-LAB |
| P-07 | Dia com dois atendimentos | deslocamento 30/60/90; pausa 0/30/60; trajeto 0/60/120 | H-LAB |
| P-08 | Erro de dimensionamento | ×0,7…1,3 | H-LAB |
| P-09 | Composição da demanda | H-MIX-A/B/C | H-LAB |
| P-10 | Faixas de incerteza | camada de cada autor | não estatísticas |
| P-11 | Arredondamento | bloco de 30, piso 3h | regra histórica (comercial) |
| P-12 | Preço, remuneração, margem | **não definidos** | IC04 / fundador |
| P-13 | Pesada × avulsa (Claude) | fator 1,75 ou 2,1; faixa do autor 1,5–2,0 | questão aberta |
| P-14 | Margem implícita do arredondamento | 11–16 min (bloco 30); 25–33 min (hora inteira) | matriz sintética |
| P-15 | Premissa de produto | escopo integral × janela priorizada | decisão do fundador, não tomada |
| P-16 | Remuneração no término antecipado | integral com escopo e qualidade (D05) | deliberação D05 |

## 3. Leituras úteis para a IC04 (hipóteses, não conclusões)

- [I] Use o intervalo **menor → maior** dos candidatos como faixa de esforço, com a V3 como cenário pessimista. Não selecione fórmula por margem (D07).
- [F] Convencional: no máximo 6 de 28 cenários acima de 8h. Pesada: até 23.
- [I] O custo de subdimensionar é maior que o de superdimensionar: qualidade, sobrecarga e escopo incompleto. A `sensibilidade_erro_dimensionamento.csv` mostra a magnitude em minutos.
- [I] Uma ou várias profissionais e as fronteiras mudam o custo de mão de obra de forma não linear: deslocamento, segunda visita e sobrecarga.

## 4. Limitações

- Nenhum dado real de duração, demanda, deslocamento ou eficiência de equipe.
- Os candidatos são correlacionados e podem estar todos na ponta baixa.
- Frequências sintéticas (28 cenários) não são demanda.
- Validação jurídica e decisões de produto pendentes.
