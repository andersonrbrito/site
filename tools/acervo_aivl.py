"""Textos em português da AI Video Library (github.com/Aaryan6/ai-video-library, MIT) para o AcervO_.
Usado por tools/acervo_sync.py. Uma linha por peça: id|nome|descrição. Peça nova sem texto aqui entra com o título original e aparece em "Falhas"."""

TIPOS = {  # tipo da animação: grupo, quando usar
 "hook": ("Ganchos", "primeiros 2 a 3 segundos do vídeo"), "words": ("Palavras grandes", "palavra-chave da frase"), "transition": ("Passagens de cena", "troca de cena ou de assunto"),
 "number": ("Números e gráficos", "valor, contagem, porcentagem"), "list": ("Listas e passos", "três pontos, etapas, checklist"), "compare": ("Comparações", "isto contra aquilo, antes e depois"),
 "proof": ("Provas e documentos", "relatório, recibo, manchete"), "screen": ("Telas e aplicativos", "celular, chat, botão, painel"), "object": ("Objetos e ideias", "objeto que encena a frase"),
 "people": ("Pessoas", "equipe, cliente, diálogo"), "time": ("Tempo e datas", "prazo, calendário, anos"), "ending": ("Finais", "chamada para seguir e assinatura")}
ESTILO_LEG = {"kinetic-stack": "pilha de frases em tamanhos diferentes", "pill-box": "palavra dentro de caixa", "strip-bar": "palavra sobre faixa", "word-pop": "palavra por palavra"}
SOM_G = {"whoosh": "Passagens", "notification": "Avisos", "mouse-click": "Cliques e fita", "riser": "Subidas", "paper": "Papel", "camera": "Câmera", "ui": "Interface", "glitch": "Glitch", "impact": "Impacto", "pop": "Pop", "record-scratch": "Disco e rebobinar", "other": "Pedra", "money": "Dinheiro", "typing": "Digitação"}
MUS_G = {"dark": "sombria", "electronic": "eletrônica", "groove": "com balanço", "cinematic": "cinematográfica", "quiet-bed": "base discreta para fala", "documentary": "documentário e investigação", "pulse": "pulso constante"}

TXT = """
amber-numbered-pills|Pílulas de vidro numeradas|Três passos ou soluções em vidro fosco, entrando um por vez ao lado de quem fala.
amber-request-orbit|Pedidos em órbita|Pedidos girando em volta do rosto num círculo. Mostra sobrecarga ou dependência.
amber-team-delegation|Tarefas por pessoa|Pílulas com avatar colorido e check animado para mostrar quem faz o quê.
amber-chat-counter|Mensagens com contador|Balões de chat chegando e um contador que salta. Para pergunta repetida e atrito.
amber-tilted-card-badge|Checklist inclinado|Cartão de checklist ou documento com checks animados e uma pílula de legenda.
amber-ceo-calendar|Agenda de 5 dias|Calendário da semana com um bloco de foco que cai no lugar.
amber-focus-timer|Cronômetro de foco|Conta horas ou minutos poupados em números brilhantes, com barra de progresso.
amber-growth-chart|Curva de crescimento|Curva que se desenha subindo dentro de um painel de vidro, com marcos no caminho.
amber-light-wash|Vazamento de luz âmbar|Faixa diagonal de luz que passa em 0,75 s entre duas cenas.
amber-summary-outro|Resumo final em 3 linhas|Fechamento com título inclinado, três linhas com ícone e botão de chamada.
amber-behind-subject-type|Título atrás da pessoa|Título gigante brilhando atrás do recorte de quem fala. Pede um recorte em webm.
bp-draw-on-hook|Peça que se desenha e é medida|Linhas de construção cruzam a folha, o contorno aparece e as cotas entram. Abre vídeo de como funciona.
bp-exploded-layers|Peça aberta em camadas|O objeto fechado se separa em camadas com nome. Serve para produto, equipe ou receita.
bp-unit-count|Um quadrado por unidade|O número sobe enquanto cada unidade vira um quadrado. Faz o tamanho ser sentido.
bp-detail-zoom|Detalhe circulado que abre|O lápis circula um ponto e ele abre num detalhe redondo ampliado.
bp-wired-route|Ponto que percorre o processo|Etapas ligadas por fio e um ponto amarelo passando por cada uma.
bp-measured-stacks|Duas pilhas na mesma escala|Dois valores montados com os mesmos blocos e medidos. Comparação honesta.
bp-title-block-end|Carimbo de planta como assinatura|Final com a tabela de desenho técnico sendo preenchida: próximo tema e seu nome.
cartoon-two-talking|Dois desenhos conversando|Pergunta e resposta rápida entre dois personagens, com a boca sincronizada.
cartoon-shrug-punchline|Dar de ombros na piada|Um personagem solta a surpresa dando de ombros enquanto o outro encara.
cartoon-told-off|Levando bronca|Um aponta e briga, o outro encolhe. Para erro comum ou aviso, em tom leve.
cartoon-laughing-fit|Crise de riso|Os dois se dobram de rir com lágrimas. Fecha piada. Pede som de risada.
cartoon-talking-object|Objeto que ganha vida|Um objeto ganha rosto, braços e pernas e encena o problema, como o celular com 1% correndo para o carregador.
cartoon-presenter-chart|Apresentador com gráfico|O personagem explica o número enquanto as barras crescem na palavra certa.
cc-bill-sweep-hook|Notas voando no gancho|Cédulas passam na frente e atrás de um título em itálico brilhante. Para dinheiro e vendas.
cc-checkmark-drift-title|Checks 3D flutuando|Checks em 3D em várias profundidades com título em itálico. Para promessa ou garantia.
cc-iris-emoji-reveal|Íris que abre com reações|Um ponto se expande do escuro para o branco e entram emojis de reação.
cc-prop-floating-wipe|Símbolos 3D com corte diagonal|Frase de destaque em fundo claro, símbolos desfocados em volta e saída diagonal.
cc-arc-glow-headline|Título com palavra em arco neon|A linha branca entra desfocada e as letras da segunda palavra acendem em arco.
cc-prop-slide-bullets|Objeto desliza e abre tópicos|Objeto 3D vai para o lado, os tópicos entram e a câmera fecha nele.
cc-red-green-pill-compare|Não diga X, diga Y|Pílula neon vermelha contra verde sobre o produto flutuando.
cc-brain-white-pan|Cérebro em fundo branco|Cérebro 3D com frases em volta e um giro rápido até a conclusão.
cc-macro-zoomout-stack|Do macro ao objeto inteiro|O texto começa sobre o objeto enorme e desfocado, a câmera recua e a frase sobe.
cc-vertical-whip-diamond|Giro vertical até o diamante|Duas linhas sobem com borrão de movimento e revelam o objeto central.
cc-minimal-word-outro|Final minimalista por palavra|Palavras entram uma a uma com brilho suave e fecha no cartão da série.
cg-speaker-punch|Zoom de ênfase em quem fala|Aproxima e afasta nas frases fortes. Dá movimento a uma fala parada.
cg-blinds-cut|Corte de persianas|Barras brancas fecham em 0,15 s e escondem o corte entre gráfico e pessoa.
cg-card-popout|Cartão com pessoas saindo|Cartão azul abre de uma fresta e os recortes saem pela borda de cima. Apresenta de quem se fala.
cg-object-disc|Objeto sobre disco|Um objeto e um número, com um disco azul crescendo atrás.
cg-lens-swap|Troca de objeto pela lente|O objeto antigo encolhe e o novo chega de muito perto da câmera, sem corte.
cg-team-horizon|Equipe no horizonte|A equipe sobe sobre um disco azul enquanto a frase se monta. Dá credibilidade.
cg-ring-silhouettes|Silhuetas no anel|Grupo anônimo dentro de um círculo: seus clientes, sua equipe, os concorrentes.
cg-photo-unfold|Foto que se desdobra|Uma foto real abre de um fio até virar um quadrado de cantos redondos.
cg-roll-swap|Troca rolando|A foto tomba para fora e um disco com ícone rola para o lugar dela.
cg-icon-pop-cta|Chamada com ícone|Última frase sobre quem fala, com um ícone branco saltando junto.
crg-ghost-word-reveal|Palavra fantasma vermelha|Palavra serifada enorme e borrada cresce atrás de uma linha curta. Gancho de clima tenso.
crg-parallax-question-pan|Interrogação gigante|Uma palavra vermelha sobe e corta para uma interrogação em profundidade. Para mistério.
crg-laser-eye-beam|Olho que dispara laser|Olho em vetor abre, sobe e solta um feixe que lança cartões. Metáfora de atenção.
crg-orbiting-red-eyes|Olhos vermelhos em volta|Seis olhos entram pelas bordas e cercam o centro. Todo mundo olhando para você.
crg-invert-geo-flash|Flash invertido|Corte forte com inversão de luz e formas em vermelho e ciano.
crg-spotlight-kinetic-cta|Holofote com chamada|Palavra vermelha enorme atravessa um fundo claro iluminado e vira chamada.
cn-behind-head-giant|Palavra esticada atrás da cabeça|A palavra principal fica atrás da pessoa e a cabeça cobre a parte de baixo.
cn-fade-number|Número gigante que derrete|A sala escurece e o número se dissolve na pessoa pela base.
cn-curved-screens|Carrossel de telas curvas|A câmera corre entre telas curvas em sala branca. Para lugares, clientes ou etapas da carreira.
cn-object-flythrough|Objetos atravessando a câmera|Três objetos 3D giram, param na palavra e passam pela câmera.
cn-year-counter|Ampulheta com anos correndo|Os anos disparam enquanto a frase entra. Para tempo acabando e adiamento.
cn-full-flash-word|Palavra em tela vermelha|Um respiro de silêncio e a tela inteira fica vermelha com a palavra mais forte.
cn-mirror-flip-word|Palavra espelhada que vira|Chega ao contrário e gira para o lado certo. Para inversão e oposto.
cn-follow-card|Botão seguir com cursor|Pílula escura sobe, o cursor toca e vira Seguindo.
cn-blur-transitions|Três cortes com desfoque|Zoom que atravessa, giro rápido e troca de foco, cada um para um clima.
raw-to-grid-hook|Da sala real para a grade|Começa na imagem crua e a sala some, virando grade com título atrás da cabeça.
cancel-rows-wave|Linhas que viram canceladas|Lista de planos ou contas mudando de ativo para cancelado, uma após a outra.
signal-barrier-block|Sinais batendo no muro|Linhas verdes correm e são barradas. Para acesso cortado ou pedido recusado.
valuation-odometer-breakout|Valor grande com curva subindo|A pessoa encolhe para uma moldura enquanto o número gira e a curva sobe.
training-glass-lockout|Painel ao vivo bloqueado|Código, gráfico e progresso são varridos de vermelho e travam.
paid-tier-blocked|Pagou e foi bloqueado|O preço fica atrás da cabeça, o cartão mostra pago e o mesmo cartão é bloqueado.
quote-highlighter-drop|Citação grifada e queda|Marca a frase importante de um texto e mostra a curva caindo depois.
split-locked-vs-open|Fechado para você, aberto para eles|Dois cartões de vidro inclinados, vermelho e verde. Regra diferente para cada lado.
ladder-pullup-summit|Escada puxada no topo|Alguém chegou lá e recolheu a escada. Metáfora de barreira para os outros.
radar-next-follow|Radar que termina em seguir|O radar acende quatro nomes, faz a pergunta e a câmera entra na chamada.
ec-coin-ride-hook|Moeda na curva com nomes|A moeda sobe um horizonte fotografado e o nome aparece atrás. Abertura de lançamento.
ec-same-price-roll|Versão muda, preço fica|Só o último dígito gira e o preço continua igual.
ec-coin-highlighter|Moeda passa o marca-texto|A página sobe, a câmera vai até uma linha e a moeda grifa o trecho.
ec-dive-through-o|Mergulho pela letra O|A moeda pula dentro do O e a câmera atravessa para a cena de trás.
ec-one-becomes-nineteen|Uma moeda vira 19|A moeda se multiplica enquanto o número sobe e aparece a placa de pare.
ec-coin-protest|Moedas em protesto|Dezenove moedas pulam no morro com uma placa. Para grupo reclamando.
ec-rule-retype|Regra com palavra trocada|Uma palavra é apagada letra por letra e outra é digitada. Muda o sentido.
ec-headphones-on|Fones no ouvido|Os recados chegam, a moeda joga fora e coloca o fone. Alguém não quis ouvir.
ec-coin-padlock|Correntes com cadeado|Duas correntes cruzam o bloco e a moeda fecha como cadeado.
ec-message-relay|Mensagem passada adiante|Uma pessoa ou agente chama os outros por linhas pontilhadas.
ec-hidden-slab|Peça escondida atrás|A moeda puxa uma placa laranja que estava atrás da clara. Tinha uma segunda coisa.
ec-reel-rewind|O vídeo rebobina|Os quadros anteriores do próprio vídeo passam ao contrário. Para voltar e explicar.
ec-shield-split|Escudo que barra|A moeda empurra a placa e um escudo cai e divide tudo. A regra barrou no fim.
ec-bubble-count|Oitenta balões contados|Cada mensagem vira um balão de verdade. Para sentir uma quantidade até 80.
ec-tag-people|Moeda marca as pessoas|Pula de cabeça em cabeça e cada uma acende. Até sete pessoas.
ec-jigsaw-smash|Quebra-cabeça desmontado e refeito|A imagem vira 36 peças e volta. Problema difícil resolvido.
ec-careful-tape|Capacete, cones e fita|Cuidado demais, regra de segurança ou obra em andamento.
ec-double-ticks|Conferido duas vezes|Trinta checks entram e uma segunda onda laranja confere de novo.
ec-coin-slot-unlock|Moeda libera a cor|A imagem fica cinza até a moeda cair na fenda. Para recurso pago ou upgrade.
ec-hundred-dots|Cem pontos, um por cento cada|A lupa desce e a quantidade certa de pontos muda de cor.
ec-two-bars-hop|Duas barras em escala|A moeda pula da barra antiga para a nova. Mesma base, comparação justa.
ec-alarm-deadline|Moeda vira despertador|Os ponteiros correm até a hora e o alarme toca. Para prazo.
ec-follow-orbit|Moedas em volta do perfil|Doze moedas circulam a foto, o arroba aparece e o botão é clicado.
le-3d-storefront-backdrop|Vitrine 3D atrás da pessoa|Uma loja inclinada se monta atrás da cabeça e a câmera sai rápido.
le-focus-product-card|Cartão de produto com foco|O foco corre pelo título, estrelas e preço de um anúncio.
le-perspective-stat|Número preso na parede|O número acompanha a perspectiva da parede e a pessoa passa na frente.
le-mist-dashboard-rise|Névoa branca até o painel|A névoa sobe, a câmera acompanha e aparece um painel de vendas completo.
le-checklist-proof-stack|Checklist que vira prova|As linhas ganham foco uma a uma e dão lugar aos gráficos.
le-phase-card-stack|Quatro fases em cartões|Cartões escuros saltam sobre o vídeo desfocado, um por fase.
lt-hook-flood|Barras que inundam a tela|Três barras criam tensão, enchem palavra por palavra e a tela fica verde-limão.
lt-crowd-to-few-pixels|Multidão vira três|Uma grade de gente em pixel encolhe para poucos. Não é para todo mundo.
lt-lanyard-pass-flip|Crachá que balança e vira|Crachá cai no cordão, balança e gira. Para convite, VIP ou evento.
lt-option-picker-locked|Opção bloqueada que treme|O cursor clica no item trancado e ele recusa tremendo.
lt-crt-corridor-flythrough|Voo por TVs antigas|A câmera sai de uma TV de tubo e passa por um corredor de telas. Para listar três coisas.
lt-nle-timeline-mute|Linha do tempo com faixa muda|Quatro faixas de edição correm e uma fica reta. Fez quase tudo, menos isso.
lt-download-to-play-pill|Botão baixar vira play|O botão enche e se transforma em play. Para teste grátis ou lançamento.
lt-split-flap-board|Painel de aeroporto|As placas giram pelas datas e terminam num carimbo.
lt-queue-barrier|Fila VIP com cancela|Os parceiros passam e VOCÊ fica preso na cancela.
lt-receipt-stamp|Recibo com carimbo|O recibo sai da impressora e leva um carimbo forte. Para custo escondido.
lt-roller-shutter-reveal|Porta de enrolar|A porta verde-limão sobe e devolve a imagem real.
lt-mint-captions-follow|Pílula clara com botão seguir|Texto por palavra em caixa clara e a barra de seguir clicada no fim.
mg-viewfinder-switch-off|Visor de câmera desligando|A imagem fecha numa linha, como câmera desligada. Gancho sobre gravar ou aparecer.
mg-aperture-cut|Corte pelo diafragma|As lâminas da lente fecham e abrem em 0,9 s.
mg-parcel-field|Campo de caixas acendendo|Caixas acendem do centro para fora com o texto em cima. Para vendas e pedidos.
mg-screens-power-down|Duas telas desligando|Apagam como TV antiga. Para algo que acabou.
mg-content-machine|Máquina: entra conteúdo, sai cliente|Cartões entram e pessoas saem. Para funil e automação.
mg-format-frames|Três molduras e depois juntas|Mostra três opções, uma por vez, e reúne no fim. Coloque clipes reais.
mg-layers-underneath|Camadas levantando|As camadas sobem e mostram o que está por baixo. Use uma vez, na ideia central.
mg-post-to-caption|Texto do post vira legenda|As palavras faladas aparecem exatamente onde a frase diz que aparecem.
mg-who-what-why|Quem, o quê e por quê|Três diagramas brilhantes: público, problema e motivo. Cada um funciona sozinho.
mc-circle-run|26 fotos, um círculo|As fotos trocam rápido e o círculo não sai do lugar. Gancho para tema profundo.
mc-half-and-half|Duas metades do mesmo círculo|Metade de uma foto e metade de outra. O pequeno e o enorme lado a lado.
mc-one-colour|A cor some até confundir|As fotos ficam num dourado só e já não dá para separar uma da outra.
mc-small-to-big|Do floco de neve à galáxia|Fotos em ordem de tamanho real. Um zoom para fora sem zoom.
mc-black-sun-stop|Tudo para no sol negro|A sequência rápida bate no eclipse e o som some por dez quadros.
mc-pupil-pictures|Imagens dentro da pupila|Cenas aparecem no olho e a câmera mergulha. Para a frase final que fala com quem assiste.
pl-parchment-prop-card|Dinheiro no disco verde|O objeto real flutua sobre o disco e a pessoa sai da janela.
pl-offer-letter-counter|Carta de proposta com valor|A janela fecha sobre a carta e o valor aparece dígito por dígito.
pl-step-badge-frame|Etiqueta de passo com janela|Pílula Passo acima da janela, com a cabeça saindo da moldura.
pl-curved-node-connector|Foto, linha curva e contato|A foto vai para o canto e um arco liga ao avatar. A quem perguntar.
pl-money-crown-fan|Coroa de notas|Cédulas giram e formam uma auréola atrás da cabeça.
pl-brain-lightbulb-reveal|Cérebro abre e a lâmpada acende|Cérebro em retícula se divide e a lâmpada liga. Para o estalo.
pl-options-tile-grid|Quatro blocos do disco|Blocos azuis saltam um a um do disco verde. Para quatro opções.
pl-lime-badge-pop|Selo com personagem|O disco abre em 5 quadros com alguém de terno ou dando de ombros.
pl-note-fan-swing|Leque de notas na mão|As cédulas entram, folheiam e abrem em leque. Troque as rúpias por reais.
pl-headline-match-cut|Manchetes em sequência|Recortes de jornal trocam a cada 3 quadros com uma palavra manuscrita.
pl-light-leak-cut|Queima de filme|Luz quente cresce, estoura no branco e cai na cena de apoio.
pl-zoom-blur-step|Zoom borrado para o passo 1|A cena antiga avança com borrão e a nova encaixa.
rl-strike-hook|Título riscado atrás da cabeça|Duas linhas atrás da pessoa e um risco vermelho por cima.
rl-receipt-highlight|Documento grifado e data circulada|Papel sobre a mesa ensolarada com grifo e círculo. Para política e relatório.
rl-odometer-stock-card|Valor girando com gráfico|Dígitos rolam e a linha se desenha ao vivo. Para faturamento.
rl-prompt-blocked-wall|Pedido bate no bloqueio|O texto é digitado, as palavras proibidas acendem e aparece Bloqueado.
rl-split-path-compare|Dois caminhos|Uma linha se divide: um lado é barrado, o outro passa. Dois pesos e duas medidas.
rl-pull-up-ladder|Escada recolhida ao lado do valor|A escada vermelha é desenhada degrau a degrau e puxada.
rl-diagonal-red-wipe|Faixa vermelha diagonal|Passa pela tela e esconde a emenda da fala.
rl-behind-head-price|Preço atrás da cabeça|O valor sobe por trás do cabelo e vira carimbo.
rl-follow-underline|Seguir sublinhado|A palavra gigante fica atrás da cabeça e ganha um sublinhado.
rp-wireframe-tile-resolve|Grade de arame vira imagem|Os blocos se dissolvem na sala real. Também fecha o loop.
rp-render-pass-wipe|Três etapas do render|Costuras laranja revelam arame, argila e resultado final.
rp-3d-benchmark-bars|Barras 3D de comparação|Barra brilhante contra barras foscas, com escala começando em zero.
rp-3d-cost-cubes|Custo em cubos|Pilha de cubos foscos ao lado de um cubo só. Mesma qualidade, custo menor.
rp-3d-page-wave|Onda de páginas 3D|Centenas de folhas sobem e brilham em onda. Para documento longo.
rp-swinging-price-tags|Etiquetas com o mesmo preço|Duas etiquetas caem e balançam atrás de quem fala.
rp-day-night-cycle|Da noite para a manhã|A luz da sala muda e entra a faixa de 7 dias. Trabalha enquanto você dorme.
rp-flat-card-edge-turn|Pedido digitado e cartão girando|Mostra o pedido e o resultado antigo, depois o cartão 3D vira de lado.
rc-comic-cover-hook|Capa de gibi|O tema vira título de revista com o cabelo por cima das letras.
rc-two-panel-rise|Quadro que sobe embaixo|A pessoa continua em cima e um desenho salta embaixo com corações e balão.
rc-speech-balloon|Balão que cresce|O personagem solta a piada enquanto a voz diz a versão séria.
rc-page-pan|Passagem para a próxima página|A câmera corre pela folha impressa com borrão real.
rc-report-cuttings|Trechos recortados do relatório|As palavras exatas chegam em papel com marcador vermelho.
rc-masthead-counter|Número no título da revista|Conta em vermelho atrás do cabelo e para na palavra.
rc-loose-papers|Papéis soltos na frente da lente|Folhas ou pétalas dão profundidade a um desenho plano.
rc-slammed-box|Carimbo vermelho na cena|Pausado, cancelado, esgotado ou aprovado, na palavra exata.
rc-plug-pull-end|Puxou a tomada, fim|A mão tira o plugue, o quadro apaga e aparece FIM.
st-too-much|Coisas caindo até o pânico|Tarefas e mensagens caem em volta do boneco. Troque as seis etiquetas.
st-one-idea|Digita, pensa e acende|O boneco trava, a lâmpada acende e a sala clareia.
st-own-way|Um contra a multidão|O boneco colorido olha em volta e anda para o outro lado.
st-throw-climb|Joga a meta e sobe atrás|Lança a estrela no alto e escala até ela.
st-together|Bate aqui e comemora|Dois se encontram e celebram. Parceria ou final feliz.
st-harder-smarter|Um empurra, outro põe rodas|A mesma caixa do jeito difícil e do jeito esperto.
st-two-talk|Pergunta e resposta em balões|Dois bonecos numa conversa curta. Para objeção.
sg-spotlight-seat|A luz acha a cadeira vazia|Uma vaga ou chance guardada para quem assiste.
sg-days-ticked|Dias viram check dourado|Os blocos viram um após o outro. Para constância.
sg-stones-land|Palavras de pedra caindo|Três dúvidas ou desculpas pesadas que tremem a câmera.
sg-price-tags-turn|Etiquetas que ficam em branco|Três preços viram e somem. Vergonha de falar de preço.
sg-light-covered|Luz que apaga e é coberta|A lâmpada enfraquece e uma redoma fecha por cima.
sg-wall-blocks-shop|Muro na frente da loja|Dúvidas caem e tampam o objetivo iluminado.
sg-word-on-the-wall|Uma palavra dourada no muro|A câmera desce pelo muro de dúvidas e fecha na palavra que importa.
sg-stone-shatters|A pedra quebra e entra luz|Rachaduras correm e o bloco explode. Ponto de virada.
sg-close-the-gap|Dois lados se encontram|Placa de pedra e placa de ouro deslizam até fechar o espaço.
sg-second-seat|Alguém senta ao lado|Uma segunda cadeira entra e a luz se abre. Parceria e mentoria.
sg-price-in-gold|Preço em ouro maciço|O número gira, para com um salto leve e recebe um brilho.
sg-wall-becomes-stairs|O muro vira escada|As pedras voam e se montam em degraus dourados.
sg-light-returns|A luz volta|O filamento pega, a redoma sobe e a confiança retorna.
sg-card-flips-to-yours|O cartão vira: é seu|Última cena e chamada, com a câmera perto da cadeira.
sw-slam-hook|Duas palavras gigantes|Cada uma na largura da tela, cortadas em quatro colunas, e depois uma encolhe.
sw-weight-voice|Palavras engordam ao serem ditas|Cada palavra começa fina e fica pesada na voz.
sw-dot-flood|O ponto final toma a tela|O ponto cai, espera um tempo e inunda o quadro com a próxima cor.
sw-word-cutter|Palavras sobrando caem|A frase longa perde palavras enquanto o contador diminui. Para simplificar.
sw-push-versus|Muro de palavra empurrado|Uma palavra repetida enche a tela e a outra empurra tudo.
sw-ruled-list|Números saindo das linhas|Uma linha é traçada e o número gigante rola para fora dela.
sw-follow-turn|Seguir na altura da tela|A palavra entra, vira de lado e ocupa a tela inteira.
td-text-hook|Gancho de texto com grifo|Lê desde o primeiro quadro e só o marca-texto se move.
td-bait-and-fish|O peixe recusa a isca|Painel alto ao lado da pessoa. Para venda insistente ou truque que não funciona.
td-switches-off|Chaves desligando|Cada condição é apagada na palavra dita.
td-rise-and-fall|Sobe e depois cai|A curva passa atrás da cabeça e despenca até uma etiqueta.
td-edge-voice-bars|Barras de voz na borda|Crescem da direita atrás da pessoa. Para tom e energia.
td-corner-ribbons|Fitas de canto a canto|Linhas finas correm atrás da cabeça com uma palavra em pílula.
td-call-tiles|Vira chamada de vídeo|A tela encolhe para um bloco e outras pessoas entram.
td-side-signals|Sinais que se acalmam|Linhas nervosas nas bordas viram ondas lentas, com barra de respiração.
td-research-cards|Cartões de preparação|Entram atrás do ombro, enchem e recebem check.
td-growing-shop|Duas lojas, uma cresce|Uma delas sobe andar por andar enquanto a outra fica igual.
td-unlock-route|Caminho que abre o cadeado|A linha dá a volta na cabeça e destrava. Uma coisa antes da outra.
td-sound-to-silence|Som vira silêncio|As barras caem do teto até sobrar uma linha.
td-question-replies|Pergunta boa e pergunta ruim|Uma abre a conversa, a outra recebe uma palavra seca.
td-inbox-day|Dia protegido e caixa cheia|Um bloco de foco resiste e depois os e-mails inundam.
td-one-strength|Um ponto se destaca|A forma média estica em um só lado. Foque no que faz bem.
td-fingerprint-close|Digital atrás da pessoa|A sala dá lugar a um fundo quente e a digital se desenha. Para identidade.
td-years-to-stopwatch|Anos viram cronômetro|O mostrador de anos vira contagem regressiva.
td-toggle-reject|Chave que não liga|O cursor clica, a chave resiste e é riscada. Para derrubar mito.
td-pupil-reticle|Mira na pupila|Mira âmbar trava no olho ampliado com régua. Para rastreio visual.
td-pixel-compare|Antes e depois com cursor|O cursor arrasta a divisória entre as duas versões.
td-follow-pill|Pílula de seguir expandindo|Título atrás da pessoa e a pílula abre na frente.
wd-crash-hook|Plano calmo e aceleração|Cena tranquila, duas frases, a imagem acelera e entra a palavra laranja.
wd-orange-word-card|Cartão laranja com tremida|Uma frase curta sozinha na tela laranja, na batida.
wd-tape-rewind|Fita rebobinando|As cores se separam e faixas deslizam. Para voltar ao começo.
wd-one-to-all|De um para todos|A câmera sai de uma pessoa e mostra a sala inteira em meio segundo.
wd-orange-wave|Um fica laranja, todos aprendem|A cena congela e a cor se espalha de um para os outros.
wd-orange-sweep|Faixa laranja pela sala|Sobe de baixo para cima em um segundo, na palavra-chave.
wd-day-to-night|Do dia para a noite|A mesma cena muda para azul em quatro quadros. Trabalho sem parar.
wd-read-the-line|A frase real sendo grifada|O marca-texto segue a voz palavra por palavra.
wd-grid-to-one|400 pontos viram um|A grade se dobra em um ponto só. Muitos alimentando um.
wd-nine-of-ten|Nove pratos e um laranja|Uma proporção em objetos reais. Troque o prato por algo redondo.
wd-search-then-drop|Procura e não acha|A lupa corre a página, não encontra e o papel cai. O que não foi dito.
wd-in-their-words|Nas palavras da pessoa|Cartão com o trecho real de alguém falando.
wd-teacher-tick|Círculo e check à mão|Nota ou aprovação desenhada no papel em menos de um segundo.
wb-title-question|Pergunta escrita no quadro|O desenho já está lá e a mão escreve a pergunta por cima.
wb-cross-out|Palavra errada riscada|A mão risca o mito e escreve o certo.
wb-this-or-that|Dois desenhos, um circulado|Duas opções lado a lado e a escolhida ganha um círculo.
wb-bars-grow|Barras desenhadas à mão|Uma por vez com o número. A última leva cor e seta.
wb-checklist|Três itens com check|Pontos curtos marcados um a um no quadro.
wb-in-out|Entra uma coisa, sai outra|Desenho, seta e resultado. Explica um processo numa imagem.
wb-mood-turn|Preocupado e depois feliz|A solução desliza para a cena e a pessoa comemora.
wb-erase-rewrite|Apaga e reescreve|O apagador limpa o quadro e a nova frase entra.
wb-find-the-line|A linha que importa|Um trecho do documento é grifado e recebe nome.
cap-amber-skewed-glow|Inclinada com brilho âmbar|Texto branco e a palavra forte inclinada, em âmbar brilhante.
cap-chat-bubble|Balão que cresce com a fala|Dois balões sobre a pessoa, com pontinhos de digitação. Cada um alarga na voz.
cap-cobalt-gradient-rise|Frase azul em degradê|Maiúsculas sobem em linha reta e param secas, com uma frase em azul.
cap-cobalt-letter-trail|Rastro de letras|Letras crescem uma a uma e a palavra principal sobe em azul. Três linhas.
cap-cobalt-slide-stack|Pilha branca deslizando|Versão discreta: palavras pequenas entram da esquerda e as grandes sobem.
cap-crimson-letter-blur|Pilha com letras desfocadas|Linha fina, palavra enorme e linha fina, bem próximas e desencontradas.
cap-crimson-word-box|Palavra em caixa vermelha|Uma palavra por vez dentro da caixa, com troca seca.
cap-documentary-two-font|Duas fontes de documentário|Palavras de apoio em serifa itálica e as fortes em fonte grossa.
cap-echo-trail-box|Caixa rosa com cópias|A palavra chega deixando seis cópias em degrau, que se recolhem.
cap-ember-marker-word|Palavra de marcador laranja|Texto fino e só uma palavra escrita com marcador.
cap-footage-letters|Vídeo dentro das letras|Letras gigantes recortadas mostram a imagem e a câmera entra por uma delas.
cap-launch-gold-hero|Palavra dourada|Pequeno, grande, pequeno, com a palavra do meio em dourado metálico.
cap-lime-mint-pill|Cartão claro por palavra|As próximas palavras esperam apagadas e a falada salta. Destaque em verde-limão.
cap-marigold-mixed-lockup|Três letras misturadas|Linha pequena, palavra condensada enorme e manuscrita amarela brilhando.
cap-mirror-reflection|Palavra com reflexo|A palavra forte sobe de uma superfície e aparece espelhada embaixo.
cap-outline-fill|Contorno que enche de cor|A frase inteira espera em contorno e enche conforme é dita.
cap-paper-cutout|Papel recortado|Letras irregulares sobre papel preto que cresce, com tremida de stop motion.
cap-parchment-difference-script|Manuscrita sobreposta|Linhas grossas cruzando uma palavra manuscrita gigante, com cores invertidas.
cap-quiet-serif-line|Serifa discreta|Uma linha itálica branca e quente, palavra por palavra, sem pular de lugar.
cap-red-eye-bone-gold|Creme e dourado à esquerda|Duas linhas pesadas presas no canto inferior esquerdo.
cap-redline-dual-mode|Dois modos com vermelho|Branca com sombra sobre a pessoa e em faixa preta sobre documento.
cap-render-pass-accent-word|Poppins com palavra laranja|Creme, sem caixa, com a palavra-chave em laranja.
cap-romance-ink-strip|Faixa de tinta|Texto creme sobre uma faixa preta que cresce com a fala.
cap-scribble-circle|Círculo à mão|Palavra em serifa itálica circulada com caneta amarela.
cap-selection-box|Seleção com cursor|Moldura azul de editor seleciona a frase e o cursor estica o texto.
cap-sliced-word|Palavra cortada ao meio|As metades se abrem, mostram uma segunda linha e fecham.
cap-spaced-word-grid|Palavras espalhadas em grade|Cinco linhas arejadas e a palavra mais nova fica mais clara.
cap-taped-labels|Etiquetas rasgadas|Faixas pretas e vermelhas de papel, cada uma num ângulo.
cap-teal-cream-amber-pills|Pílulas petróleo e âmbar|Frases em pílula escura e a palavra-chave numa pílula em degradê.
cap-tracking-expanding-pill|Pílula que se expande|Cartão branco cresce por palavra com barra âmbar no destaque.
cap-word-wheel|Roda de palavras|As palavras giram numa roda e a falada para na seta laranja.
theme-style-amber-studio|Amber Studio|Fundo quase preto com luz âmbar, vidro escuro e texto inclinado que brilha.
theme-style-blueprint|Planta técnica|Um grande desenho azul. Linhas brancas se desenham, peças se abrem em camadas e um lápis amarelo aponta.
theme-style-cartoon|Cartum de traço grosso|Gente de rosto grande e braço mole em papel creme, com boca sincronizada.
theme-style-chromatic-contrast|Contraste cromático|Alterna preto puro e estúdio branco, com letra grossa e leve separação de cor.
theme-style-cobalt-grid|Grade cobalto|Pessoa em tom quente contra papel quadriculado e azul-marinho.
theme-style-crimson-gaze|Olhar carmim|Couro preto, letra vermelha brilhando, interrogações e olhos que cercam a tela.
theme-style-crimson-noir|Noir carmim|Sala escura, texto branco que entra do vermelho, palavras atrás da cabeça e cortes para sala branca.
theme-style-editorial-grid|Grade editorial|Começa cru e vira carvão com grade, chão 3D e letras em branco e limão.
theme-style-ember-coin|Moeda laranja|Uma moeda rola pelo vídeo inteiro e causa cada acontecimento.
theme-style-launch-editorial|Lançamento editorial|Fala em luz quente com texto atrás da pessoa e depois tela clara de prova.
theme-style-lime-tv|TV limão|Começa natural e inunda num mundo verde-limão de transmissão em retícula.
theme-style-mannequin-3d|Manequim 3D|Corpo cinza sem rosto em estúdio escuro, com o músculo trabalhado brilhando.
theme-style-marble-grid|Estátuas de mármore|Estátuas gregas fazendo coisas modernas sobre quadro preto quadriculado.
theme-style-marigold|Amarelo calêndula|Pessoa em cor natural, três fontes misturadas e uma palavra amarela brilhando.
theme-style-match-cut|Corte por forma|Dezenas de fotos reais com o círculo sempre no mesmo lugar.
theme-style-parchment-lime|Pergaminho e limão|Objetos recortados num disco limão sobre papel antigo.
theme-style-redline|Linha vermelha|Fala natural, mesa de pedra ao sol, documentos reais e um traço vermelho de editor.
theme-style-render-pass|Etapas de render|Arame, argila e resultado final passando pela tela, com 3D e laranja.
theme-style-romance-comic|Gibi romântico|Quadrinho dos anos 60 em petróleo, creme, preto e um vermelho.
theme-style-stickman|Boneco palito|Bonecos em código encenam a ideia. Cinco visuais, do estúdio preto ao papel.
theme-style-stone-gold|Pedra e ouro|Cada ideia vira um objeto 3D num palco escuro: dúvida é pedra, solução é ouro.
theme-style-swiss-type|Tipografia suíça|Só letra: três fundos lisos, uma fonte e palavras na largura da tela.
theme-style-teal-dusk|Entardecer petróleo|Vídeo em cor real com gráficos em petróleo e âmbar entrando por vários lados.
theme-style-tracking-desk|Mesa de corte|Base de corte azul com janelas brancas, cursor e um só destaque âmbar.
theme-style-warm-documentary|Documentário quente|Imagens reais em cor de filme, cortes na batida e texto pequeno.
theme-style-whiteboard|Quadro branco|Uma mão escreve e desenha enquanto a voz explica.
bg-dusk-skyline|Cidade ao entardecer|Céu petróleo ilustrado, sol âmbar, nuvens lentas e prédios com poucas luzes.
bg-editorial-warm-grid|Sala quente com grade|Carvão com névoa âmbar, grade na parede e chão que avança.
bg-ember-sunlit-grid|Vermelho ensolarado com grade|Superfície vermelha com faixas de luz diagonais e grade fina.
bg-halftone-sunburst|Raios em retícula|Papel de gibi petróleo com pontos em movimento e raios de sol.
bg-lime-signal-halftone|Retícula limão pulsando|Pontos concêntricos sobre degradê limão. Tem modo escuro.
bg-navy-cutting-mat|Base de corte azul|Grade, régua e marcas de ângulo sobre azul-marinho.
bg-obsidian-mosaic|Mosaico preto|Peças arredondadas foscas com emendas pretas.
bg-redline-sunlit-desk|Mesa de pedra ao sol|Superfície clara com sombras de folhas balançando.
bg-studio-radial-vignette|Estúdio branco com vinheta|Centro claro e cantos em cinza, com leve grão.
bg-studio-vignette-spotlight|Holofote fora do centro|Do branco suave ao carvão nos cantos.
asset-cartoon-pointing|Amigo apontando animado|Para anúncio, produto, número ou etiqueta.
asset-cartoon-shrugging|Amigo dando de ombros|Ninguém sabe, desculpa ou piada.
asset-cartoon-smug|Amigo convencido|Mãos na cintura. Orgulho ou excesso de confiança.
asset-cartoon-laughing|Amigo chorando de rir|Reação a piada ou opinião ruim.
asset-cartoon-asking|Amigo perguntando|Dúvida de quem assiste ou objeção de cliente.
asset-cartoon-scolding|Amigo dando bronca|Aviso, erro comum ou momento de chefe.
asset-cartoon-arms-folded|Amigo de braços cruzados|Dúvida, espera ou cliente insatisfeito.
asset-cartoon-shocked|Amigo chocado|Notícia ruim, preço surpreendente ou susto.
asset-cartoon-cheering|Amigo comemorando|Vitória, lançamento ou tarefa pronta.
asset-cartoon-thinking|Amigo pensando|Escolha ou pergunta para quem assiste.
asset-cartoon-on-phone|Amigo olhando o celular|Coloque um celular ou objeto pequeno na mão levantada.
asset-cartoon-defeated|Amigo exausto|Trabalho demais, desistência ou a dor antes da solução.
asset-eye|Olho de íris laranja|Recorte em retícula. Vigilância, atenção ou olhar de perto.
asset-hand-point|Mão apontando|Recorte em retícula para tocar um botão ou destacar algo.
asset-hands-typing|Mãos digitando|Entram pela borda de baixo. Para pedido, código ou escrita.
asset-planet|Planeta com anel|Recorte em laranja e creme. Escala, alcance e espaço.
sfx-bling|Brilho|
sfx-camera-flash|Flash de câmera|
sfx-chime-up|Sininho subindo|
sfx-count-ticks|Contagem de tiques|
sfx-ding|Ding|
sfx-fade-out|Saída suave|
sfx-glass-tap|Toque no vidro|
sfx-glitch-long|Glitch longo|
sfx-glitch|Glitch curto|
sfx-hit|Impacto|
sfx-ka-ching|Caixa registradora|
sfx-marker|Marca-texto|
sfx-mouse-click|Clique de mouse|
sfx-nope|Negativo|
sfx-paper-flick|Papel rápido|
sfx-paper-slide|Papel deslizando|
sfx-pop-up|Pop subindo|
sfx-pop|Pop|
sfx-record-scratch|Arranhão de disco|
sfx-reverse-cymbal|Prato invertido|
sfx-reverse-swell|Subida invertida|
sfx-rewind|Rebobinar|
sfx-riser-long|Subida longa|
sfx-riser|Subida|
sfx-shutter|Obturador|
sfx-sparkle|Cintilar|
sfx-stone-hit|Batida de pedra|
sfx-stone-scrape|Pedra arrastando|
sfx-stone-shatter|Pedra quebrando|
sfx-success|Sucesso|
sfx-swipe|Deslizar|
sfx-swoosh-in|Passagem entrando|
sfx-tape-rip|Fita rasgando|
sfx-tape-stop|Fita parando|
sfx-tick|Tique|
sfx-typing|Digitação|
sfx-whoosh-big|Passagem grande|
sfx-whoosh-double|Passagem dupla|
sfx-whoosh-fast|Passagem rápida|
sfx-whoosh-hit|Passagem com impacto|
sfx-whoosh-out|Passagem saindo|
sfx-whoosh|Passagem|
sfx-zoom-in|Zoom entrando|
mus-afro-house-rhythm|Ritmo afro house|
mus-afro-pop-plucks|Afro pop leve com cordas|
mus-bouncy-electro-pop|Electro pop saltitante|
mus-brass-808-cinematic|Metais e 808 de cinema|
mus-chillhop-bed|Base chillhop|
mus-dark-electro-fashion|Electro sombrio de moda|
mus-dark-pop-trailer|Trailer pop sombrio|
mus-dark-synthwave|Synthwave sombrio|
mus-dark-trailer-strings|Cordas de trailer|
mus-deep-space-drone|Som contínuo de espaço profundo|
mus-detective-investigation|Investigação de detetive|
mus-detective-mystery-groove|Mistério com balanço|
mus-detective-noir|Detetive noir|
mus-electro-funk-bounce|Electro funk animado|
mus-electro-house-drop|Electro house com queda|
mus-founder-story-bed|História de fundador, com virada de batida|
mus-french-touch-electro-funk|Electro funk francês|
mus-funk-pop-slap-bass|Funk pop com baixo slap|
mus-future-house-pulse|Pulso future house|
mus-halftime-hype-808|Batida lenta e forte com 808|
mus-hard-trap-beat|Trap pesado|
mus-heist-groove|Clima de assalto, baixo e estalos|
mus-hype-beat|Batida empolgante|
mus-hype-hop-piano|Hip hop com palmas e piano picado|
mus-jazzhop-lofi|Jazzhop lo-fi|
mus-kitchen-groove|Balanço de cozinha, pratos e baixo|
mus-launch-pulse|Pulso de lançamento|
mus-liquid-dnb-drive|Drum and bass líquido|
mus-machine-pulse|Pulso de máquina, eletrônico escuro|
mus-midnight-dark-beat|Batida da meia-noite|
mus-minimal-focused-pulse|Pulso mínimo de foco|
mus-neo-soul-groove|Neo soul|
mus-news-pulse|Pulso de notícia|
mus-nightdrive-trap|Trap de estrada à noite|
mus-phonk-drive|Phonk|
mus-sky-pulse|Pulso aberto|
mus-soft-confident-groove|Balanço calmo e confiante|
mus-steady-pulse|Pulso constante|
mus-studio-groove|Balanço de estúdio|
mus-sunset-synth|Sintetizador de pôr do sol|
mus-triumphant-strings-horns|Cordas e metais triunfantes|
mus-upbeat-brass-house|House animado com metais|
mus-upbeat-pop-drive|Pop animado|
mus-warm-light-guitar-beat|Batida leve com guitarra abafada|
mus-warm-nu-disco-house|Nu disco quente|
skill-stickman|Filme de boneco palito|Bonecos andam, pensam, conversam e comemoram sobre qualquer tema, com trilha e sons no tempo.
skill-whiteboard|Quadro branco desenhado|Uma mão escreve e desenha o tema no quadro enquanto a voz explica.
skill-mannequin-3d|Manequim 3D|Manequim sem rosto faz exercício ou alongamento com os músculos brilhando.
skill-stop-motion-explainer|Explicativo em stop motion|Reel vertical com cara de papel, uma cena por frase da narração.
skill-omni-flow|Google Flow pelo terminal|Gera clipes e imagens no Google Flow e mostra o custo em créditos antes de enviar.
skill-codex-image|Imagem pelo ChatGPT|Gera imagens com o login do ChatGPT: cenas de apoio, personagem repetido e recortes transparentes.
skill-gemini-tts|Narração pelo Gemini|Transforma roteiro em voz, com um ou mais falantes e o tom descrito em palavras.
"""

RED = """sunflower|Girassol
wild-sunflower|Girassol silvestre
orange-gazania|Gazânia laranja
pale-gazania|Gazânia clara
yellow-water-lily|Ninfeia amarela
daisy|Margarida branca
queen-annes-lace|Cenoura-brava em flor
passion-flower|Flor de maracujá
dandelion|Dente-de-leão
agave-burst|Agave visto de cima
sea-anemone|Anêmona-do-mar
mushroom-coral|Coral cogumelo
purple-sea-urchin|Ouriço-do-mar roxo
red-sea-urchin|Ouriço-do-mar vermelho
urchin-on-stones|Ouriço sobre pedras
turkey-tail-fungus|Fungo cauda-de-peru
ringed-fungus|Fungo com anéis
snowflake-in-disc|Floco de neve em disco escuro
snowflake-plates|Floco de neve de seis placas
snowflake-star|Floco de neve em estrela
snowflake-ferns|Floco de neve ramificado
gold-firework|Fogo de artifício dourado
red-firework|Fogo de artifício vermelho
iris-green-gold|Íris verde e dourada
iris-grey-blue|Íris azul acinzentada
iris-blue|Íris azul
iris-hazel|Íris cor de mel
iris-brown|Íris castanha
tower-clock|Relógio de torre por dentro
gold-clock|Relógio dourado de mesa
small-clock|Relógio pequeno esmaltado
stained-glass-rose|Rosácea de vitral
stone-rose-window|Rosácea de pedra
brick-rose-window|Rosácea de tijolo
painted-dome|Cúpula pintada
coffered-dome|Cúpula com caixotões
gold-dome|Cúpula dourada
glass-skylight|Claraboia de vidro
spiral-stairs|Escada em espiral
ferris-wheel|Roda-gigante
enamel-plate|Prato azul esmaltado
mandala|Mandala pintada
dragon-mirror|Espelho de bronze vazado
lotus-mirror|Espelho de bronze com lótus
silver-mirror|Espelho de bronze escuro
metal-rosette|Roseta de metal
city-lights-gold|Milão à noite vista do espaço
city-lights-star|Moscou à noite vista do espaço
city-lights-river|Quebec à noite vista do espaço
city-lights-yellow|Cidade amarela à noite
city-lights-white|Almaty à noite vista do espaço
crater-lake|Lago redondo visto do espaço
coral-atoll|Atol de coral visto do espaço
meteor-crater|Cratera de meteoro
hurricane|Furacão visto do espaço
full-moon|Lua cheia
earth-americas|Terra, Américas
earth-africa|Terra, África
sun-gold|Sol dourado
sun-bronze|Sol bronze
sun-dark-patch|Sol com mancha escura
sun-teal|Sol verde-azulado
sun-blue|Sol azul
total-eclipse|Eclipse solar total
ring-nebula|Nebulosa do Anel
helix-nebula-teal|Nebulosa da Hélice, verde-azulada
helix-nebula-pale|Nebulosa da Hélice, clara
helix-nebula-gold|Nebulosa da Hélice, dourada
hourglass-nebula|Nebulosa da Ampulheta
supernova-pale|Resto de supernova, claro
supernova-violet|Resto de supernova, violeta
galaxy-pinwheel|Galáxia do Cata-vento
galaxy-pinwheel-glow|Galáxia do Cata-vento brilhante
galaxy-barred|Galáxia espiral barrada
galaxy-pair|Duas galáxias se tocando
galaxy-whirlpool-violet|Galáxia do Redemoinho, violeta
galaxy-whirlpool-core|Galáxia do Redemoinho de perto
galaxy-whirlpool-red|Galáxia do Redemoinho, poeira vermelha
galaxy-tilted-pink|Galáxia inclinada rosa
galaxy-tilted-white|Galáxia inclinada branca
galaxy-pale-spiral|Galáxia espiral clara
galaxy-soft-spiral|Galáxia espiral suave
cartwheel-galaxy|Galáxia da Roda de Carroça
black-hole|Buraco negro (simulação)"""
