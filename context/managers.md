# Managers

Save atual: 4 técnicos — Giovani, Bruno Keller, Rafael Duarte e Luiz "Casca" Ferreira.

## Background (criação do técnico)

Escolhas feitas na tela de criação do técnico (Head Coach Creation) e a história por trás.

### Carreira de jogador

| Técnico | Nível | História |
|---|---|---|
| Giovani | Domestic Champion | Volante cerebral, campeão nacional pela organização, não pelo talento. Origem do eixo "cérebro". |
| Bruno Keller | Top Tier Contender | Jogador de garra e motor físico, presença constante na primeira divisão sem ser estrela. Formado no Botafogo. |
| Rafael Duarte | Continental Icon | Ex-camisa 10 argentino, campeão da Libertadores no talento individual. Origem do culto à técnica e do lado emocional. |
| Luiz "Casca" Ferreira | Lower League Veteran | Zagueiro "casca-grossa" de divisões de acesso. Origem do pragmatismo, do 4-4-2 e do valor que dá a experiência e jogo aéreo. |

### Experiência fora de campo

| Técnico | Função | Quão conhecido | Licença | História |
|---|---|---|---|---|
| Giovani | Recruitment & Soccer Operations | médio | Continental Pro | Passou por planejamento e estratégia de clube; pensa o time como sistema e em sequências. Estudou o jogo de forma metódica e foi até a licença máxima. |
| Bruno Keller | Medical | médio a alto | Continental A | Trabalhou em preparação física; daí a obsessão por intensidade, resistência e rodízio do elenco. Tirou a licença em paralelo ao departamento físico e parou um degrau abaixo da Pro. |
| Rafael Duarte | Punditry & Media | alto | Continental B | Ídolo que virou comentarista de TV; explica o lado emocional e a boa relação com a imprensa. Passou anos na TV em vez do curso: chega com fama e pouca licença. |
| Luiz "Casca" Ferreira | Coaching | baixo a médio | National A | Virou auxiliar nas divisões de acesso; aprendeu o 4-4-2 tradicional na prática. Licença da federação nacional, tirada aos poucos nas divisões de acesso. |

### Estilo e personalidade

| Técnico | Estilos de treinador | Personalidade |
|---|---|---|
| Giovani | Systems Builder, Tactician, Defensive | Driven, Accomplished |
| Bruno Keller | Energetic, Attacking, Specialist (físico) | Inspirational, Driven |
| Rafael Duarte | Entertainer, Attacking, Developer | Convincing, Inspirational |
| Luiz "Casca" Ferreira | Pragmatist, Defensive, Tactician | Disciplined, Resilient |

## Regras gerais

**Atributos mais valorizados (top 5):**

| Técnico | Top 5 |
|---|---|
| Giovani | Posicionamento (OtB pra atacantes), Decisões, Trabalho de Equipe, Concentração, Antecipação |
| Bruno Keller | Ritmo/Aceleração, Ritmo de Trabalho, Resistência, Agressividade, Bravura |
| Rafael Duarte | Técnica, Visão/Criatividade, Drible, Aceleração, Flair |
| Luiz Casca | Cabeceio, Impulsão, Trabalho de Equipe, Concentração, Posicionamento (inferido) |

**Hard gates — Giovani:** Decisions ≥ 12, Teamwork ≥ 12, Concentration ≥ 12, Determination ≥ 10; piso de Positioning por posição (BPD/DM ≥ 14, FB/WB ≥ 13, meio ≥ 12, AP ≥ 11, atacantes usam OtB ≥ 13). Flair penalizado acima de 13.

**Hard gates — Keller:** Stamina ≥ 13, Work Rate ≥ 13, Aggression ≥ 12, Bravery ≥ 12; piso de Pace por role (BPD/WB ≥ 14, W ≥ 15, PF ≥ 15, meio central ≥ 12).

**Duarte:** idade pesa muito — pace e drible caem forte depois dos 30; evitar veteranos em roles-chave.

**Scoring (tier list, `manager_fit.py`; não é o que escala o time):** a função do Giovani pesa os atributos top, penaliza Flair > 13 e usa OtB no lugar de Pos pros atacantes. A do Duarte pesa forte Technique, Vision, Dribbling, Flair, Acceleration.

**Regras de formação:**
- Nomes de formação sempre em minúsculo; variantes de role relevantes ganham versão (ex: `<nome> v2`).
- Nenhum técnico tem formação FM27 definida ainda. As táticas da era FM24/FM26 foram descartadas; formas, roles e instruções permitidas para cada um estão em `managers_tactics.md`.

**Tiers de transferência:** Tier 1 = Evito vender · Tier 2 = Negocio · Tier 3 = Vejo ofertas · Tier 4 = Procuro vender.

Ao sugerir roles ou mudança de formação, ler o perfil do técnico (abaixo) e `managers_tactics.md`.

### Atributos por posição (perfil do técnico)

Desde 21/12/2026 os atributos do técnico não são mais multiplicadores gerais. Cada um tem 2 ou 3 atributos por posição em `fm27/manager_profiles.json`, e a config só diz qual perfil usar (`"manager": "giovani"`).

| Posição | Giovani | Keller | Duarte | Casca |
|---|---|---|---|---|
| GK | Posicionamento, Decisões, Concentração | Saída do Gol, Aceleração, Bravura | Passe, Primeiro Toque, Excentricidade | Alcance Aéreo, Concentração, Liderança |
| DC | Posicionamento, Decisões, Concentração | Ritmo, Agressividade, Ritmo de Trabalho | Técnica, Visão, Drible | Cabeceio, Impulsão, Concentração |
| Laterais (DL DR WBL WBR) | Posicionamento, Decisões, Concentração | Ritmo de Trabalho, Ritmo, Resistência | Técnica, Drible, Flair | Impulsão, Concentração, Cabeceio |
| DM | Decisões, Posicionamento, Concentração | Ritmo de Trabalho, Agressividade, Ritmo | Visão, Técnica, Drible | Concentração, Cabeceio, Força |
| MC | Decisões, Posicionamento, Trabalho de Equipe | Resistência, Ritmo de Trabalho, Aceleração | Visão, Drible, Técnica | Trabalho de Equipe, Força, Cabeceio |
| AMC | Decisões, Trabalho de Equipe, Flair (negativo) | Ritmo de Trabalho, Aceleração, Agressividade | Visão, Flair, Drible | Trabalho de Equipe, Ritmo de Trabalho, Força |
| Lados (ML MR AML AMR) | Decisões, Trabalho de Equipe, Concentração | Ritmo, Ritmo de Trabalho, Resistência | Drible, Flair, Visão | Trabalho de Equipe, Cruzamento, Concentração |
| ST | Sem Bola, Decisões, Trabalho de Equipe | Ritmo de Trabalho, Ritmo, Agressividade | Técnica, Visão, Flair | Cabeceio, Impulsão, Trabalho de Equipe |

- **Pesos:** 0.10, 0.08 e 0.06, na ordem da tabela (o Flair do AMC do Giovani é -0.06). Valem em pontos do slot por ponto de atributo acima da média de quem joga naquela posição no elenco. Um DC com Cabeceio 2 pontos acima da média dos DCs ganha +0.20 com o Casca.
- **Por que a média da posição:** com a média do elenco inteiro, os volantes ganhavam bônus com o Giovani e os zagueiros com o Casca só por serem volantes e zagueiros.
- **Critério de escolha:** as marcas do técnico (top 5 e hard gates) vêm primeiro, mesmo quando a role da posição já pede o atributo: o perfil reforça esse peso de propósito (decisão do usuário, 21/12/2026). Não existe trava contra isso.
- **Intensidade:** `manager_weight` na config ou `--set manager_weight=2` (1 é o normal, 0 desliga).
- `multipliers` fica só com a forma (abaixo). Um atributo passado em `--mult` continua geral, com z do elenco inteiro, e soma ao perfil.

### Hiperparâmetros de forma (multipliers)

Pesos de forma nas configs (`configs/<time>/*.json`, chave `multipliers`). Decididos em 27/11/2026, depois de um debate com auditor sobre o export do Corinthians de 27/11 21:08.

| Técnico | `Av Rat` | `Last 5 Games` | Por quê |
|---|---|---|---|
| Giovani | 0.3 | 0 (num jogo pontual: `--mult 'Last 5 Games=0.1'`) | Planeja em sequência, não reage a fase. A temporada vale, os 5 últimos não. |
| Bruno Keller | 0.15 | 0.1 | O rodízio dele é físico (condição/carga), não nota. A forma pesa pouco. |
| Rafael Duarte | 0.2 | 0.4 | É o único que reage à forma recente, mas sem o 0.7 antigo, que deixava 5 jogos decidirem o XI. |
| Luiz "Casca" Ferreira | 0.3 | 0 | XI estável. A temporada desempata, a fase não. |

**Regras:**
- **Av Rat é a base, Last 5 só desempata.** `Last 5 Games Club` conta jogo de base e reserva: no export de 27/11, 19 dos 24 jogadores sem jogo no profissional tinham nota (Matheus Corrêa, 0 apps, 7.50, a maior do elenco).
- **O parser corrige pela amostra quando o export tem `Apps`.** O `Av Rat` é encolhido para a média do elenco ponderada por jogos, com k = 10 jogos fictícios (`AV_RAT_SHRINK_K` em `fm27/parse_raw.py`): um 7.40 em 1 jogo vira 6.90. O `Last 5` de quem tem 0 apps vira vazio. Valor vazio vira z = 0, ou seja, a média de quem jogou: neutro, não punição.
- **Peso de forma ≥ 0.25 em `Last 5` é alto demais.** Na `compasso`, `Last 5` a 0.25 já trocava o Hugo Souza (55 jogos) pelo Renan Ribeiro (goleiro de copa, 5 jogos). Isso é um degrau, não um ajuste fino.
- **Teste de sanidade ao mexer em peso de forma:** o goleiro titular absoluto não pode cair por causa de forma. Se cair, o peso está alto.
- **Coluna obrigatória no export:** `Average Rating Club` e `Apps`, junto com `Last 5 Games Club`. Sem `Av Rat`, o peso dele vale zero na prática (todo mundo z = 0). Sem `Apps`, não há encolhimento.

**Pendências:**
- Os exports atuais de Palmeiras, Roma e Bahia ainda não têm `Av Rat` nem `Apps`, então hoje só o `Last 5` conta lá. Na Roma, só 31 dos 76 jogadores têm `Last 5`.
- O eixo real de rodízio do Keller é carga física (`Match Load`, "Heavy 5 matches (350/450 minutes)"), que o parser já lê (`--load`, `--top-load` no `run_team.py`). `Fatigue` vem vazia no export.

## Perfis

*Textos de personagem escritos na era FM24: os nomes de role citados aqui (BallWinningMidfielder, ShadowStriker, PressingForward…) são do FM24. A tradução para roles FM27 está em `managers_tactics.md`, seção 7.*

Giovani
 
Giovani is a structured, adaptive, and system-driven manager. He builds his teams around balance: controlled possession, organized pressing, and clear roles. Typically using shapes like 4-2-2-2 or 4-3-1-2, he ensures there’s always defensive protection (e.g., DefensiveMidfielder + BallWinningMidfielder) and attacking coordination (AdvancedPlaymaker + ShadowStriker + a balanced striker duo like TargetForward + PressingForward).
 
With the ball: controlled, positional, efficient — he values structure over improvisation.
Without the ball: organized press, compact shape, minimal chaos.
Transitions: calculated — he attacks fast when it’s on, but doesn’t force it.
 
Game approach:
 
plans ahead (thinks in sequences, not just the current match)
adjusts roles before changing systems
increases intensity when losing but keeps structure intact
manages leads through control, not retreat
 
 
Rafael Duarte
 
Rafael is a fluid, emotional, and momentum-driven manager. His teams are less about structure and more about expression, using flexible systems like 4-2-3-1 or 4-3-3 that allow players to move freely between lines. He relies heavily on technical players (AdvancedPlaymaker, Mezzala, ShadowStriker, SecondStriker) to create solutions in real time.
 
With the ball: fluid, combinational, creative — prioritizes freedom and improvisation.
Without the ball: mid-block, reactive, shape varies depending on confidence.
Transitions: explosive but inconsistent — driven by emotion and game state.
 
Game approach:
 
reacts to momentum and recent results
changes shape and roles more freely
when losing → increases risk fast, sometimes destabilizing the team
when winning → slows down and leans on technical control
 
Bruno Keller
 
Bruno Keller is an intense, proactive, and physically demanding manager. He builds his teams around aggression, verticality, and relentless pressing. Usually deploying a 4-3-3 or 4-2-3-1, he prioritizes athletic players capable of sustaining a high tempo for the full 90 minutes. Every role is selected to maximize intensity, with PressingForwards, BoxToBoxMidfielders, WingBacks, and BallPlayingCentreBacks forming the backbone of his system.
 
With the ball: direct, vertical, and aggressive — he looks to attack quickly, stretch the opposition, and create chances before the defense can reorganize.
Without the ball: relentless high press, aggressive defensive line, and constant pressure on the ball carrier.
Transitions: explosive — he wants to win the ball back immediately and attack at pace before the opponent can recover.
 
Game approach:
 
prioritizes intensity over possession
rotates the squad aggressively to maintain physical output
reacts quickly to changes in the match through substitutions
increases pressing when losing and rarely compromises his attacking identity
protects leads by keeping the opponent pinned back rather than sitting deep
Luiz "Casca" Ferreira
 
Luiz "Casca" Ferreira is a pragmatic, disciplined, and traditional manager. He believes consistency and organization win championships, preferring proven systems over tactical experimentation. Most often lining up in a classic 4-4-2, his teams are physically competitive, defensively solid, and built around clear positional responsibilities. He values experienced players, aerial strength, and tactical discipline above individual flair.
 
With the ball: direct and purposeful — he progresses quickly into attacking areas, frequently using wide players and crosses to supply a TargetForward.
Without the ball: compact defensive shape with disciplined positioning, prioritizing defensive solidity over aggressive pressing.
Transitions: fast but simple — upon winning possession, he looks to attack vertically with minimal unnecessary passing.
 
Game approach:
 
trusts a stable starting XI and rotates only when necessary
prefers small tactical adjustments over major structural changes
values cohesion and familiarity above tactical flexibility
when losing, increases attacking commitment without abandoning defensive balance
when protecting a lead, slows the game down, becomes more compact, and relies on organization rather than possession
