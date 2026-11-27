# Dicionário de dados: Heart Failure Prediction

Descrição das colunas de [heart.csv](../data/heart.csv): 918 pacientes, 11 features e 1 variável alvo. As estatísticas vêm de [distribuicao_heart.ipynb](../notebooks/distribuicao_heart.ipynb).

## Resumo

| Coluna | Tipo | Unidade ou valores |
|---|---|---|
| `Age` | numérica | anos |
| `Sex` | categórica | M, F |
| `ChestPainType` | categórica | TA, ATA, NAP, ASY |
| `RestingBP` | numérica | mm Hg |
| `Cholesterol` | numérica | mg/dl |
| `FastingBS` | binária | 0, 1 |
| `RestingECG` | categórica | Normal, ST, LVH |
| `MaxHR` | numérica | batimentos por minuto |
| `ExerciseAngina` | binária | Y, N |
| `Oldpeak` | numérica | depressão do segmento ST |
| `ST_Slope` | categórica ordenada pela forma do traçado | Up, Flat, Down |
| `HeartDisease` | **alvo** binário | 0, 1 |

## Features numéricas

| Coluna | Mínimo | Mediana | Média | Máximo | r com o alvo |
|---|---|---|---|---|---|
| `Age` | 28 | 54 | 53,5 | 77 | 0,282 |
| `RestingBP` | 80 | 130 | 132,5 | 200 | 0,118 |
| `Cholesterol` | 85 | 237 | 244,6 | 603 | 0,104 |
| `MaxHR` | 60 | 138 | 136,8 | 202 | −0,400 |
| `Oldpeak` | −2,6 | 0,6 | 0,89 | 6,2 | 0,404 |

`r` é a correlação ponto-bisserial. Em `RestingBP` e `Cholesterol`, os zeros foram excluídos.

### `Age`
Idade do paciente, em anos.

### `RestingBP`
Pressão arterial medida em repouso, em mm Hg. A descrição original não informa se é sistólica ou diastólica.

**Atenção:** há 1 valor igual a 0 (0,11%), fisicamente impossível. Trate como ausente.

### `Cholesterol`
Colesterol sérico, ou seja, a concentração de colesterol no sangue. A descrição original traz a unidade `mm/dl`; pela ordem de grandeza, o correto é presumivelmente **mg/dl**.

**Atenção:** há 172 valores iguais a 0 (18,74%), que devem ser tratados como ausentes. A ausência está associada ao alvo: 88,4% desses pacientes têm doença cardíaca, contra 47,7% dos demais.

### `MaxHR`
Frequência cardíaca máxima atingida pelo paciente, em batimentos por minuto.

### `Oldpeak`
Medida da depressão do segmento ST no eletrocardiograma. Em geral, refere-se à depressão induzida pelo exercício em relação ao repouso. O segmento ST é o trecho do traçado entre a contração dos ventrículos e a sua recuperação.

**Atenção:** há 13 valores negativos. Eles podem representar elevação do segmento ST, mas isso não consta na descrição original.

## Features categóricas e binárias

Nas tabelas abaixo, "com doença" é a porcentagem de pacientes de cada categoria com `HeartDisease = 1`. A média geral é de 55,3%.

### `Sex`
Sexo do paciente. V de Cramér: 0,305.

| Valor | Significado | Pacientes | Com doença |
|---|---|---|---|
| `M` | masculino | 725 (79,0%) | 63,2% |
| `F` | feminino | 193 (21,0%) | 25,9% |

### `ChestPainType`
Tipo de dor no peito. V de Cramér: 0,540.

| Valor | Significado | Pacientes | Com doença |
|---|---|---|---|
| `TA` | angina típica: dor com características clássicas de falta de irrigação do coração | 46 (5,0%) | 43,5% |
| `ATA` | angina atípica: dor com apenas parte dessas características | 173 (18,8%) | 13,9% |
| `NAP` | dor não anginosa: dor sem características de angina | 203 (22,1%) | 35,5% |
| `ASY` | assintomático: sem dor no peito | 496 (54,0%) | 79,0% |

### `FastingBS`
Indica se a glicemia em jejum é alta. V de Cramér: 0,267.

| Valor | Significado | Pacientes | Com doença |
|---|---|---|---|
| `0` | até 120 mg/dl | 704 (76,7%) | 48,0% |
| `1` | acima de 120 mg/dl | 214 (23,3%) | 79,4% |

### `RestingECG`
Resultado do eletrocardiograma em repouso. V de Cramér: 0,109.

| Valor | Significado | Pacientes | Com doença |
|---|---|---|---|
| `Normal` | sem alterações | 552 (60,1%) | 51,6% |
| `ST` | anormalidade da onda ST-T: inversão da onda T e/ou elevação ou depressão do segmento ST maior que 0,05 mV | 178 (19,4%) | 65,7% |
| `LVH` | hipertrofia ventricular esquerda (aumento da parede do ventrículo esquerdo) provável ou definitiva pelos critérios de Estes | 188 (20,5%) | 56,4% |

### `ExerciseAngina`
Indica se o exercício provocou angina (dor no peito). V de Cramér: 0,494.

| Valor | Significado | Pacientes | Com doença |
|---|---|---|---|
| `N` | não | 547 (59,6%) | 35,1% |
| `Y` | sim | 371 (40,4%) | 85,2% |

### `ST_Slope`
Inclinação do segmento ST no pico do exercício. V de Cramér: 0,623.

| Valor | Significado | Pacientes | Com doença |
|---|---|---|---|
| `Up` | ascendente | 395 (43,0%) | 19,7% |
| `Flat` | plano | 460 (50,1%) | 82,8% |
| `Down` | descendente | 63 (6,9%) | 77,8% |

## Variável alvo

### `HeartDisease`

| Valor | Significado | Pacientes |
|---|---|---|
| `0` | normal (sem doença cardíaca) | 410 (44,7%) |
| `1` | com doença cardíaca | 508 (55,3%) |

## Observações de uso

- As porcentagens e correlações mostram associação nesta amostra, não causa. Não servem como critério clínico.
- A amostra tem muito mais homens que mulheres, o que pode limitar a generalização de um modelo.
