# Táticas FM27

Dezenove táticas (três por técnico, mais quatro extras do Giovani, duas do Keller e uma do Casca), montadas dentro das regras de `managers_tactics.md` e da identidade de `managers.md`. Roles, posições e custos conferidos contra `game_data/roles.json`, `game_data/instructions_ui.json` e `game_data/instructions.json`.

**Status:** propostas, ainda sem jogo no save. Viram config (`configs/<time>/<nome>.json`) quando aprovadas.

## Como ler

- **Slot `AML → ML`**: o jogador ocupa AML na forma com bola e ML na forma sem bola. A role sem bola tem que valer para o slot **sem bola**. A ligação entre os slots das duas formas é suposição nossa (o ponta desce pra linha do meio, o meia da AMC sobe pra dupla de ataque quando a forma sem bola tem dois atacantes); confirmar na tela.
- **Linha de roles**: `IP/OOP` em ordem posicional, no formato da coluna `Roles` da planilha.
- **Cx**: complexidade da role com bola + da role sem bola.
- **Team instructions**: só as escolhidas; tudo o que não aparece fica na opção neutra (Standard / Balanced / Mixed / No / Keep Ball in Play). Custo entre parênteses; `?` = Time Wasting, cujo custo não está confirmado.
- **Player instructions**: role com bola + instruções do jogador nunca passam de 4.
- **Tweaks**: ordens de beira de campo durante o jogo (lista e regras em `managers_tactics.md` 0.5 e na seção de tweaks de cada técnico). No máximo dois ligados ao mesmo tempo.


---

## 1. Giovani

Mentality entre cautious e attacking. Roles antes da forma; duas camadas de proteção no meio sem bola; três atrás da bola na saída.

### 1.1 `relógio`

> *Tudo no lugar, tudo no tempo certo.*

- **Forma com bola:** `4-2-3-1 DM AM Wide`
- **Forma sem bola:** `4-4-1-1 2DM`
- **Mentality:** balanced
- **Linha de roles:** `BPGK/GK, IFB/FB, BPCB/CB, CB/CCB, WB/HFB, DLP/SDM, DM/DM, W/TWM, AP/TAM, IW/TWM, CF/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Inside Full-Back | Full-Back | 1+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Holding Full-Back | 0+1 |
| DM | Deep-Lying Playmaker | Screening Defensive Midfielder | 1+1 |
| DM | Defensive Midfielder | Defensive Midfielder | 0+0 |
| AML → ML | Winger | Tracking Wide Midfielder | 0+1 |
| AMC | Advanced Playmaker | Tracking Attacking Midfielder | 2+1 |
| AMR → MR | Inside Winger | Tracking Wide Midfielder | 1+1 |
| ST | Centre Forward | Centre Forward | 0+0 |

Complexidade das roles: 10 com bola, 7 sem bola.

**Com bola.** Saída com três: o lateral esquerdo fecha por dentro ao lado dos zagueiros, o DLP organiza na frente deles e o DM fica parado de proteção. Cada lado tem um jogador aberto: à esquerda o Winger (o lateral está por dentro), à direita o Wing-Back passando por fora do Inside Winger, que entra no meio-espaço. O AP procura o espaço entre as linhas e o Centre Forward é a referência na área, onde a bola chega trabalhada, não lançada. Bola curta e no pé, sem pressa.

**Sem bola.** Bloco médio em 4-4-1-1. Os pontas descem pra linha do meio acompanhando os laterais adversários, o AP marca o volante deles e os dois DM fecham a entrada da área. Ninguém sai da posição pra caçar a bola: o time espera o erro e intercepta.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Shorter (2) · Pass Reception: Pass to Feet (1) · Patience: Work Ball Into Box (2) · Creative Freedom: More Disciplined (3) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 12 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) · Tackling: Stay on Feet (1) | 3 |
| **Total** | | **15** |

**Player instructions**

- DM (DM): Positioning: Hold Position (1) — o DM é a proteção fixa: não acompanha o ataque

**Quando usar.** É o padrão: em casa ou fora, contra adversário do mesmo nível ou mais fraco. Segurando vitória, fica nela e troca roles e instruções: `DLP/SDM` → `DM/SDM`, `IFB/FB` e `WB/HFB` → `FB/HFB`, Passing Directness: Much Shorter, Tempo: Lower, Time Wasting: More Often, Attacking Transition: Hold Shape, mentality cautious (manual 1.4). Contra time que pressiona alto e com zagueiros que têm passe, acrescentar Build-up Strategy: Play Through Press (+3).

**Tweaks.** Play Out from the Back contra pressão alta nos primeiros 15' (se funcionar e a pressão continuar, salvar Build-up Strategy: Play Through Press); se perder a bola 2–3 vezes na saída, troca por Go Long. Exploit the Width contra bloco estreito; Swap Wings pra pôr o ponta melhor contra o lateral mais fraco. Vencendo: primeiro o ajuste de roles/instruções acima; Play with More Patience só se o time ainda forçar; Take a Breather só depois dos 80' e sem substituições. Empate travado: mentality positive + Play with More Urgency; se não resolver, `engrenagem` mantendo Urgency. Press Aggressively não entra aqui: com Mid Block e linha padrão abre espaço entre zaga e meio.

### 1.2 `xadrez`

> *Mais gente no meio, menos jogo pro adversário.*

- **Forma com bola:** `4-4-2 Diamond Narrow`
- **Forma sem bola:** `4-4-2 Diamond Narrow`
- **Mentality:** balanced
- **Linha de roles:** `BPGK/GK, WB/FB, BPCB/CB, CB/CCB, FB/HFB, HB/SDM, CM/SCM, WCM/WCCM, AP/TAM, DLF/TCF, CF/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Full-Back | Holding Full-Back | 0+1 |
| DM | Half Back | Screening Defensive Midfielder | 2+1 |
| MC | Central Midfielder | Screening Central Midfielder | 0+1 |
| MC | Wide Central Midfielder | Wide Covering Central Midfielder | 1+2 |
| AMC | Advanced Playmaker | Tracking Attacking Midfielder | 2+1 |
| ST | Deep-Lying Forward | Tracking Centre Forward | 2+1 |
| ST | Centre Forward | Centre Forward | 0+0 |

Complexidade das roles: 12 com bola, 9 sem bola.

**Com bola.** O Half Back desce entre os zagueiros e libera os laterais. A esquerda é do Wing-Back, que vai até o fundo; à direita, o Wide Central Midfielder (MC direito) abre pro corredor e o Full-Back desse lado só apoia por trás dele. No meio, o CM (MC esquerdo) segura. O AP flutua atrás da dupla: o DLF vem buscar e o Centre Forward ataca o espaço que ele deixa.

**Sem bola.** O losango se mantém. A armadilha de pressão empurra o adversário pro meio, onde o Giovani tem um jogador a mais. O DLF acompanha o volante adversário, o AP fecha o outro, e do lado direito o WCM cobre o corredor enquanto o lateral fica na linha (Holding Full-Back).

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Shorter (2) · Pass Reception: Pass to Feet (1) · Patience: Work Ball Into Box (2) · Creative Freedom: More Disciplined (3) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 12 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) · Tackling: Stay on Feet (1) · Pressing Trap: Trap Inside (0) | 3 |
| **Total** | | **15** |

**Player instructions**

- Nenhuma.

**Quando usar.** Contra time com um volante só ou 4-4-2 reto, quando dominar o meio decide o jogo. Evitar contra dois pontas rápidos: o lado esquerdo fica exposto (correção: lateral esquerdo `FB/HFB`, que não sobe com a bola). Vencendo: lateral esquerdo `FB/HFB`, Passing Directness: Much Shorter, Tempo: Lower, Time Wasting: More Often, Attacking Transition: Hold Shape, mentality cautious; o meio (`CM/SCM`, `AP/TAM`) já é o de segurar. Perdendo: primeiro roles (`CM/SCM` → `CM/PRCM`, `AP` → `SS`, `CF` com Pressing Intensity: Higher) e mentality positive; só no fim troca de forma pra `engrenagem` (diamante → 4-2-3-1, a única troca de forma que o manual 1.4 prevê).

**Tweaks.** Go Narrower quando o adversário fecha os lados; Play Out from the Back contra pressão (o HB vira o 3º homem). Vencendo: Play with More Patience só se o time ainda forçar depois do ajuste. Perdendo: Play with More Urgency junto com a mentality positive, antes de trocar de forma. Nunca Exploit the Width: sem pontas, quem abre são os laterais, e o lado esquerdo fica exposto.

### 1.3 `engrenagem`

> *A mesma máquina, girando mais rápido.*

- **Forma com bola:** `4-2-3-1 DM AM Wide`
- **Forma sem bola:** `4-4-1-1 2DM`
- **Mentality:** positive (attacking a partir dos 75', perdendo)
- **Linha de roles:** `BPGK/SWK, WB/FB, BPCB/CB, CB/CCB, WB/PRFB, DM/SDM, DM/PRDM, IW/TWM, SS/AM, IF/TWM, CF/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Sweeper Keeper | 2+2 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Pressing Full-Back | 0+2 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| DM | Defensive Midfielder | Pressing Defensive Midfielder | 0+2 |
| AML → ML | Inside Winger | Tracking Wide Midfielder | 1+1 |
| AMC | Second Striker | Attacking Midfielder | 1+0 |
| AMR → MR | Inside Forward | Tracking Wide Midfielder | 2+1 |
| ST | Centre Forward | Centre Forward | 0+0 |

Complexidade das roles: 9 com bola, 10 sem bola.

**Com bola.** As mesmas duas formas do `relógio`, com mais gente na área (as trocas de role do manual 1.4). O AP vira Second Striker e chega como segundo atacante; o lateral esquerdo deixa de fechar por dentro e vira Wing-Back, com o Inside Winger entrando no meio-espaço à frente dele; à direita, o Inside Forward corta pra dentro e o Wing-Back passa por fora. Os dois volantes continuam atrás da bola com os zagueiros.

**Sem bola.** Sobe a pressão sem mudar a forma: continua 4-4-1-1, mas o Second Striker e o centroavante pressionam a saída por instrução individual. Na dupla de volantes um salta (Pressing DM) e o outro segura (Screening DM): nunca os dois. O lateral direito pressiona o ponta adversário, e a linha sobe com o goleiro varrendo atrás.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Shorter (2) · Pass Reception: Pass to Feet (1) · Patience: Work Ball Into Box (2) · Creative Freedom: More Disciplined (3) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) · Tempo: Higher (1) | 13 |
| Sem bola | Line of Engagement: High Press (2) · Defensive Line: Higher (2) · Trigger Press: More Often (2) · Defensive Transition: Counter-Press (3) · Pressing Trap: Trap Outside (0) · Tackling: Stay on Feet (1) | 10 |
| **Total** | | **23** |

**Player instructions**

- AMC (SS): Pressing Intensity: Higher (2) — segundo homem da primeira linha de pressão
- ST (CF): Pressing Intensity: Higher (2) — faz o papel do antigo Pressing Forward

**Quando usar.** Empate travado ou placar contra. É o `relógio` com os ajustes de "aumentar a intensidade sem perder a estrutura" do manual 1.4 já aplicados (roles e instruções), salvo como tática própria pra entrar de uma vez. Antes dela, o único passo é subir a mentality do `relógio` pra positive, com o tweak Play with More Urgency (que continua ligado quando ela entra). A forma com bola e a sem bola são as mesmas do `relógio`, então a troca é só de roles e instruções, como manda a regra de ouro. A partir dos 75', perdendo: mentality attacking e Shots From Distance: Encourage.

**Atenção.** Defensive Line: Higher acompanha a pressão alta (manual 1.4) e é o que justifica o Sweeper Keeper. A linha alta expõe zagueiro lento: o `CCB` precisa de velocidade.

**Tweaks.** Entra com Play with More Urgency já ligado (vem do `relógio`). Press Aggressively se o adversário ainda sair jogando com calma (aqui a linha alta e o High Press sustentam). Swap Wings entre IW e IF só se um dos dois tiver de sair (máximo de dois tweaks). Se empatar ou virar: desliga os dois e volta pro `relógio`.

### 1.4 `pêndulo`

> *DLP e AP pensam, SS e o lateral chegam, TF e CHF finalizam.*

- **Forma com bola:** `4-2-2-2 DM AM Narrow`
- **Forma sem bola:** `4-4-2 2DM`
- **Mentality:** balanced
- **Linha de roles:** `BPGK/GK, WB/FB, CB/CCB, BPCB/CB, FB/HFB, HB/SDM, DLP/DM, SS/TWM, AP/WM, TF/CF, CHF/TCF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DR | Full-Back | Holding Full-Back | 0+1 |
| DM | Half Back | Screening Defensive Midfielder | 2+1 |
| DM | Deep-Lying Playmaker | Defensive Midfielder | 1+0 |
| AMC → ML | Second Striker | Tracking Wide Midfielder | 1+1 |
| AMC → MR | Advanced Playmaker | Wide Midfielder | 2+0 |
| ST | Target Forward | Centre Forward | 1+0 |
| ST | Channel Forward | Tracking Centre Forward | 1+1 |

Complexidade das roles: 13 com bola, 6 sem bola.

**Com bola.** O 4-2-2-2 estreito: o jogo passa pelo corredor central. O Half Back desce entre os zagueiros e forma a saída com três; o DLP organiza na frente deles. O AP (AMC direito) recebe entre as linhas; o Second Striker (AMC esquerdo) chega na área ao lado da dupla de ataque. O Target Forward (ST esquerdo) é o alvo dos cruzamentos do Wing-Back e escora de primeira pros meias que chegam de frente; o Channel Forward (ST direito) cai no canal direito e é a largura móvel desse lado. A largura fixa é só do Wing-Back esquerdo; o lateral direito fica atrás do AP.

**Sem bola.** Sem bola vira 4-4-2. Do lado do Wing-Back que sobe, o Second Striker desce e acompanha o lateral adversário até o fundo (Tracking Wide Midfielder), e o zagueiro de cobertura joga desse lado. Do outro lado, o AP fica como Wide Midfielder na frente de um lateral que já segura a linha. Os dois volantes fecham a frente da área (um de Screening), o TF fica de referência e o CHF volta acompanhando o volante adversário. Bloco médio e paciente.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Shorter (2) · Pass Reception: Pass to Feet (1) · Patience: Work Ball Into Box (2) · Creative Freedom: More Disciplined (3) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 12 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) · Tackling: Stay on Feet (1) | 3 |
| **Total** | | **15** |

**Player instructions**

- Nenhuma.

**Quando usar.** Quando os melhores jogadores do elenco são meias centrais e atacantes, não pontas, e contra 4-4-2 reto: o meio tem mais gente que o adversário e o ataque tem dois atacantes em vez de um. Em vez do `xadrez` quando o adversário tem pontas rápidos: o 4-4-2 sem bola cobre os lados que o losango deixa abertos. Vencendo: SS → `AM/TWM` (meia de apoio, não de chegada), DLP → `DM/SDM`, lateral esquerdo `FB/HFB`, Passing Directness: Much Shorter, Tempo: Lower, Time Wasting: More Often, Attacking Transition: Hold Shape, mentality cautious. Perdendo: roles e instruções na mesma forma (CHF sem bola `TCF` → `CF`, TF e CHF com Pressing Intensity: Higher, DLP sem bola `DM` → `PRDM`, goleiro `BPGK/SWK`; High Press, Trigger Press: More Often, Defensive Transition: Counter-Press, Defensive Line: Higher, Tempo: Higher; mentality positive e depois attacking; a partir dos 75', Shots From Distance: Encourage). Último passo, só com pontas no banco: trocar só a forma com bola pra `4-2-3-1 DM AM Wide` (SS no AMC, pontas do banco nas pontas) e manter o `4-4-2 2DM` sem bola. Sem pontas, fica na forma e esgota mentality e instruções.

**Atenção.** A forma não é uma das formas prontas do jogo, e a ligação AMC → ML/MR sem bola é suposição. Confirmar as duas na tela antes de virar config. Se a ligação não sair limpa, usar `4-4-2 Diamond Narrow` sem bola (aceitável no manual): HB `HB/SDM` no DM, DLP `DLP/SCM` e AP `AP/SCM` no MC, SS `SS/TAM` no AMC. Isso devolve a fraqueza de lado do `xadrez`, que é justamente o que o `pêndulo` resolve.

**Tweaks.** Go Narrower contra quem fecha os lados; Play Out from the Back contra pressão. Vencendo: Play with More Patience só se o time ainda forçar. Perdendo: Play with More Urgency junto com a mentality positive; Press Aggressively só depois de ligar a pressão (High Press, linha Higher), nunca com o bloco médio.

### 1.5 `compasso`

> *Duas pernas firmes atrás, duas pontas na frente, e tudo medido.*

Do save do Corinthians. Configs: `configs/corinthians/compasso.json` (versão A, 2 DM) e `configs/corinthians/compasso_mc.json` (versão B, DM + MC). Mesmos pesos do `relogio.json`, exceto o `compasso.json`, que usa `ip_weight` 0.75 (a role com bola pesa 75%).

- **Forma com bola:** `4-2-2-2 DM AM Narrow`
- **Forma sem bola:** `4-4-2 2DM`
- **Mentality:** balanced
- **Linha de roles (A):** `BPGK/GK, WB/FB, BPCB/CB, CB/CCB, WB/FB, HB/SDM, DLP/DM, AP/WM, AM/TWM, DLF/TCF, CHF/CF`
- **Linha de roles (B):** `BPGK/GK, IFB/FB, BPCB/CB, CB/CCB, WB/HFB, DM/SDM, MP/DM, AP/WM, AM/TWM, DLF/TCF, CHF/CF`

**Ideia.** Com bola, um quadrado no meio (2 volantes + 2 meias ofensivos) sobrecarrega o centro, e a largura vem só dos laterais. Sem bola, os dois meias ofensivos abrem para a linha de 4 do meio como ML e MR e fecham os corredores, deixando dois volantes à frente da zaga. O time ataca estreito e defende com largura, sem precisar de pontas. Sempre ficam 3 atrás da bola na saída e 2 volantes protegendo sem bola.

**Versão A — 2 DM** (contra quem pressiona com dois atacantes: o Half Back dá superioridade na saída)

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Full-Back | 0+0 |
| DM | Half Back | Screening Defensive Midfielder | 2+1 |
| DM | Deep-Lying Playmaker | Defensive Midfielder | 1+0 |
| AMC → ML | Advanced Playmaker | Wide Midfielder | 2+0 |
| AMC → MR | Attacking Midfielder | Tracking Wide Midfielder | 0+1 |
| ST | Deep-Lying Forward | Tracking Centre Forward | 2+1 |
| ST | Channel Forward | Centre Forward | 1+0 |

Complexidade das roles: 13 com bola, 5 sem bola.

- O meia que cria (AP) fica com a tarefa defensiva mais leve, só fechar o corredor; o que chega na área (AM) é quem acompanha o lateral adversário.
- Na frente, um vem (DLF) e o outro vai (CHF). Sem bola, o DLF marca o volante adversário.

**Versão B — DM + MC** (contra bloco baixo: um jogador a mais entre as linhas). Igual à A, exceto:

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| DL | Inside Full-Back | Full-Back | 1+0 |
| DR | Wing-Back | Holding Full-Back | 0+1 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| MC | Midfield Playmaker | Defensive Midfielder | 2+0 |

Complexidade das roles: 13 com bola, 6 sem bola. A linha de 3 da saída é feita pelo lateral esquerdo (como no `relógio`), não pelo Half Back. Sem bola, o MP desce para a dupla de volantes.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Shorter (2) · Pass Reception: Pass to Feet (1) · Patience: Work Ball Into Box (2) · Creative Freedom: More Disciplined (3) · Attacking Transition: Counter-Attack (2) · Supporting Runs: Overlap Both Flanks (1) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 13 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) · Tackling: Stay on Feet (1) · Pressing Trap: Trap Outside (0) | 3 |
| **Total** | | **16** |

- **Overlap Both Flanks** é obrigatório: os laterais são a única largura. Na versão B, troque por **Right Overlap** (1), porque o lateral esquerdo fica por dentro.
- **Trap Outside** é o oposto do `xadrez`: sem bola o compasso é um 4-4-2 com meias pelos lados, então empurra o adversário para o corredor, onde meia e lateral dobram a marcação, e o meio continua fechado pelos dois volantes.
- Tempo, largura e Progress Through ficam em Standard. **Progress Through: Middle** (3) combina com o quadrado, mas é ajuste de jogo, não base.

**Player instructions**

- Wing-Backs com Cross From: Deep (+1). Na versão de pressão, Channel Forward com Pressing Intensity: Higher (+2).

**Elenco (Corinthians, export `aug2026.html`, sem exclusões, com os pesos do relógio).** Média dos titulares 13,76 (A) e 13,74 (B), o mesmo nível do `relógio`. O Garro como AP no quadrado faz 14,61, a melhor nota dele em qualquer tática. O Kaio César fica sem lugar, porque só joga aberto. O ponto fraco é o segundo atacante: sem um parceiro de nível para o Yuri, a dupla da frente cai para perto de 11,5.

**Atenção.** Sem amostra. Conferir no jogo (1) se a forma `4-2-2-2 DM AM Narrow` existe com esse nome (não está entre as formas sugeridas nos dados extraídos) e (2) se o jogo leva o AMC da esquerda para ML e o da direita para MR na forma sem bola. Se o mapeamento for outro, as roles sem bola desses dois slots mudam. Mesmas formas do `pêndulo` (1.4): os dois diferem nas roles da frente e no Trap Outside.

**Tweaks.** Go Narrower combina com o quadrado; Exploit the Width só contra bloco baixo e fechado, e só se os laterais tiverem perna. Play Out from the Back contra pressão (versão A, com o HB). Vencendo: Play with More Patience só se o time ainda forçar. Perdendo: Play with More Urgency junto com a mentality positive.

### 1.6 `tripé`

> *Três atrás pra sair, quatro atrás pra defender.*

Do save do Corinthians. Config: `configs/corinthians/tripe.json` (mesmos pesos do `relogio.json`). Revisada com um segundo agente em 27/11/2026.

- **Forma com bola:** `5-2-1-2 DM AM`
- **Forma sem bola:** `4-4-2 Diamond Narrow`
- **Mentality:** balanced
- **Linha de roles:** `BPGK/GK, WB/FB, CB/CB, BPCB/SDM, CB/CCB, WB/HFB, DM/WCCM, DLP/SCM, AP/TAM, DLF/TCF, CF/CF`

**Por que este par.** O manual (1.1) proíbe linha de 5 como forma-base sem bola, então os três zagueiros existem só com bola. O jogo oferece quatro pares de 5 atrás com bola e 4 atrás sem bola. Este (preset CATENACCIO) é o que guarda o DNA do Giovani: dois volantes, um AP e a dupla em que um vem e o outro vai. O `5-3-2 DM WB → 4-4-2 2DM` tem forma sem bola preferida, mas não tem AMC, repete o meio do `metrônomo` e o mapeamento dele é ambíguo. O `5-2-3 DM Wide → 4-3-3 DM Wide` perde a dupla de ataque e a forma sem bola não está na lista dele.

**Mapeamento suposto (por proximidade, confirmar na tela):** WBL→DL, WBR→DR, DC esquerdo e direito→DC, **DC central→DM**, os dois DM→MC, AMC→AMC, ST→ST. O zagueiro central com bola é o volante sem bola: o Half Back ao contrário, já embutido na forma.

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| WBL → DL | Wing-Back | Full-Back | 0+0 |
| DC (esq) → DC | Centre-Back | Centre-Back | 1+0 |
| DC (centro) → DM | Ball-Playing Centre-Back | Screening Defensive Midfielder | 2+1 |
| DC (dir) → DC | Centre-Back | Covering Centre-Back | 1+1 |
| WBR → DR | Wing-Back | Holding Full-Back | 0+1 |
| DM (esq) → MC | Defensive Midfielder | Wide Covering Central Midfielder | 0+2 |
| DM (dir) → MC | Deep-Lying Playmaker | Screening Central Midfielder | 1+1 |
| AMC | Advanced Playmaker | Tracking Attacking Midfielder | 2+1 |
| ST | Deep-Lying Forward | Tracking Centre Forward | 2+1 |
| ST | Centre Forward | Centre Forward | 0+0 |

Complexidade das roles: 11 com bola, 9 sem bola.

**Com bola.** Três zagueiros e dois volantes: cinco atrás da bola o tempo todo, e não só três. O zagueiro central é quem sai jogando, e a largura é dos dois Wing-Backs. O DLP (à direita) organiza, o DM (à esquerda) protege, o AP flutua entre as linhas, o DLF vem buscar e o CF ataca o espaço que ele deixa.

**Sem bola.** O losango do `xadrez`. O zagueiro central sobe para volante de Screening, os dois volantes abrem para a linha dos MC e os Wing-Backs viram laterais. O WCCM fica na frente do lateral esquerdo, que não segura a linha. O direito já é Holding Full-Back, então o CM desse lado só fecha o meio (Screening).

**Regra do slot central.** O otimizador só confere a posição com bola, então põe qualquer zagueiro ali. Esse slot é **só para jogador com DC e DM**: Gio > Raniele > André Ramalho. Sem o Gio, o otimizador escala o Gabriel Paulista (só DC) de SDM e o Raniele de zagueiro de fora. Nesse caso, inverter os dois na mão, que custa 0,28.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Shorter (2) · Pass Reception: Pass to Feet (1) · Patience: Work Ball Into Box (2) · Creative Freedom: More Disciplined (3) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 12 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) · Tackling: Stay on Feet (1) · Pressing Trap: Trap Inside (0) | 3 |
| **Total** | | **15** |

- **Build-up Strategy: Play Through Press (+3)** é onde ela mais faz sentido: três zagueiros contra dois atacantes que pressionam.

**Player instructions**

- Nenhuma.

**Quando usar.** É tática de início, contra dupla de ataque que pressiona a saída: o 3 contra 2 atrás é o que ela tem de diferente. É irmã do `xadrez`, como a `engrenagem` é do `relógio`: a forma sem bola é a mesma, e o que muda é o jogo com bola (os dois laterais sobem e os dois volantes ficam atrás da bola). **Não entra no meio do jogo vindo do `relógio` ou da `engrenagem`**, porque mudaria a forma sem bola, que é a última coisa que o Giovani troca. Segurar vitória a partir do `xadrez` com ela ficou fora do 1.4 até ter amostra. Vencendo: DLP → `DM/SCM`, os dois Wing-Backs sem bola em `HFB` (o esquerdo `WB/HFB`), Passing Directness: Much Shorter, Tempo: Lower, Time Wasting: More Often, Attacking Transition: Hold Shape, mentality cautious. Perdendo: AP → `SS`, DLP sem bola `SCM` → `PRCM`, CF com Pressing Intensity: Higher e mentality positive; se não resolver, trocar pro `xadrez` (com bola fica 4 atrás e entra um MC, sem bola não muda nada).

**Elenco (Corinthians, export 2026-11-27_22-28-21, sem exclusões).** Gio (DC central) 18,59, Gabriel Paulista 14,55, Gustavo Henrique 15,14, Raniele (DM/WCCM) 13,70, André (DLP/SCM) 13,99, Garro (AP) 14,54. É o XI do `xadrez` com o Raniele no lugar do Breno. **A zaga é curta:** os titulares de verdade são o Gustavo Henrique (33) e o Gabriel Paulista (36, `Lst`). O Raniele (DC/DM/MC, 13,7 de zagueiro) é o primeiro reserva de qualquer slot de zaga; depois deles vêm o André Ramalho (34, 12,7), o Renato (12,1) e o Djalma (17, 11,8). Com esse banco, é tática de jogo pontual, não de rodízio. Se o Gabriel Paulista sair, a tática pede um zagueiro contratado.

**Atenção.** Sem amostra. Conferir na tela (1) se o jogo leva o DC central para DM e os dois DM para MC no diamante sem bola, e (2) qual WB vira qual lateral. Se o mapeamento for outro, as roles sem bola dos DC e dos DM mudam. `5-2-1-2 DM AM` entrou no manual 1.1 como forma aceitável com bola só para esta tática.

**Tweaks.** Play Out from the Back é a assinatura dele e aqui faz ainda mais sentido (três na saída). Go Narrower contra quem fecha os lados, como no `xadrez`. Vencendo: Play with More Patience só se o time ainda forçar. Perdendo: Play with More Urgency junto com a mentality positive. Nunca Exploit the Width: a largura já é toda dos Wing-Backs, e esticar mais abre o lado do losango sem bola.

### 1.7 `metrônomo`

> *Um volante só, e o time joga no tempo dele.*

Do save do Corinthians. Config: `configs/corinthians/metronomo.json` (mesmos pesos do `relogio.json`). Revisada com um segundo agente em 27/11/2026.

- **Forma com bola:** `4-3-3 DM Wide`
- **Forma sem bola:** `4-1-4-1 DM`
- **Mentality:** balanced
- **Linha de roles:** `BPGK/GK, WB/FB, BPCB/CB, CB/CCB, FB/HFB, DLP/SDM, CM/SCM, MP/CM, IW/TWM, W/TWM, DLF/TCF`

**Por que este par.** É preset do jogo (CONTROL_POSSESSION), as duas formas são aceitáveis no manual 1.1 e é o mapeamento mais limpo de todas as táticas dele: só o AML vai para ML e o AMR para MR. O `4-3-3 → 4-4-2 2DM` tem forma sem bola preferida, mas obriga um MC a virar ST e o outro a virar DM.

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Full-Back | Holding Full-Back | 0+1 |
| DM | Deep-Lying Playmaker | Screening Defensive Midfielder | 1+1 |
| MC (esq) | Central Midfielder | Screening Central Midfielder | 0+1 |
| MC (dir) | Midfield Playmaker | Central Midfielder | 2+0 |
| AML → ML | Inside Winger | Tracking Wide Midfielder | 1+1 |
| AMR → MR | Winger | Tracking Wide Midfielder | 0+1 |
| ST | Deep-Lying Forward | Tracking Centre Forward | 2+1 |

Complexidade das roles: 11 com bola, 8 sem bola.

**Com bola.** Um pivô só dita o tempo: a saída é 2 zagueiros + DLP fixo (o "2 zagueiros + DM" do manual 1.1), e não o lateral invertido do `relógio`. O CM da esquerda segura atrás e o MP da direita é o interior que chega. Não tem 10 fixo: o espaço do AMC é ocupado por quem chega (MP e o Inside Winger da esquerda, com o Wing-Back passando por fora) e pelo DLF, que recua para buscar. À direita, o Winger fica aberto, com o Full-Back atrás dele.

**Sem bola.** 4-1-4-1 em bloco médio. Duas camadas: o DLP vira Screening DM na frente da zaga e o CM da esquerda faz Screening na linha do meio. Os pontas descem acompanhando os laterais adversários, e o DLF marca o volante deles.

**Regra do pivô.** O pivô é o Gio, por desenho. O otimizador põe o Gio no CM/SCM e o André no DLP/SDM porque a soma dá 0,19 a mais. Na tela, trocar os dois: o jogo do `metrônomo` passa pelo pivô.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Shorter (2) · Pass Reception: Pass to Feet (1) · Patience: Work Ball Into Box (2) · Creative Freedom: More Disciplined (3) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 12 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) · Tackling: Stay on Feet (1) · Pressing Trap: Trap Outside (0) | 3 |
| **Total** | | **15** |

- **Trap Outside**, como no `compasso`: com ML e MR sem bola, empurra o adversário para o corredor, onde ponta e lateral dobram.
- Opcional: **Supporting Runs: Left Overlap (1)**, pelo Wing-Back por fora do Inside Winger. Total 16.

**Player instructions**

- DM (DLP): Positioning: Hold Position (1) — o pivô não sai da frente da zaga (1+1 = 2 de 4)

**Quando usar.** Contra meio de 3 sem 10 fixo (4-3-3): o 4-1-4-1 espelha o 3 contra 3, e o TCF marca o volante deles. Também contra bloco baixo que marca o AP do `relógio`: aqui não tem 10 fixo para marcar, e quem chega é o MP vindo de trás. **Não usar contra AMC perigoso:** ali o certo é o `relógio`, que tem dois DM sem bola. Vencendo: MP → `CM/SCM`, Wing-Back esquerdo → `FB/HFB`, Passing Directness: Much Shorter, Tempo: Lower, Time Wasting: More Often, Attacking Transition: Hold Shape, mentality cautious. Perdendo: MP sem bola `CM` → `PRCM`, DLF sem bola `TCF` → `CF` com Pressing Intensity: Higher e mentality positive; se não resolver, `engrenagem` (muda a forma, então só no fim, como no manual 1.4).

**Elenco (Corinthians, export 2026-11-27_22-28-21, sem exclusões).** O XI é o mesmo do `relógio`: Breno desce do AMC para o MP, Garro vira Winger à direita (14,31) e Bonsu Inside Winger à esquerda (13,35). A diferença é de mecânica, não de jogador. O Gui Negão (DLF, 12,85) ganha do Yuri Alberto, que vira reserva aqui.

**Atenção.** Sem amostra. Diferença do `relógio` em uma frase: saída pelo pivô em vez do lateral invertido, e meia que chega em vez de 10 fixo.

**Tweaks.** Exploit the Width contra bloco estreito (tem um aberto de cada lado). Swap Wings para pôr o ponta melhor contra o lateral mais fraco. Play Out from the Back contra pressão (2 zagueiros + o pivô). Vencendo: Play with More Patience só se o time ainda forçar. Perdendo: Play with More Urgency junto com a mentality positive.

---

## 2. Bruno Keller

Mentality entre positive e attacking. Pressão alta, linha alta, dois na primeira linha de pressão. Protege vantagem prendendo o adversário, não sentando.

### 2.1 `avalanche`

> *Ganhou, atacou. Perdeu, roubou de volta.*

- **Forma com bola:** `4-2-3-1 DM AM Wide`
- **Forma sem bola:** `4-4-2 2DM`
- **Mentality:** attacking
- **Linha de roles:** `BPGK/SWK, FB/PRFB, BPCB/SCB, CB/CCB, WB/PRFB, BBM/PRDM, DM/SDM, W/WM, SS/CF, IF/WM, CHF/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Sweeper Keeper | 2+2 |
| DL | Full-Back | Pressing Full-Back | 0+2 |
| DC | Ball-Playing Centre-Back | Stopping Centre-Back | 2+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Pressing Full-Back | 0+2 |
| DM | Box-To-Box Midfielder | Pressing Defensive Midfielder | 1+2 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| AML → ML | Winger | Wide Midfielder | 0+0 |
| AMC → ST | Second Striker | Centre Forward | 1+0 |
| AMR → MR | Inside Forward | Wide Midfielder | 2+0 |
| ST | Channel Forward | Centre Forward | 1+0 |

Complexidade das roles: 10 com bola, 11 sem bola.

**Com bola.** Vertical e largo. Bola roubada vai pra frente rápido, nas costas da defesa: o Channel Forward ataca o corredor, o Second Striker chega como segundo atacante e o Inside Forward pisa na área pela direita, com o Wing-Back passando por fora. Pela esquerda o Winger estica sozinho e o lateral fica. O Box-to-Box sobe pra dar número; o DM segura.

**Sem bola.** 4-4-2 de pressão no campo todo: o Second Striker sobe e forma dupla com o centroavante em cima dos zagueiros, os pontas descem pra linha do meio e os laterais pressionam os pontas adversários. Um volante salta (Pressing DM), o outro fecha (Screening DM). Um zagueiro salta no atacante, o outro (o mais rápido) cobre, e o goleiro varre atrás da linha alta.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: More Direct (1) · Pass Reception: Pass Into Space (1) · Build-up Strategy: Bypass Press (0) · Tempo: Higher (1) · Attacking Width: Wider (1) · Dribbling: Encourage (2) · Patience: Hit Early Crosses (1) · Crossing Style: Low Crosses (1) · Supporting Runs: Right Overlap (1) · Attacking Transition: Counter-Attack (2) · GK Distribution Speed: Distribute Quickly (2) · GK Distribution Target: Flanks (1) | 14 |
| Sem bola | Line of Engagement: High Press (2) · Defensive Line: Higher (2) · Defensive Line Behaviour: Step Up More (2) · Trigger Press: Much More Often (3) · Defensive Transition: Counter-Press (3) · Pressing Trap: Trap Outside (0) · Tackling: Get Stuck In (1) · Prevent Short GK Distribution: Yes (1) | 14 |
| **Total** | | **28** |

**Player instructions**

- AMC (SS): Pressing Intensity: Higher (2) — segundo homem da primeira linha de pressão
- ST (CHF): Pressing Intensity: Higher (2) — primeira linha de pressão
- DM (DM): Positioning: Hold Position (1) — o volante que fica: não sobe com o Box-to-Box

**Quando usar.** A assinatura, em casa e fora contra quem é do mesmo nível ou mais fraco. Segurando vitória fica nela, com os ajustes do manual (2.4): Trigger Press desce pra More Often, Tempo e Dribbling voltam ao neutro, mentality positive. Com o time cansado, rodar o elenco antes de abrir mão da tática.

**Atenção.** Custo 28, a segunda mais cara das doze (só a `vertigem` passa). O DM e o `CCB` precisam de velocidade pra cobrir quando a pressão é furada. Depende de o AMC subir pra dupla de ataque sem bola (ligação de slot a confirmar na tela).

**Tweaks.** Get Physical contra time técnico (desliga com zagueiro/volante amarelado). Exploit the Width contra bloco fechado; Swap Wings entre W e IF. Press Aggressively só com o ajuste de vitória (Trigger Press More Often), por 10', quando o adversário começa a sair jogando: na base o gatilho já está no máximo. Perdendo depois dos 60': Play with More Urgency antes de ir pra `vertigem`.

### 2.2 `vertigem`

> *Quatro na frente e a linha no meio-campo.*

- **Forma com bola:** `4-2-4 DM Wide`
- **Forma sem bola:** `4-4-2 2DM`
- **Mentality:** attacking (o teto dele)
- **Linha de roles:** `BPGK/SWK, WB/PRFB, BPCB/SCB, CB/CCB, WB/PRFB, BBM/PRDM, DM/SDM, W/WM, IF/WM, CHF/CF, PO/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Sweeper Keeper | 2+2 |
| DL | Wing-Back | Pressing Full-Back | 0+2 |
| DC | Ball-Playing Centre-Back | Stopping Centre-Back | 2+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Pressing Full-Back | 0+2 |
| DM | Box-To-Box Midfielder | Pressing Defensive Midfielder | 1+2 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| AML → ML | Winger | Wide Midfielder | 0+0 |
| AMR → MR | Inside Forward | Wide Midfielder | 2+0 |
| ST | Channel Forward | Centre Forward | 1+0 |
| ST | Poacher | Centre Forward | 1+0 |

Complexidade das roles: 10 com bola, 11 sem bola.

**Com bola.** Quatro atacantes. O Poacher vive na linha do último zagueiro, o Channel Forward arrasta zagueiro pro corredor, o Winger estica a esquerda e o Inside Forward entra pela direita. Os dois Wing-Backs passam por fora; o Box-to-Box chega e o DM segura. Ritmo máximo e chute de fora.

**Sem bola.** 4-4-2 com os dois atacantes em cima dos zagueiros e a linha muito alta, prendendo o adversário no campo dele. Os pontas descem pra linha do meio; um volante salta (Pressing DM) e o outro fecha (Screening DM).

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: More Direct (1) · Pass Reception: Pass Into Space (1) · Build-up Strategy: Bypass Press (0) · Tempo: Much Higher (2) · Attacking Width: Wider (1) · Dribbling: Encourage (2) · Patience: Hit Early Crosses (1) · Crossing Style: Low Crosses (1) · Supporting Runs: Overlap Both Flanks (1) · Attacking Transition: Counter-Attack (2) · GK Distribution Speed: Distribute Quickly (2) · GK Distribution Target: Flanks (1) · Shots From Distance: Encourage (1) | 16 |
| Sem bola | Line of Engagement: High Press (2) · Defensive Line: Much Higher (3) · Defensive Line Behaviour: Step Up More (2) · Trigger Press: Much More Often (3) · Defensive Transition: Counter-Press (3) · Pressing Trap: Trap Outside (0) · Tackling: Get Stuck In (1) · Prevent Short GK Distribution: Yes (1) | 15 |
| **Total** | | **31** |

**Player instructions**

- ST (CHF): Pressing Intensity: Higher (2) — primeira linha de pressão
- ST (PO): Pressing Intensity: Higher (2) — idem
- DM (DM): Positioning: Hold Position (1) — o único que fica com quatro na frente e dois laterais subindo

**Quando usar.** Perdendo, mesmo contra time grande: a identidade manda subir a pressão, não recuar (manual 2.4). Saindo da `avalanche`, muda só a forma com bola (4-2-3-1 → 4-2-4); a forma sem bola continua `4-4-2 2DM`, como o manual pede.

**Atenção.** A mais cara das doze. Com os dois laterais subindo e a linha muito alta, o contra-ataque adversário pega a zaga sozinha.

**Tweaks.** Press Aggressively e Urgency são redundantes aqui (High Press, Much More Often, Tempo Much Higher). Os dois espaços ficam pra Get Physical (contra time técnico) e Exploit the Width (contra bloco fechado). Se o adversário lançar nas costas da linha Much Higher: desce pra Higher, não é tweak.

### 2.3 `tocaia`

> *Espera o passe errado e sai em quatro segundos.*

- **Forma com bola:** `4-2-3-1 DM AM Wide`
- **Forma sem bola:** `4-4-2 2DM`
- **Mentality:** positive
- **Linha de roles:** `GK/SWK, FB/PRFB, BPCB/SCB, CB/CCB, FB/PRFB, DM/SDM, BBM/DM, W/TWM, SS/CF, IF/TWM, PO/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Goalkeeper | Sweeper Keeper | 1+2 |
| DL | Full-Back | Pressing Full-Back | 0+2 |
| DC | Ball-Playing Centre-Back | Stopping Centre-Back | 2+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Full-Back | Pressing Full-Back | 0+2 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| DM | Box-To-Box Midfielder | Defensive Midfielder | 1+0 |
| AML → ML | Winger | Tracking Wide Midfielder | 0+1 |
| AMC → ST | Second Striker | Centre Forward | 1+0 |
| AMR → MR | Inside Forward | Tracking Wide Midfielder | 2+1 |
| ST | Poacher | Centre Forward | 1+0 |

Complexidade das roles: 9 com bola, 11 sem bola.

**Com bola.** Pouca posse e muito espaço. Na roubada, o Poacher já está na linha do último zagueiro e o Second Striker chega de trás; a bola sai direta e rápida pras costas. Os pontas atacam em velocidade e o Box-to-Box acompanha; os laterais ficam.

**Sem bola.** Um degrau abaixo da identidade, sem largá-la: bloco médio e linha no padrão, com pressão acima da média. O Second Striker sobe e forma a dupla da primeira linha com o Poacher, os dois pressionando os zagueiros (Pressing Intensity: Higher). É a mesma forma sem bola das outras duas, então entrar e sair dela é só troca de roles e instruções. Os pontas acompanham os laterais adversários e a armadilha manda o jogo pros lados, onde os dois laterais saltam no ponta.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: More Direct (1) · Pass Reception: Pass Into Space (1) · Build-up Strategy: Bypass Press (0) · Tempo: Higher (1) · Attacking Width: Wider (1) · Dribbling: Encourage (2) · Patience: Hit Early Crosses (1) · Crossing Style: Low Crosses (1) · Attacking Transition: Counter-Attack (2) · GK Distribution Speed: Distribute Quickly (2) · GK Distribution Target: Flanks (1) | 13 |
| Sem bola | Line of Engagement: Mid Block (1) · Trigger Press: More Often (2) · Defensive Transition: Counter-Press (3) · Pressing Trap: Trap Outside (0) · Tackling: Get Stuck In (1) · Prevent Short GK Distribution: Yes (1) | 8 |
| **Total** | | **21** |

**Player instructions**

- AMC (SS): Pressing Intensity: Higher (2) — primeira linha de pressão, com o PO
- ST (PO): Pressing Intensity: Higher (2) — idem

**Quando usar.** Contra time grande, principalmente fora de casa (a "emboscada" do manual 2.4). É a tática de início contra grande. Saiu na frente: vai pra `avalanche` com o ajuste de vitória (prende o adversário em vez de esperar); a forma é a mesma, só mudam roles e instruções. Saiu atrás: vai pra `vertigem` (muda só a forma com bola).

**Tweaks.** Get Physical desde o início contra time técnico (é a assinatura dele). Press Aggressively não entra: com Mid Block e linha padrão abre o buraco; se é hora de apertar, troca pra `avalanche`. Saiu na frente ou atrás: troca de tática (`avalanche` / `vertigem`), não tweak.

### 2.4 `matilha`

> *Caça em bando: ninguém pressiona sozinho.*

Do save do Palmeiras, ditada pelo usuário em 13/12/2026, com duas alterações. Config: `configs/palmeiras/matilha.json` (mesmos pesos da `avalanche.json`).

- **Forma com bola:** `4-2-3-1 DM AM Wide`
- **Forma sem bola:** `4-3-3 DM Wide` (três MC, AML/AMR e um ST)
- **Mentality:** attacking
- **Linha de roles:** `BPGK/SWK, WB/PRFB, BPCB/SCB, BPCB/CCB, WB/PRFB, DM/SCM, BBP/PRCM, IF/TW, SS/PRCM, IF/TW, CF/TCF`

**Do ditado pra cá.** As duas roles trocadas estão na lista "fora do perfil" do manual (2.2); o resto ficou como ditado.

1. **DM `DLP/SCM` → `DM/SCM`.** O DLP recua e dita o ritmo com calma, e o Keller quer a bola na frente rápido. O volante que fica só protege e entrega.
2. **AMC `AP/TCF` → `SS/TCF`.** O AP procura a bola entre as linhas; o SS ataca a área, que é a função do meia do Keller. A criação fica com o BBP, que cria correndo.

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Sweeper Keeper | 2+2 |
| DL | Wing-Back | Pressing Full-Back | 0+2 |
| DC | Ball-Playing Centre-Back | Stopping Centre-Back | 2+1 |
| DC | Ball-Playing Centre-Back | Covering Centre-Back | 2+1 |
| DR | Wing-Back | Pressing Full-Back | 0+2 |
| DM → MC | Defensive Midfielder | Screening Central Midfielder | 0+1 |
| DM → MC | Box-To-Box Playmaker | Pressing Central Midfielder | 3+2 |
| AML | Inside Forward | Tracking Winger | 2+1 |
| AMC → MC | Second Striker | Pressing Central Midfielder | 1+2 |
| AMR | Inside Forward | Tracking Winger | 2+1 |
| ST | Centre Forward | Tracking Centre Forward | 0+1 |

Complexidade das roles: 14 com bola, 16 sem bola.

**Com bola.** Os dois Inside Forwards fecham na área e os dois Wing-Backs dão toda a largura. O Second Striker passa do Centre Forward, e o Box-to-Box Playmaker conduz e arma chegando de trás. Só o DM e os dois zagueiros ficam. Os zagueiros e o goleiro passam bem, então a bola direta sai já nas costas da defesa.

**Sem bola.** Três na primeira linha: o Centre Forward fecha os zagueiros e os pontas acompanham os laterais. Os dois Pressing Full-Backs saltam nos pontas, os dois Pressing CM saltam nos meias e o Screening CM fecha o passe por dentro, com três no meio em vez de dois. Um zagueiro sai pra roubar (`SCB`) e o outro cobre (`CCB`); a linha fica em Standard.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: More Direct (1) · Pass Reception: Pass Into Space (1) · Build-up Strategy: Bypass Press (0) · Tempo: Higher (1) · Attacking Width: Wider (1) · Dribbling: Encourage (2) · Patience: Hit Early Crosses (1) · Crossing Style: Low Crosses (1) · Supporting Runs: Overlap Both Flanks (1) · Attacking Transition: Counter-Attack (2) · GK Distribution Speed: Distribute Quickly (2) · GK Distribution Target: Flanks (1) | 14 |
| Sem bola | Line of Engagement: High Press (2) · Defensive Line: Standard (0) · Defensive Line Behaviour: Step Up (0) · Trigger Press: Much More Often (3) · Defensive Transition: Counter-Press (3) · Pressing Trap: Trap Outside (0) · Tackling: Get Stuck In (1) · Prevent Short GK Distribution: Yes (1) | 10 |
| **Total** | | **24** |

**Player instructions**

- DM (DM): Positioning: Hold Position (1) — o único do meio que fica, com os dois laterais subindo
- ST (CF): Pressing Intensity: Higher (2) — idem

**Quando usar.** Tática de início contra time do mesmo nível ou mais fraco que gosta de sair jogando pelo chão. Contra time grande continua a `tocaia`. Segurando vitória, os ajustes do manual (2.4). Perdendo, `vertigem`.

**Atenção.** Sem amostra.

1. **Forma sem bola.** Ajuste de 21/12/2026: o `4-2-4` virou `4-3-3 DM Wide` (preferida do Keller, manual 2.1): o meia (SS) desce pra MC e ganha `PRCM`, o ST fica só. Slot AMC cai de 13,11 pra 12,97 no config. Falta confirmar na tela que o jogo aceita 4-2-3-1 com bola e 4-3-3 sem bola.
2. **Um `SCB` e um `CCB`.** Ajuste de 21/12/2026 (a tática estava ruim): Gómez cobre como `BPCB/CCB` (14,11, -0,19 no slot) e a linha desceu pra Standard / Step Up, tirando 4 de complexidade. Linha nunca em Much Higher. Se ainda levar bola nas costas, o plano é o `4-3-3 DM Wide` sem bola com `CM/PRCM`.
3. **Meio com dois.** Quem passar da primeira linha encontra só o SCM e o PRCM. O `SCM` também está "fora do perfil" no manual (segura, não salta), mas ficou: alguém tem que segurar quando o outro salta.

**Tweaks.** Get Physical contra time técnico (desliga com zagueiro ou volante amarelado). Exploit the Width contra bloco fechado. Swap Wings só pra trocar o duelo dos pontas, porque os dois são IF. Press Aggressively é redundante.

### 2.5 `arrancada`

> *O ponta abre a porta, o meia entra correndo.*

Criada em 23/12/2026 pra usar o Channel Midfielder. Config: `configs/palmeiras/arrancada.json` (mesmos pesos da `matilha.json`).

- **Forma com bola:** `4-3-3 DM Wide`
- **Forma sem bola:** `4-3-3 DM Wide`
- **Mentality:** attacking
- **Linha de roles:** `BPGK/SWK, WB/PRFB, BPCB/SCB, CB/CCB, FB/PRFB, DM/SDM, CM/PRCM, CHM/PRCM, W/TW, W/TW, PO/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Sweeper Keeper | 2+2 |
| DL | Full-Back | Pressing Full-Back | 0+2 |
| DC | Ball-Playing Centre-Back | Stopping Centre-Back | 2+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Pressing Full-Back | 0+2 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| MC (esq) | Channel Midfielder | Pressing Central Midfielder | 1+2 |
| MC (dir) | Central Midfielder | Pressing Central Midfielder | 0+2 |
| AML | Winger | Tracking Winger | 0+1 |
| AMR | Winger | Tracking Winger | 0+1 |
| ST | Poacher | Centre Forward | 1+0 |

Complexidade das roles: 7 com bola, 15 sem bola.

**Com bola.** À esquerda o Winger abre o campo, o Channel Midfielder arranca no corredor entre lateral e zagueiro, e o Full-Back fica. À direita é o Wing-Back que passa pelo Winger, e o Central Midfielder dá o equilíbrio. O Poacher prende os zagueiros por dentro. Os pontas não são `IF` e o ST não é `CHF` porque os dois cairiam no corredor do CHM.

**Sem bola.** Mesma forma, sem troca de slot. O Poacher aperta os zagueiros, os pontas acompanham os laterais, os dois Pressing CM saltam nos meias e o Screening DM fecha atrás deles.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: More Direct (1) · Pass Reception: Pass Into Space (1) · Build-up Strategy: Bypass Press (0) · Tempo: Higher (1) · Attacking Width: Wider (1) · Dribbling: Encourage (2) · Patience: Hit Early Crosses (1) · Crossing Style: Low Crosses (1) · Supporting Runs: Right Overlap (1) · Attacking Transition: Counter-Attack (2) · GK Distribution Speed: Distribute Quickly (2) · GK Distribution Target: Flanks (1) | 14 |
| Sem bola | Line of Engagement: High Press (2) · Defensive Line: Higher (2) · Defensive Line Behaviour: Step Up (0) · Trigger Press: Much More Often (3) · Defensive Transition: Counter-Press (3) · Pressing Trap: Trap Outside (0) · Tackling: Get Stuck In (1) · Prevent Short GK Distribution: Yes (1) | 12 |
| **Total** | | **26** |

**Player instructions**

- ST (PO): Pressing Intensity: Higher (2) — está sozinho na primeira linha
- DM (DM): Positioning: Hold Position (1) — único volante

**Quando usar.** Contra bloco médio ou baixo, de time do mesmo nível ou mais fraco. Contra quem sai jogando com dois zagueiros, `avalanche`. Contra time grande, `tocaia`. Perdendo, `vertigem`. Segurando vitória, os ajustes do manual (2.4). Contra time bem mais fraco dá pra trocar o CM por um segundo `CHM/PRCM`.

**Atenção.** Sem amostra.

1. **Primeira linha com um só.** O princípio do Keller (manual 2.1) pede dois pressionando; aqui o Poacher está sozinho e depende dos pontas.
2. **Volante único.** Se o contra-ataque passar pelo meio, a primeira correção é o lateral direito de `WB` pra `FB`, não o CM.
3. **Bola nas costas:** Defensive Line desce de Higher pra Standard, como na `matilha`.

**Tweaks.** Exploit the Width contra bloco fechado. Get Physical contra time técnico (desliga com zagueiro ou volante amarelado). Press Aggressively é redundante. Swap Wings só pra trocar o duelo: os dois são W.

---

## 3. Rafael Duarte

Mentality entre cautious e very attacking. Três criadores em zonas diferentes; sem bola não engessa. Troca de forma livremente durante o jogo.

### 3.1 `tango`

> *Ninguém fica onde começou.*

- **Forma com bola:** `4-2-3-1 DM AM Wide`
- **Forma sem bola:** `4-4-1-1 2DM`
- **Mentality:** positive (attacking com empate travado depois dos 60' ou perdendo)
- **Linha de roles:** `BPGK/GK, WB/FB, BPCB/CB, CB/CCB, WB/FB, DLP/SDM, DM/SDM, IF/WM, AP/COAM, IW/WM, F9/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Full-Back | 0+0 |
| DM | Deep-Lying Playmaker | Screening Defensive Midfielder | 1+1 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| AML → ML | Inside Forward | Wide Midfielder | 2+0 |
| AMC | Advanced Playmaker | Central Outlet Attacking Midfielder | 2+1 |
| AMR → MR | Inside Winger | Wide Midfielder | 1+0 |
| ST | False Nine | Centre Forward | 3+0 |

Complexidade das roles: 14 com bola, 5 sem bola.

**Com bola.** Três criadores em três zonas: o DLP lá atrás, o AP entre as linhas e o Falso 9, que recua e esvazia o centro pra quem chega. O Inside Forward e o Inside Winger trocam de lado o tempo todo (o carrossel), e a largura fica com os dois Wing-Backs, então nenhum lado fica vazio, troque quem trocar. Liberdade pra improvisar, bola curta e no espaço.

**Sem bola.** Bloco médio simples, poucas instruções. Os dois pontas descem iguais pra linha do meio (assim tanto faz de que lado cada um terminou o carrossel), o AP fica alto como única saída de contra-ataque e os dois volantes fecham a frente da área.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Creative Freedom: More Expressive (2) · Passing Directness: Shorter (2) · Pass Reception: Pass Into Space (1) · Tempo: Higher (1) · Attacking Width: Wider (1) · Patience: Work Ball Into Box (2) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Playmaker (1) | 13 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) | 2 |
| **Total** | | **15** |

**Player instructions**

- AML (IF): Positioning: Switch Position (0) — o carrossel: troca com o ponta da direita
- AMR (IW): Positioning: Switch Position (0) — idem

**Quando usar.** A assinatura, a base de qualquer jogo. Empate travado depois dos 60' ou perdendo cedo: fica nela, sobe pra attacking e troca Defensive Transition pra Counter-Press. Vencendo cedo: fica nela, só com Creative Freedom → Balanced; a partir da metade do 2º tempo, `milonga`. Perdendo na reta final: `incendio`. As três usam formas com bola diferentes (4-2-3-1, 4-3-3, 4-2-4), e é assim que ele troca de forma durante o jogo.

**Tweaks.** Sem Swap Wings: os pontas já têm Switch Position. Empate travado depois dos 60' ou perdendo cedo: Play with More Urgency junto com o attacking (a assinatura). Vencendo cedo: Play with More Patience por 10–15'. Play Out from the Back contra pressão. Exploit the Width contra bloco baixo; Go Narrower contra laterais fortes.

### 3.2 `milonga`

> *Ele não defende o placar: esconde a bola.*

- **Forma com bola:** `4-3-3 DM Wide`
- **Forma sem bola:** `4-1-4-1 DM`
- **Mentality:** balanced (cautious nos minutos finais)
- **Linha de roles:** `BPGK/GK, WB/FB, BPCB/CB, CB/CCB, FB/FB, DLP/SDM, AP/SCM, MP/CM, IW/TWM, W/TWM, DLF/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Full-Back | Full-Back | 0+0 |
| DM | Deep-Lying Playmaker | Screening Defensive Midfielder | 1+1 |
| MC | Advanced Playmaker | Screening Central Midfielder | 2+1 |
| MC | Midfield Playmaker | Central Midfielder | 2+0 |
| AML → ML | Inside Winger | Tracking Wide Midfielder | 1+1 |
| AMR → MR | Winger | Tracking Wide Midfielder | 0+1 |
| ST | Deep-Lying Forward | Centre Forward | 2+0 |

Complexidade das roles: 13 com bola, 6 sem bola.

**Com bola.** Posse pra matar o tempo, não pra acelerar. Bola muito curta e no pé, com o DLP e os dois playmakers do meio formando triângulos e o DLF descendo pra dar mais um apoio. A largura é do Wing-Back pela esquerda (com o Inside Winger por dentro) e do Winger pela direita, onde o lateral fica. O time só ataca a área quando o espaço aparece sozinho.

**Sem bola.** 4-1-4-1 compacto: os pontas descem acompanhando os laterais, o AP fica de Screening uma linha à frente do DLP, então a área tem sempre dois na frente da zaga, e o Midfield Playmaker é o meia que sobe.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Passing Directness: Much Shorter (3) · Pass Reception: Pass to Feet (1) · Tempo: Lower (1) · Time Wasting: More Often (?) · Patience: Work Ball Into Box (2) · Attacking Transition: Hold Shape (1) · Goal Kicks: Short (1) · GK Distribution Target: Playmaker (1) | 10+? |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Transition: Regroup (1) | 2 |
| **Total** | | **12+?** |

**Player instructions**

- Nenhuma.

**Quando usar.** Vencendo (manual 3.4), a partir da metade do segundo tempo. Nunca pra buscar resultado nem desde o início do jogo.

**Tweaks.** Swap Wings se os pontas sumirem (aqui não há Switch Position). Play with More Patience só se o time ainda estiver forçando (a tática já tem Much Shorter e Tempo Lower). Depois dos 80', cansado: Take a Breather. Nunca Press Less Aggressively: ele guarda a bola, não recua.

### 3.3 `incendio`

> *Tudo pra frente, e que se resolva lá.*

- **Forma com bola:** `4-2-4 DM Wide`
- **Forma sem bola:** `4-4-2 2DM`
- **Mentality:** very attacking
- **Linha de roles:** `BPGK/GK, WB/FB, BPCB/CB, CB/CCB, WB/FB, BBP/DM, DLP/SDM, IF/WOWM, IF/WOWM, DLF/CF, PO/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Ball-Playing Goalkeeper | Goalkeeper | 2+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Ball-Playing Centre-Back | Centre-Back | 2+0 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Full-Back | 0+0 |
| DM | Box-To-Box Playmaker | Defensive Midfielder | 3+0 |
| DM | Deep-Lying Playmaker | Screening Defensive Midfielder | 1+1 |
| AML → ML | Inside Forward | Wide Outlet Wide Midfielder | 2+1 |
| AMR → MR | Inside Forward | Wide Outlet Wide Midfielder | 2+1 |
| ST | Deep-Lying Forward | Centre Forward | 2+0 |
| ST | Poacher | Centre Forward | 1+0 |

Complexidade das roles: 16 com bola, 5 sem bola.

**Com bola.** Quatro na frente. Os dois Inside Forwards cortam pra dentro e chutam, o Poacher vive na linha do impedimento e o DLF faz a parede. Os Wing-Backs passam por fora, o Box-to-Box Playmaker chega na área e só o DLP fica. Drible, chute de fora, cruzamento cedo, passe na distância que o lance pedir.

**Sem bola.** Pressão alta e linha muito alta, com os dois pontas sem voltar (ficam abertos e altos esperando a bola). Deixa espaço atrás, e ele sabe.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Creative Freedom: More Expressive (2) · Pass Reception: Pass Into Space (1) · Tempo: Higher (1) · Attacking Width: Wider (1) · Patience: Hit Early Crosses (1) · Dribbling: Encourage (2) · Shots From Distance: Encourage (1) · Supporting Runs: Overlap Both Flanks (1) · Attacking Transition: Counter-Attack (2) · Goal Kicks: Short (1) · GK Distribution Target: Playmaker (1) | 14 |
| Sem bola | Line of Engagement: High Press (2) · Defensive Line: Much Higher (3) · Trigger Press: Much More Often (3) · Defensive Transition: Counter-Press (3) · Tackling: Get Stuck In (1) | 12 |
| **Total** | | **26** |

**Player instructions**

- ST (DLF): Pressing Intensity: Higher (2) — pressiona a saída mesmo sendo o pivô
- ST (PO): Pressing Intensity: Higher (2) — idem

**Quando usar.** Perdendo nos últimos 20 minutos (o "estouro" do manual 3.4). Só ele chega em very attacking: é a parte do personagem que às vezes se desestabiliza, então é tática de reta final, não de 90 minutos.

**Atenção.** Com os dois pontas de outlet e a linha muito alta, o contra-ataque adversário pega a zaga em dois contra dois.

**Tweaks.** Sem Press Aggressively nem Urgency: a tática já tem tudo (High Press, Much Higher, Much More Often, Counter-Press, Tempo Higher). Swap Wings se os pontas sumirem. Depois dos 80', perdendo por 1 ou 2: Throw the Kitchen Sink. Acréscimos, escanteio ou falta perto da área: Goalkeeper Up for Set Pieces, desligando no lance seguinte.

### 3.4 `bolero`

Base: "Asymmetric Block FM27 | 4-2-3-1 | Mid Block + Counter-Press" (fmscout), editada pelo Duarte no Leeds em 15/12/2026, com três alterações. Config: `configs/leeds/bolero.json` (mesmos pesos do `tango`). As outras três táticas também têm config no Leeds (`configs/leeds/`).

- **Forma com bola:** `4-2-3-1` assimétrico, vira 3-2-5 (IFB por dentro, AWB dando a largura pela esquerda)
- **Forma sem bola:** `4-4-1-1`, mid block

**Roles (IP/OOP):** GK/GK · DR IFB/HFB · DC CB/SCB · DC BPCB/CCB · DM BBM/SDM · DM DLP/WCDM · WBL AWB/FB · AMR WF/WM · AMC AP/COAM · AML IF/WM · ST CF/CF

**Com bola:** Passing Directness: Shorter · Attacking Width: Wider · Attacking Transition: Counter-Attack · Creative Freedom: More Expressive · Patience: Work Ball Into Box · Distribution: Full-Backs · Goal Kicks: Short · resto neutro.

**Sem bola:** Trigger Press: More Often · Defensive Transition: Regroup · Tackling: Stay On Feet · GK Distribution: sem Short · resto neutro.

**O que mudou da original pra virar Duarte (3 mudanças):**
1. AMC `AM/TAM` → `AP/COAM`: o 10 cria com bola e fica de outlet sem ela. Marcar o volante (`TAM`) é fora do perfil dele.
2. Creative Freedom: Balanced → **More Expressive**: é a instrução assinatura dele.
3. Defensive Transition: Counter-Press → **Regroup**: a base dele é reagrupar. Counter-Press só no empate travado depois dos 60' ou perdendo, como no `tango`.

**Fora do perfil que ficou:** `HFB` no DR (é o que segura a linha de 3 assimétrica) e o `CF/CF` sem um 9 que recua. São o desenho da tática original.

---

## 4. Luiz "Casca" Ferreira

Mentality entre defensive (só nos últimos 10) e positive. 4-4-2 com e sem bola, sempre. Muda roles, mentality e instruções; nunca a forma.

**Revisão de 30/11/2026.** As versões anteriores davam menos de 30% de posse contra time pequeno e o ataque ficava só com os dois atacantes. Estas são o consenso de três análises (opus, sonnet e haiku). Saíram Bypass Press, More Direct, tiro de meta longo e Counter-Attack (devolviam a bola). Na base saiu o Less Often e entraram dois MC (um fica, outro chega) e um atacante de ligação. Configs: `muralha`, `muralha_bal` (postura balanced), `trator`, `cadeado`.

### 4.1 `muralha`

> *Duas linhas de quatro, e a bola passa por todas elas.*

- **Forma com bola:** `4-4-2`
- **Forma sem bola:** `4-4-2`
- **Mentality:** positive contra time menor; balanced no resto (ver as duas posturas)
- **Linha de roles:** `GK/GK, FB/HFB, CB/SCB, CB/CCB, WB/FB, MP/SCM, CHM/CM, W/TWM, W/TWM, TF/CF, DLF/TCF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Goalkeeper | Goalkeeper | 1+1 |
| DL | Full-Back | Holding Full-Back | 0+1 |
| DC | Centre-Back | Stopping Centre-Back | 1+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Full-Back | 0+0 |
| MC | Midfield Playmaker | Screening Central Midfielder | 2+1 |
| MC | Channel Midfielder | Central Midfielder | 1+0 |
| ML | Winger | Tracking Wide Midfielder | 0+1 |
| MR | Winger | Tracking Wide Midfielder | 0+1 |
| ST | Target Forward | Centre Forward | 1+0 |
| ST | Deep-Lying Forward | Tracking Centre Forward | 2+1 |

Complexidade das roles: 9 com bola, 8 sem bola.

**Com bola.** Sai curto pelos zagueiros e passa pelo Midfield Playmaker, que fica. O DLF recua entre as linhas; o Channel Midfielder e os dois pontas chegam com o Target Forward. À direita o Wing-Back passa o ponta; à esquerda o lateral fica. Tudo continua terminando em cruzamento pro TF.

**Sem bola.** 4-4-2 reto, pressão e transição no padrão. A linha sobe pra encurtar o campo; o MP fica de Screening na frente da zaga e o DLF acompanha o volante adversário.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Pass Reception: Pass to Feet (1) · Attacking Width: Wider (1) · Progress Through: Both Flanks (1) · Supporting Runs: Right Overlap (1) · Crossing Style: Floated Crosses (1) · Set Pieces: Play for Set Pieces (1) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 8 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Line: Higher (2) · Pressing Trap: Trap Outside (0) · Tackling: Stay on Feet (1) · Cross Engagement: Stop Crosses (1) | 5 |
| **Total** | | **13** |

**Player instructions**

- DL (FB): Positioning: Hold Position (1)
- MC (MP): Positioning: Hold Position (1) — quem sobe é o CHM. Se a bola emperrar no meio, tirar
- ML (W): Cross To: Target Man (2)
- MR (W): Cross To: Target Man (2)
- ST (TF): Dribbling: Hold Up Ball (1) — segura pra quem chega

**Quando usar.** O padrão. **Duas posturas da mesma tática:**

| Postura | Quando | ST2 | Defensive Transition | Custo |
|---|---|---|---|---|
| **positive** | Contra time menor, desde o início | `DLF/TCF` | Standard (0) | 13 |
| **balanced** | Adversário igual ou maior, vencendo por 2+, ou sofrendo contra-ataque | `CHF/CF` | Regroup (1) | 14 |

Na balanced a linha de roles só troca o ST2 (`muralha_bal.json`).

**Tweaks.** Get Physical contra time técnico. Play with More Patience contra bloco baixo. Exploit the Width se o adversário fechar por dentro.

### 4.2 `trator`

> *Mesmo 4-4-2, mais gente na área.*

- **Forma com bola:** `4-4-2`
- **Forma sem bola:** `4-4-2`
- **Mentality:** positive (o teto dele)
- **Linha de roles:** `GK/GK, WB/FB, CB/SCB, CB/CCB, WB/FB, MP/SCM, CHM/CM, W/TWM, W/TWM, TF/CF, PO/CF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Goalkeeper | Goalkeeper | 1+1 |
| DL | Wing-Back | Full-Back | 0+0 |
| DC | Centre-Back | Stopping Centre-Back | 1+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Wing-Back | Full-Back | 0+0 |
| MC | Midfield Playmaker | Screening Central Midfielder | 2+1 |
| MC | Channel Midfielder | Central Midfielder | 1+0 |
| ML | Winger | Tracking Wide Midfielder | 0+1 |
| MR | Winger | Tracking Wide Midfielder | 0+1 |
| ST | Target Forward | Centre Forward | 1+0 |
| ST | Poacher | Centre Forward | 1+0 |

Complexidade das roles: 8 com bola, 6 sem bola.

**Com bola.** A `muralha` com os dois laterais subindo, tempo alto e Poacher na área. O cruzamento cedo fica porque agora tem CHM e dois pontas chegando. Sem Shots From Distance: Encourage.

**Sem bola.** Perdeu, pressiona na hora (Counter-Press); fora disso pressão no padrão. Atrás da bola ficam os zagueiros e o MP. Os dois pontas voltam: sem Wide Outlet.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Pass Reception: Pass to Feet (1) · Attacking Width: Much Wider (2) · Tempo: Higher (1) · Progress Through: Both Flanks (1) · Supporting Runs: Overlap Both Flanks (1) · Patience: Hit Early Crosses (1) · Crossing Style: Floated Crosses (1) · Set Pieces: Play for Set Pieces (1) · Goal Kicks: Short (1) · GK Distribution Target: Centre-Backs (1) | 11 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Line: Higher (2) · Defensive Transition: Counter-Press (3) · Pressing Trap: Trap Outside (0) · Tackling: Stay on Feet (1) · Cross Engagement: Stop Crosses (1) | 8 |
| **Total** | | **19** |

**Player instructions**

- MC (MP): Positioning: Hold Position (1) — a proteção à frente da zaga
- ML (W): Cross To: Target Man (2)
- MR (W): Cross To: Target Man (2)
- ST (TF): Dribbling: Hold Up Ball (1) — segura pra quem chega

**Quando usar.** Perdendo ou precisando do gol. **Válvula:** se sofrer 2 contra 1 pela esquerda, o DL volta pra `FB/HFB` e o overlap vira só Right.

**Tweaks.** Get Physical no jogo truncado. Play with More Urgency só se o Tempo Higher não bastar. Nos acréscimos, Goalkeeper Up for Set Pieces.

### 4.3 `cadeado`

> *Fecha a porta, mas não joga a chave fora.*

- **Forma com bola:** `4-4-2 2DM`
- **Forma sem bola:** `4-4-2 2DM`
- **Mentality:** cautious (defensive nos últimos 10)
- **Linha de roles:** `GK/LHGK, FB/HFB, NNCB/SCB, CB/CCB, FB/HFB, DLP/SDM, DM/SDM, WM/TWM, WM/TWM, TF/COCF, DLF/TCF`

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | Goalkeeper | Line-Holding Goalkeeper | 1+0 |
| DL | Full-Back | Holding Full-Back | 0+1 |
| DC | No-Nonsense Centre-Back | Stopping Centre-Back | 0+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Full-Back | Holding Full-Back | 0+1 |
| DM | Deep-Lying Playmaker | Screening Defensive Midfielder | 1+1 |
| DM | Defensive Midfielder | Screening Defensive Midfielder | 0+1 |
| ML | Wide Midfielder | Tracking Wide Midfielder | 0+1 |
| MR | Wide Midfielder | Tracking Wide Midfielder | 0+1 |
| ST | Target Forward | Central Outlet Centre Forward | 1+1 |
| ST | Deep-Lying Forward | Tracking Centre Forward | 2+1 |

Complexidade das roles: 6 com bola, 10 sem bola.

**Com bola.** Sem pressa: recuperou, sai pelo Deep-Lying Playmaker. Sem chutão obrigatório do goleiro (Goal Kicks Mixed, alvo Balanced). O TF e o DLF prendem a bola até o time sair. O zagueiro No-Nonsense fica só aqui, pra limpar a área.

**Sem bola.** Bloco baixo inteiro, dois volantes de Screening, DLF no volante adversário.

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Pass Reception: Pass to Feet (1) · Attacking Width: Narrower (1) · Tempo: Lower (1) · Set Pieces: Play for Set Pieces (1) · Creative Freedom: More Disciplined (3) · Attacking Transition: Hold Shape (1) · GK Distribution Speed: Slow Pace Down (1) | 9 |
| Sem bola | Line of Engagement: Low Block (0) · Defensive Line: Lower (1) · Defensive Line Behaviour: Drop Off More (1) · Trigger Press: Less Often (1) · Defensive Transition: Regroup (1) · Tackling: Stay on Feet (1) · Cross Engagement: Stop Crosses (1) | 6 |
| **Total** | | **15** |

**Player instructions**

- DM (DLP): Positioning: Hold Position (1)
- ST (TF): Dribbling: Hold Up Ball (1)
- DL (FB): Positioning: Hold Position (1)
- DR (FB): Positioning: Hold Position (1)

**Quando usar.** Vencendo, dos 70' em diante. Nos últimos 10, com a mentality defensive, Time Wasting: More Often é ajuste opcional (custo não confirmado; se estourar, tirar Set Pieces antes de Hold Shape). Posse baixa aqui é esperada. Entre as linhas: Trap Outside e, se não resolver, linha Standard.

**Tweaks.** Disrupt quando o adversário roda a bola na entrada da área. Depois dos 85', vencendo por um: Shut Up Shop no lugar do Disrupt. Take a Breather só por cansaço.

### 4.4 `trincheira`

> *Cava, espera e sai em dois passes.*

Inspirada no Atlético do Simeone, ditada pelo usuário em 04/12/2026 e fechada em consenso entre dois agentes (opus e sonnet). Config: `trincheira`. **Revisão de 12/12/2026** (escolha do usuário, pra ficar mais Casca): ST2 `PO/SOCF` → `CHF/TCF` e zaga `CB/CB` + `CB/CB` → `CB/SCB` + `CB/CCB`.

- **Forma com bola:** `4-4-2`
- **Forma sem bola:** `4-4-2`
- **Mentality:** cautious
- **Linha de roles:** `NNGK/GK, FB/FB, CB/SCB, CB/CCB, FB/FB, W/WM, CHM/SCM, CHM/SCM, W/WM, CHF/TCF, TF/COCF`

**Do ditado pra cá.** Ditado: `GK NGK/GK · DR FB/FB · DC CB/CB · DC CB/CB · DL FB/FB · MR IW/WMF · MC CHM/DM · MC CHM/DM · ML W/WMF · ST P/SCF · ST CFD/OCF`. Leitura das siglas: NGK = No-Nonsense Goalkeeper, WMF = Wide Midfielder sem bola, "DM" no MC = Screening Central Midfielder (não existe DM sem bola no MC), P = Poacher, SCF = Splitting Outlet Centre Forward, CFD = Centre Forward, OCF = Central Outlet Centre Forward. As duas alterações permitidas na época:

1. **ST `CF/COCF` → `TF/COCF`.** Sempre um TF: sem ele o cruzamento e a bola parada não têm destino.
2. **MR `IW/WM` → `W/WM`.** IW está fora do perfil e, com dois CHM e dois atacantes, punha cinco por dentro e deixava o lado direito só com o lateral. A assimetria do Simeone fica no overlap da direita.

**Resíduos assumidos** (ficaram do ditado, fora do 4.2 de `managers_tactics.md`): goleiro No-Nonsense (remendado com Goal Kicks: Mixed e sem alvo do goleiro); Counter-Attack, que é "nunca na base" mas aqui é tática de jogo grande, com posse baixa aceita.

| Slot | Com bola | Sem bola | Cx |
|---|---|---|---|
| GK | No-Nonsense Goalkeeper | Goalkeeper | 0+1 |
| DL | Full-Back | Full-Back | 0+0 |
| DC | Centre-Back | Stopping Centre-Back | 1+1 |
| DC | Centre-Back | Covering Centre-Back | 1+1 |
| DR | Full-Back | Full-Back | 0+0 |
| MC (esq) | Channel Midfielder | Screening Central Midfielder | 1+1 |
| MC (dir) | Channel Midfielder | Screening Central Midfielder | 1+1 |
| ML | Winger | Wide Midfielder | 0+0 |
| MR | Winger | Wide Midfielder | 0+0 |
| ST | Channel Forward | Tracking Centre Forward | 1+1 |
| ST | Target Forward | Central Outlet Centre Forward | 1+1 |

Complexidade das roles: 6 com bola, 7 sem bola.

**Com bola.** Recuperou, sai rápido: o TF segura, o Channel Forward ataca as costas pelo canal, os pontas abertos cruzam pro TF. O CHM esquerdo segura posição; o direito chega pelo canal. O lateral direito passa o ponta (Right Overlap); o esquerdo fica.

**Sem bola.** Duas linhas de quatro compactas, os dois MC de Screening fechando o meio, funil pros lados (Trap Outside) e cruzamento bloqueado. Na zaga, um sai no centroavante e o outro cobre. O CHF volta acompanhando o volante adversário (TCF); o TF fica alto no meio como única saída (COCF).

**Team instructions**

| Fase | Instruções | Custo |
|---|---|---|
| Com bola | Pass Reception: Pass to Feet (1) · Attacking Width: Wider (1) · Attacking Transition: Counter-Attack (2) · Progress Through: Both Flanks (1) · Supporting Runs: Right Overlap (1) · Crossing Style: Floated Crosses (1) · Set Pieces: Play for Set Pieces (1) · Goal Kicks: Mixed (0) | 8 |
| Sem bola | Line of Engagement: Mid Block (1) · Defensive Line: Standard (0) · Defensive Transition: Regroup (1) · Pressing Trap: Trap Outside (0) · Tackling: Stay on Feet (1) · Cross Engagement: Stop Crosses (1) | 4 |
| **Total** | | **12** |

**Player instructions**

- DL (FB): Positioning: Hold Position (1)
- MC esq (CHM): Positioning: Hold Position (1) — o que fica; o outro chega
- ML (W): Cross To: Target Man (2)
- MR (W): Cross To: Target Man (2)
- ST (TF): Dribbling: Hold Up Ball (1)

**Quando usar.** Adversário claramente maior, quase sempre fora, aceitando posse baixa e vivendo de recuperação e contra-ataque. Igual ou pouco maior continua `muralha_bal`. Vencendo, `cadeado` a partir dos 70'; perdendo, `trator`. **Válvula:** sofrendo entre as linhas, Defensive Line sobe pra Higher (2) antes de mexer na mentality (4.4 do manual).

**Tweaks.** Get Physical é a assinatura e o lado "cholo" dela (no lugar de Get Stuck In, que abriria o buraco entre as linhas); Disrupt se o adversário dominar mesmo assim; Shut Up Shop depois dos 85' vencendo por um; Goalkeeper Up for Set Pieces perdendo nos acréscimos. Nunca Go Long, Press Aggressively nem Press Less Aggressively.
