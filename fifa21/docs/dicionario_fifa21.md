# Dicionário de dados: FIFA 21

Descrição das 77 colunas de [fifa21 raw data v2.csv](../data/fifa21%20raw%20data%20v2.csv): 18.979 jogadores, sem tratamento. Os tipos são os que o pandas infere ao ler o arquivo. O notebook [distribuicao_fifa21.ipynb](../notebooks/distribuicao_fifa21.ipynb) mostra a distribuição de cada coluna.

Os valores descritos são os do arquivo. No notebook, `Height` e `Weight` são convertidas para números em cm e kg. Algumas colunas aparecem como texto mesmo sendo numéricas, porque trazem unidade ou símbolo junto (veja [Formatos](#formatos)).

## Identificação

| Coluna | Tipo | Descrição | Faz sentido usar como input? |
|---|---|---|---|
| `ID` | inteiro | Identificador do jogador no sofifa. É a chave única; o nome não é (veja [Observações](#observacoes)).| Não |
| `Name` | texto | Nome abreviado, no formato "inicial. sobrenome" (ex.: `L. Messi`). | Não |
| `LongName` | texto | Nome completo (ex.: `Lionel Messi`). | Não |
| `photoUrl` | texto | Link para a foto do jogador no CDN do sofifa. | Não |
| `playerUrl` | texto | Link para a página do jogador no sofifa. | Não |
| `Nationality` | texto | País de nacionalidade. São 164 valores distintos. | Talvez |

## Idade e avaliação

| Coluna | Tipo | Descrição | Faz sentido usar como input? |
|---|---|---|---|
| `Age` | inteiro | Idade em anos, na data de coleta dos dados. | Sim |
| `↓OVA` | inteiro | *Overall*: nota geral do jogador de 0 a 100, na posição em que ele está listado. O nome traz uma seta porque essa é a coluna pela qual o site do sofifa ordena. | Sim |
| `POT` | inteiro | *Potential*: nota máxima que se estima que o jogador pode alcançar. | Sim |
| `BOV` | inteiro | *Best Overall*: maior nota geral do jogador entre as posições em que ele joga. |  Sim |
| `Best Position` | texto | Posição principal do jogador (ex.: `RW`, `CB`, `GK`). | Sim |
| `Positions` | texto | Todas as posições em que o jogador pode atuar, separadas por vírgula (ex.: `RW, ST, CF`). | Sim |

## Clube e contrato

| Coluna | Tipo | Descrição | Faz sentido usar como input? |
|---|---|---|---|
| `Club` | texto | Clube atual. Vale `No Club` quando o jogador está sem clube (237 casos no arquivo). | Sim, mas no fifa não é levado em consideração|
| `Contract` | texto | Período do contrato no formato `ano inicial ~ ano final` (ex.: `2019 ~ 2022`). Para empréstimos, traz a data em que o empréstimo termina, seguida de `On Loan`. | Sim, mas no fifa, eu acho que, não é levado em consideração |
| `Joined` | data | Data em que o jogador entrou no clube atual (ex.: `Jul 1, 2019`). | Não |
| `Loan Date End` | data | Data de término do empréstimo. Preenchida só para jogadores emprestados (1.013 casos). | Não |
| `Value` | valor | Valor de mercado, em euros. Veja [Formatos](#formatos). | Target |
| `Wage` | valor | Salário semanal, em euros. Veja [Formatos](#formatos). | Acho que não, vou testar |
| `Release Clause` | valor | Cláusula de rescisão, em euros. `€0` indica que o jogador não tem cláusula (1.261 casos). |  Sim |

## Físico e perfil

| Coluna | Tipo | Descrição | Faz sentido usar como input? |
|---|---|---|---|
| `Height` | texto | Altura. Quase sempre em centímetros (ex.: `170cm`). Em 40 linhas vem em pés e polegadas (ex.: `6'2"`). | Acho que não |
| `Weight` | texto | Peso. Quase sempre em quilogramas (ex.: `72kg`). Em 40 linhas vem em libras (ex.: `183lbs`). | Acho que não |
| `Preferred Foot` | texto | Pé preferido: `Right` ou `Left`. | Acho que não |
| `W/F` | texto | *Weak foot*: habilidade com o pé fraco, de 1 a 5 estrelas (ex.: `4 ★`). | Acho que sim |
| `SM` | texto | *Skill moves*: habilidade de dribles, de 1 a 5 estrelas (ex.: `4★`). | Acho que sim |
| `A/W` | texto | *Attacking work rate*: intensidade com que o jogador participa do ataque. Valores: `Low`, `Medium`, `High`. | Sim |
| `D/W` | texto | *Defensive work rate*: intensidade com que o jogador participa da defesa. Valores: `Low`, `Medium`, `High`. | Sim |
| `IR` | texto | *International reputation*: reputação internacional, de 1 a 5 estrelas. | Sim |

## Atributos principais

Seis atributos que resumem o jogador. Não há fórmula exata no arquivo para eles; trate-os como notas agregadas, de 0 a 100.
Todos serão usados como input.

| Coluna | Descrição |
|---|---|
| `PAC` | *Pace*: velocidade. Aproximadamente ligado a `Acceleration` e `Sprint Speed`. | 
| `SHO` | *Shooting*: finalização. Ligado a `Finishing`, `Shot Power`, `Long Shots`, `Volleys` e `Penalties`. |
| `PAS` | *Passing*: passe. Ligado a `Vision`, `Crossing`, `FK Accuracy`, `Short Passing` e `Long Passing`. |
| `DRI` | *Dribbling*: drible. Ligado a `Agility`, `Balance`, `Reactions`, `Ball Control` e `Dribbling`. |
| `DEF` | *Defending*: defesa. Ligado a `Interceptions`, `Heading Accuracy`, `Marking`, `Standing Tackle` e `Sliding Tackle`. |
| `PHY` | *Physical*: física. Ligado a `Jumping`, `Stamina`, `Strength` e `Aggression`. |

## Atributos detalhados

Cada atributo vai de 0 a 100 e todos vão ser usados como entrada.

| Coluna | Descrição |
|---|---|
| `Crossing` | Qualidade de cruzamentos. |
| `Finishing` | Capacidade de finalizar as chances. |
| `Heading Accuracy` | Precisão de cabeceio. |
| `Short Passing` | Precisão de passes curtos. |
| `Volleys` | Qualidade de chutes de primeira. |
| `Dribbling` | Capacidade de drible. |
| `Curve` | Capacidade de dar efeito à bola. |
| `FK Accuracy` | Precisão em cobranças de falta. |
| `Long Passing` | Precisão de passes longos. |
| `Ball Control` | Controle de bola. |
| `Acceleration` | Aceleração. |
| `Sprint Speed` | Velocidade de sprint. |
| `Agility` | Agilidade. |
| `Reactions` | Reação a situações de jogo. |
| `Balance` | Equilíbrio. |
| `Shot Power` | Força do chute. |
| `Jumping` | Impulsão. |
| `Stamina` | Resistência física. |
| `Strength` | Força física. |
| `Long Shots` | Chutes de longa distância. |
| `Aggression` | Agressividade nos duelos. |
| `Interceptions` | Capacidade de interceptar passes. |
| `Positioning` | Posicionamento no ataque. |
| `Vision` | Visão de jogo. |
| `Penalties` | Cobrança de pênaltis. |
| `Composure` | Sangue-frio em situações de pressão. |
| `Marking` | Marcação. |
| `Standing Tackle` | Desarme em pé. |
| `Sliding Tackle` | Desarme deslizando. |
| `GK Diving` | Defesas com mergulho (goleiros). |
| `GK Handling` | Domínio da bola (goleiros). |
| `GK Kicking` | Chutes e lançamentos (goleiros). |
| `GK Positioning` | Posicionamento (goleiros). |
| `GK Reflexes` | Reflexos (goleiros). |

## Totais por grupo

Somas de outras colunas: os sete primeiros grupos e `Total Stats` vêm dos atributos detalhados, e `Base Stats` vem dos atributos principais. Todas as somas foram verificadas no arquivo e batem em todas as linhas. `Composure` não entra em nenhum grupo. Todos serão usados como input.

| Coluna | Soma de | Descrição |
|---|---|---|
| `Attacking` | `Crossing`, `Finishing`, `Heading Accuracy`, `Short Passing`, `Volleys` | Total de ataque. |
| `Skill` | `Dribbling`, `Curve`, `FK Accuracy`, `Long Passing`, `Ball Control` | Total de habilidade técnica. |
| `Movement` | `Acceleration`, `Sprint Speed`, `Agility`, `Reactions`, `Balance` | Total de movimentação. |
| `Power` | `Shot Power`, `Jumping`, `Stamina`, `Strength`, `Long Shots` | Total de força. |
| `Mentality` | `Aggression`, `Interceptions`, `Positioning`, `Vision`, `Penalties` | Total de mentalidade. |
| `Defending` | `Marking`, `Standing Tackle`, `Sliding Tackle` | Total de defesa. |
| `Goalkeeping` | `GK Diving`, `GK Handling`, `GK Kicking`, `GK Positioning`, `GK Reflexes` | Total de goleiro. |
| `Total Stats` | Soma dos sete grupos acima | Soma geral dos atributos detalhados, exceto `Composure`. |
| `Base Stats` | `PAC`, `SHO`, `PAS`, `DRI`, `DEF`, `PHY` | Soma dos seis atributos principais. |

## Outras colunas

| Coluna | Tipo | Descrição | Faz sentido usar como input? |
|---|---|---|---|
| `Hits` | texto | Popularidade do jogador, segundo a fonte. Vem como número, às vezes com `K` para milhares (ex.: `1.6K`). Há 2.595 valores ausentes. A definição exata não consta no arquivo. | A definir |

## Formatos

Estas colunas misturam número e texto, então o pandas as lê como texto:

- **Valores monetários** (`Value`, `Wage`, `Release Clause`): símbolo `€`, com sufixo `K` (mil) ou `M` (milhão). Exemplos: `€560K` = 560.000; `€103.5M` = 103.500.000; `€850` = 850. Quando não há sufixo, o valor já está em euros.
- **Altura** (`Height`): `cm` no sufixo, na maioria das linhas. Em 40 linhas, o formato é pés e polegadas, como `6'2"`.
- **Peso** (`Weight`): `kg` no sufixo, na maioria das linhas. Em 40 linhas, o formato é `lbs`.
- **Estrelas** (`W/F`, `SM`, `IR`): número seguido de `★`. A grafia tem ou não espaço antes do símbolo, mas o conteúdo é o mesmo.
- **Datas** (`Joined`, `Loan Date End`): formato `Mês dia, ano`, como `Jul 1, 2019`.

## Datasets separados

[preparar_fifa21.py](../src/preparar_fifa21.py) gera dois arquivos em `fifa21/data/`, com as mesmas 77 colunas e `Height` e `Weight` em cm e kg:

| Arquivo | Critério | Linhas |
|---|---|---|
| `goleiros.csv` | `Best Position` igual a `GK` | 2.075 |
| `jogadores_linha.csv` | demais posições | 16.904 |

Nos goleiros, `PAC`, `SHO`, `PAS`, `DRI` e `PHY` repetem `GK Diving`, `GK Handling`, `GK Kicking`, `GK Reflexes` e `GK Positioning`.

<a id="observacoes"></a>
## Observações

- **Chave:** use `ID` para identificar jogadores. `Name` se repete em 1.059 linhas, porque nomes abreviados são comuns.
- **Posições:** `Best Position` aparece em `Positions` em 83% das linhas. Nos 17% restantes, a posição principal não está na lista de posições do jogador.
- **Clube:** o nome de vários clubes começa com quebras de linha (`\n\n\n\n`). Não foi removido, para manter o arquivo como veio.
- **Valores zerados:** `Value` é `€0` em 248 linhas e `Release Clause` é `€0` em 1.261. Trate-os como ausência de dado ou de cláusula, conforme a análise.
- **Colunas vazias:** `Loan Date End` é nula para quem não está emprestado, e `Hits` é nula em 2.595 linhas.
