"""Textos do AcervO_ (nome | descrição | quando usar). Edite aqui e rode tools/acervo_sync.py."""

CATS = [  # id, nome, descrição
 ("novidades","Novidades","O que mudou com o Opus 5.6 e os fluxos novos que valem testar primeiro."),
 ("aivl","AI Video Library","A biblioteca inteira do Aaryan, de uso livre: animações, letreiros, estilos, fundos, recortes, sons, trilhas e skills. As peças também aparecem na categoria de cada tipo."),
 ("estilos","Estilos de vídeo","Visuais completos feitos só com código. Escolha um e o vídeo inteiro segue essa cara."),
 ("motores","Motores próprios","Os scripts que já usamos nos perfis: notícias, pontilhismo, vidro, quadrinho, cortes."),
 ("lettering","Lettering","Texto de destaque para gancho, palavra-chave e chamada. Não é legenda da fala."),
 ("legendas","Legendas da fala","Pack oficial de legenda sincronizada por palavra. Sempre sai daqui."),
 ("titulos","Títulos e tarjas","Títulos animados, lower thirds e chamadas dos packs comprados."),
 ("motion","Motion pronto","Setas, contadores, botões, molduras e marcações com fundo transparente."),
 ("transicoes","Transições","Passagens de cena: corte com luz, papel, filme queimado, glitch, formas."),
 ("efeitos","Efeitos e VFX","Fogo, fumaça, energia, lente, grão e sobreposições para dar impacto."),
 ("graficos","Materiais gráficos","Fundos, ícones, texturas, formas, telas de celular e modelos de projeto."),
 ("sons","Sons e trilhas","Biblioteca de efeitos sonoros e trilhas organizada por clima."),
 ("referencias","Referências","Vídeos salvos para estudar a técnica. Nunca copiar o visual nem repostar."),
 ("personagens","Personagens","Fichas de quem aparece nos vídeos, para manter o rosto igual em toda cena."),
 ("skills","Skills","Métodos que o Claude já sabe seguir. Basta citar o nome no pedido."),
 ("plugins","Plugins","Pacotes instalados no Claude com várias skills juntas."),
 ("ferramentas","Ferramentas e GitHub","Repositórios e programas gratuitos de vídeo, áudio, 3D e motion."),
]

GRUPO_LEMO = {"Hand-drawn & Painting":"Desenho e pintura","Graphic & Type":"Gráfico e tipografia","Print & Printmaking":"Impressos e gravura",
 "Materials & 3D":"Materiais e 3D","Information & Keynote":"Informação e apresentação","Evidence Films":"Prova e investigação",
 "Edit & Documentary":"Documentário e notícia","Cartoon & Anime":"Desenho animado","Games":"Jogos","Cinema & Eras":"Cinema de época","East Asian Traditions":"Tradições asiáticas"}

LEMO = """
archive-lighttable|Mesa de luz de arquivo|Fotos e documentos antigos espalhados sobre uma mesa iluminada por baixo, com a câmera passeando entre eles.|história de marca, arquivo, museu
art-deco|Art déco|Geometria dourada, simetria e letras de cartaz dos anos 20.|luxo, convite, evento
ascii-crt|Terminal antigo|Tudo desenhado com letras num monitor de tubo verde, com linhas e brilho.|programação, tecnologia, ficção
backrooms|Corredor infinito|Imagem de câmera caseira em lugares vazios e estranhos, com clima de suspense.|terror, mistério, teaser de jogo
blueprint|Planta técnica|Traço branco em papel azul de engenharia, com medidas e cotas.|explicar produto, engenharia
brick-toy|Blocos de montar|Cenas montadas peça por peça como brinquedo de encaixar.|infantil, montagem de produto
briefing-board|Quadro de engenharia|Mesa de reunião técnica com esquemas, notas e comparações lado a lado.|comparar opções, briefing
caption-news|Notícia com legenda grande|Recortes de notícia com texto grande guiando a leitura.|notícia para redes, dados rápidos
cel-anime-80s|Anime anos 80|Desenho em acetato com brilho, grão e cores de anime antigo.|clipe, trailer de jogo, nostalgia
chalkboard|Lousa e giz|Desenho a giz surgindo no quadro negro, com pó e apagador.|aula, mito ou verdade
circuit-board|Placa de circuito|A câmera percorre trilhas de uma placa eletrônica que acendem com a história.|energia, aparelhos, cadeia de produção
city-symphony|Cidade em time-lapse|Cidade acelerada no ritmo da música, com luzes virando rastro.|abertura, montagem musical
countdown|Contagem em tela dividida|Várias telas ao vivo com relógio correndo até o momento final.|lançamento, contagem, evento
crayon-book|Livro de giz de cera|Desenho infantil com textura de giz de cera e papel.|história infantil, aprendizado
dark-keynote|Apresentação escura|Palco preto, luz no produto e frases curtas, no clima de lançamento de tecnologia.|lançamento, software, apresentação
data-physical|Dados viram objetos|Números representados por objetos reais empilhados e medidos.|relatório, investimento, energia
dataviz|História com dados|Gráficos que se transformam um no outro e contam a história.|jornalismo de dados, relatório
desktop-flythrough|Voo pela área de trabalho|A câmera voa entre janelas e pastas em 3D.|explicar aplicativo, fluxo de trabalho
engraving|Gravura em cobre|Traço fino de nota de dinheiro e livro antigo.|ciência, tradição de marca
game-show|Programa de auditório|Cores chapadas, placar e perguntas como num programa de TV.|retrospectiva, variedades
glass-product|Produto em vidro|Render de vidro com reflexos e luz de estúdio.|lançamento, beleza, tecnologia
halftone-dossier|Dossiê em retícula|Fotos com pontos de impressão, carimbos e anotações de investigação.|humor, pets, redes
hd-2d|2D com luz de cinema|Personagens em pixel dentro de um cenário 3D iluminado.|trailer de jogo, fantasia
hologram-hud|Holograma futurista|Interface azul flutuando com medições e varredura.|ficha técnica, lançamento, feira
impasto|Óleo com relevo|Pinceladas grossas de tinta que se mexem com a cena.|clipe, arte, anúncio emocional
ink-wash|Tinta oriental|Nanquim diluído em papel, com vazio e poucos traços.|poesia, cultura
iso-infographic|Infográfico isométrico|Pequenas cenas em ângulo de maquete explicando um processo.|processo, cadeia, relatório anual
isometric-picture-book|Livro isométrico|Mundo ilustrado em ângulo de maquete com gente vivendo a regra explicada.|regras do dia a dia, comparação
kino-montage|Montagem construtivista|Colagem vermelha e preta com diagonais e cortes fortes.|história de indústria, marcos
lidar-survey|Nuvem de pontos|O lugar aparece como milhões de pontos escaneados.|patrimônio, ambiente, terreno
living-screencast|Gravação de tela viva|A tela gravada ganha profundidade, foco e movimento.|tutorial, recurso novo
lowpoly-island|Ilha low-poly|Ilhotas 3D simples e coloridas girando devagar.|trailer, conteúdo calmo
memphis-diorama|Maquete anos 80|Formas coloridas e estampas geométricas em miniatura.|topo de site, loop
microgame|Minijogos em sequência|Jogos de poucos segundos, um atrás do outro, com comando na tela.|redes, apresentação rápida
microscope|História no microscópio|A narrativa acontece na lâmina do microscópio.|saúde, cosmético, ciência
midcentury-toon|Desenho anos 50|Formas simples, cores secas e humor de manual ilustrado.|como fazer, ajuda
news-package|Telejornal|Vinheta, tarja, mapa e painel como num jornal de TV.|resumo de notícias, mercado
newsreel|Cinejornal anos 20|Preto e branco tremido com cartelas de texto.|história, aniversário
one-line|Uma linha só|Um traço contínuo desenha a história inteira sem levantar a caneta.|história de marca, minimalista
paper-lantern|Caixa de luz de papel|Camadas de papel recortado com luz quente atrás.|viagem, despedida
paper-popup|Livro pop-up|Páginas que abrem e levantam cenários de papel.|infantil, história
papercut-red|Recorte vermelho|Papel vermelho recortado em padrões delicados.|festa, conto popular
pictogram-motion|Pictogramas|Bonecos e placas de sinalização contam a história.|serviço público, evento, explicação
pixel-rpg|RPG 16 bits|Mapa, caixa de diálogo e batalha de videogame antigo.|recapitulação, nostalgia, games
printed-long-take|Plano longo impresso|Uma viagem sem corte dentro de uma ilustração impressa.|jornada, paisagem
risograph|Risografia|Duas ou três tintas desalinhadas com grão de papel.|marca jovem, zine
rubber-hose|Desenho anos 30|Braços de borracha, luva branca e preto e branco dançante.|comida, anúncio retrô
satellite-briefing|Briefing de satélite|Imagem de satélite com alvos, coordenadas e aproximação.|geografia, clima, notícia
scifi-toon|Desenho de ficção|Humor adulto espacial com contorno grosso.|comédia, tecnologia
shadow-puppet|Teatro de sombras|Silhuetas articuladas contra uma luz quente.|lenda, festa
silent-film|Cinema mudo|Preto e branco, íris fechando e cartelas de fala.|comédia, retrô
silkscreen-poster|Pôster de viagem|Cartaz em serigrafia com poucas cores e camadas.|turismo, evento
spy-titles|Abertura de espião|Silhuetas, círculos e letras no clima de filme dos anos 60.|abertura, trailer
stained-glass|Vitral|Vidro colorido com chumbo e luz atravessando.|fé, tradição, datas
swiss-motion|Design suíço|Grade, letra grande e movimento seco.|identidade, evento, ensino
teardown|Produto desmontado|O objeto se abre em camadas e cada peça é explicada.|página de produto, ficha técnica
telestrator|Análise esportiva|Riscos, setas e círculos sobre o lance, como na TV.|análise de jogo, resumo de partida
tilt-shift|Miniatura real|Cidade parecendo maquete, com foco estreito.|imóvel, cidade, transporte
transit-map|Mapa de metrô|A história avança por linhas e estações.|crescimento, rede, transporte
ukiyoe|Gravura japonesa|Ondas, contornos finos e cores de xilogravura.|viagem, poesia
urban-sketch|Caderno de viagem|Caneta e aquarela rápida, como desenho de rua.|cidade, arquitetura
visual-investigation|Investigação visual|Mapa, vídeo e linha do tempo reconstroem o que aconteceu.|checagem, reconstrução
watercolor|Aquarela|Manchas de água e pigmento que se espalham no papel.|natureza, viagem, ciência
white-model|Projeção em maquete branca|Maquete branca recebe luz e dados projetados.|urbanismo, exposição
whiteboard|Quadro branco|Mão desenhando a explicação com canetão.|aula, explicação
woodcut|Xilogravura|Corte de madeira em preto forte, perto do cordel.|conto popular, livro, artesanal
"""

DEZ = [("e1","Pixel art","Blocos grandes e paleta curta de videogame."),("e2","Lousa e giz","Giz sobre quadro escuro, traço tremido."),("e3","Traço neon","Contornos de luz sobre fundo preto."),
 ("e4","3D de videogame antigo","Polígonos simples e textura borrada."),("e5","Quadrinhos","Contorno preto, retícula e balão."),("e6","Vetor flat","Formas limpas e cores chapadas."),
 ("e7","Linha pontilhada","Pontos que formam e desfazem a figura."),("e8","CGI de cinema","Luz realista e profundidade de filme."),("e9","Blocos de montar","Tudo feito de pecinhas."),("e10","3D de massinha","Textura de dedo e movimento quadro a quadro.")]

LETTERING = {  # slug: (nome, descrição, quando)
 "vermelho":("Vermelho com brilho","Palavra-chave vermelha com glow. É o padrão viral.","gancho forte, alerta, dinheiro"),
 "vermelho_pisca":("Vermelho piscando","O mesmo vermelho, com falha de luz na entrada.","tensão, revelação"),
 "roxo":("Roxo piscando","Roxo com falha de luz.","tecnologia, noite, música"),
 "magenta":("Magenta condensado","Letra alta e estreita em magenta.","beleza, festa"),
 "lilas":("Lilás","Lilás claro e suave.","rotina, delicado"),
 "amarelo":("Amarelo de corte","Amarelo condensado no jeito dos cortes de podcast.","corte, humor, futebol"),
 "vermelho_forte":("Vermelho com sombra forte","Vermelho com sombra escura, legível em fundo claro.","cena clara, produto"),
 "amarelo_glow":("Amarelo com brilho","Amarelo com luz em volta.","destaque de número"),
 "serif_dourado":("Serifa dourada","Letra elegante em dourado.","luxo, reflexão, fé"),
 "serif_verde":("Serifa verde","Serifa clássica com parte cursiva em verde.","dinheiro antigo, natureza"),
 "serif_lilas":("Serifa lilás","Serifa leve em lilás.","poesia, beleza"),
 "gradiente":("Gradiente em movimento","As cores correm por dentro da palavra.","inteligência artificial, novidade"),
 "branco_bold":("Branco gigante","Branco extra pesado que ocupa a tela.","frase curta de impacto"),
 "apple":("Linha limpa","Uma linha branca, palavra por palavra, sem cor.","produto, calma, emoção"),
 "ciano":("Ciano limpo","Ciano com brilho leve em uma linha.","tecnologia, tutorial"),
 "maquina":("Máquina de escrever","Letra por letra, como digitação.","história, mistério, comando"),
}

LEGENDAS_NOME = {"mrbeast":"Contorno grosso amarelo","uma":"Uma palavra","negativo":"Cor negativa","trio":"Trio com contorno","suave":"Suave com cursiva","enseada":"Palavra que cresce","brasa":"Brasa","fantasma":"Fantasma",
 "sublinha":"Sublinhada","serifa":"Serifada","tarja":"Tarja branca","baixa":"Minúscula grande","letra":"Letra de música","letra_amarela":"Letra de música amarela","pochete":"Amarelo e roxo","ref830":"Maiúscula que surge",
 "ad838":"Contorno com amarelo","ref834":"Grande sem motion","ref687":"Minúscula com sombra forte","ref826":"Minúscula pequena","ref813":"Novela em duas linhas","ref841":"Azul claro na fala","ref840":"Pequena no meio",
 "ref827":"Uma minúscula com contorno","ad644":"Pula na fala","ref840b":"Itálico amarelo","ad868":"Uma maiúscula com pulo"}

MOTION = {
 "seta-reta":("Seta reta","Seta que se desenha apontando.","mostrar um ponto da tela"),"seta-curva":("Seta curva","Seta à mão com curva.","ligar duas ideias"),
 "seta-quicando":("Seta quicando","Seta que pula no lugar.","chamar para o botão ou link"),"circulo-mao":("Círculo à mão","Círculo rabiscado em volta de algo.","marcar detalhe em print"),
 "sublinhado-mao":("Sublinhado à mão","Risco rápido embaixo do texto.","reforçar uma palavra"),"marca-texto":("Marca-texto","Faixa de caneta que passa por trás da palavra.","destacar trecho de notícia"),
 "contador":("Contador","Número que sobe até o valor.","resultado, preço, seguidores"),"barra-progresso":("Barra de progresso","Barra que enche.","etapas, retenção, espera"),
 "anel-progresso":("Anel de progresso","Círculo que completa com porcentagem.","meta, porcentagem"),"botao-seguir":("Botão seguir","Botão que é clicado e muda de estado.","chamada para seguir"),
 "botao-link-na-bio":("Link na bio","Botão animado de link na bio.","chamada para o link"),"notificacao":("Notificação","Aviso de celular que desce na tela.","venda, mensagem, prova"),
 "cursor-clique":("Cursor clicando","Seta do mouse que anda e clica.","tutorial, mostrar botão"),"check":("Certo","Marca de confirmação animada.","acertos, lista"),
 "x":("Errado","X animado.","erros, antes e depois"),"curtida":("Curtida","Coração que estoura.","reação, prova social"),"busca-digitando":("Busca digitando","Caixa de busca com texto sendo escrito.","pergunta no gancho"),
 "balao-fala":("Balão de fala","Balão de conversa que surge.","diálogo, comentário"),"selo":("Selo","Selo redondo que carimba.","garantia, oferta"),"onda-audio":("Onda de áudio","Barras que reagem como voz.","podcast, áudio, narração"),
 "contagem-321":("Contagem 3, 2, 1","Contagem regressiva em tela.","abertura, desafio"),"lista-topicos":("Lista em tópicos","Itens que entram um por um.","passo a passo"),
 "lower-third-1":("Tarja de nome 1","Nome e função em entrada limpa.","apresentar pessoa"),"lower-third-2":("Tarja de nome 2","Variação com barra lateral.","entrevista"),"lower-third-3":("Tarja de nome 3","Variação compacta.","corte de podcast"),
 "card-titulo":("Card de título","Cartela cheia com título.","abrir capítulo"),"tarja-noticia":("Tarja de notícia","Faixa de última hora.","notícia, sátira"),
 "transicao-wipe":("Passagem lateral","Faixa que cobre e revela a cena.","troca de assunto"),"transicao-flash":("Flash","Clarão curto entre cenas.","batida da música"),"transicao-glitch":("Falha digital","Imagem quebra e volta.","tecnologia, virada"),
 "barras-cinema":("Barras de cinema","Faixas pretas que fecham o quadro.","clima de filme"),"moldura-celular":("Moldura de celular","Aparelho com área para o vídeo.","mostrar aplicativo"),"moldura-navegador":("Moldura de navegador","Janela de site com área para o vídeo.","mostrar site"),
 "loop-particulas":("Partículas","Pontos de luz em loop.","fundo vivo"),"loop-grao":("Grão de filme","Ruído de película em loop.","tirar a cara digital"),"loop-scanlines":("Linhas de TV","Linhas de monitor antigo.","retrô, tecnologia"),
}

SKILLS = """
editar-com-ia|Edição|Seu método completo de editar com IA: corte, legenda, montagem e manual de estética, do bruto ao arquivo final.|Edita esse vídeo bruto em um reel de 40 segundos
padrao-qualidade-video|Edição|Lista mínima de qualidade: sincronia por palavra, uma cena por frase, nada parado, áudio completo e revisão do render.|Confere esse vídeo no padrão de qualidade antes de entregar
video-use|Edição|Edita conversando: transcreve, corta, gera animação por cima e queima legenda.|Tira as pausas e os erros desse vídeo
capcut-projeto-por-script|Edição|Monta um projeto editável do CapCut a partir de uma lista de imagens, vídeos, textos e áudios.|Monta esse roteiro num projeto do CapCut que eu consiga mexer
fluxo-de-edicao|Edição|Do Lucas Leite. Entrevista você, analisa suas referências e escreve as skills do seu fluxo de edição em 8 etapas, com uma skill mestra. Não edita vídeo: monta o fluxo.|Monta o meu fluxo de edição de reels
edicao-por-etapas|Edição|Resumo da aula do Lucas Leite. Rotina de edição em 8 etapas com revisão entre elas, memória em arquivo, /clear entre etapas e esforço alto só nos motions.|Edita esse vídeo por etapas, no método do Lucas Leite
motion-por-referencia|Motion|Estuda uma referência quadro a quadro, recria a técnica e guarda o estilo para reusar.|Aprende o motion deste vídeo e aplica no meu tema
lemo-opuscar|Motion|Dirige curtas feitos inteiros em código, com dezenas de estilos prontos.|Faz um vídeo de 30 segundos em xilogravura sobre edição
legendas-virais|Texto na tela|Lettering para gancho, palavra-chave e chamada. Proibido como legenda da fala.|Põe a palavra GRÁTIS em vermelho com brilho no gancho
blockout|3D e cena|Bloqueia a cena no Blender com volumes simples para guiar o Seedance: personagem, câmera e movimento.|Bloqueia uma cena de dois planos no bar
shotlist-director-thomas|3D e cena|Transforma roteiro em lista de planos com prompt pronto para cada um.|Quebra esse roteiro em planos para o Seedance
image-prompt-helper|Imagem|Escreve prompt de imagem a partir de uma foto ou ideia.|Escreve o prompt para recriar essa luz
remotion-best-practices|Remotion|Porta de entrada do Remotion: escolhe a skill certa para cada tarefa.|Faz esse motion em Remotion
remotion-create|Remotion|Cria um projeto novo de vídeo em código.|Cria um projeto Remotion vertical
remotion-markup|Remotion|Boas práticas de conteúdo, animação e efeito.|Anima essa cena sem parecer slide
remotion-captions|Remotion|Transcreve e anima legenda dentro do Remotion.|Sincroniza o texto com a narração
remotion-render|Remotion|Exporta o vídeo pronto.|Renderiza em vertical 1080 por 1920
remotion-studio|Remotion|Abre a prévia no navegador.|Abre a prévia desse projeto
remotion-multimedia|Remotion|Trabalha com áudio e vídeo dentro do projeto.|Lê a duração do áudio e ajusta a cena
remotion-maps|Remotion|Mapas animados com rota e aproximação.|Anima a rota de São Paulo a Miami
remotion-interactivity|Remotion|Deixa a composição editável por parâmetros.|Deixa o texto e a cor editáveis
remotion-docs|Remotion|Consulta a documentação oficial.|Procura como fazer máscara no Remotion
remotion-saas|Remotion|Monta um aplicativo em cima do Remotion.|Cria um gerador de vídeo com formulário
remotion-upgrade|Remotion|Atualiza o Remotion com segurança.|Atualiza esse projeto Remotion
analise-posts|Conteúdo|Compara posts com a média, acha extremos e sugere testes de uma variável.|Analisa os últimos 30 dias do X
postador|Conteúdo|Método, pilares e proibições do PostadoR_ para X e LinkedIn.|Gera os rascunhos de amanhã
tiktok-shop-avatar-ia|Conteúdo|Método de escolha de produto, volume e melhoria para vender com avatar.|Escolhe o próximo produto da Narah
negociacao-leads|Conteúdo|Conduz conversa com lead: diagnóstico primeiro, preço depois.|Me ajuda a responder esse lead
vidiq-youtube-data|Conteúdo|Pesquisa palavras-chave, títulos e tendências do YouTube.|Procura temas em alta de edição com IA
ganhos-duracoes|Sistema|Preenche a duração dos vídeos na página de ganhos.|Atualiza as durações pendentes
design-md-template|Design|Modelo de manual de estética para um perfil ou marca.|Cria o manual visual desse perfil
refero-styles|Design|Catálogo de estilos de sites reais para inspirar tela e capa.|Acha três referências de site escuro
awesome-design-md|Design|Coleção de manuais visuais de sites conhecidos.|Usa esse manual como base da página
svg-diagram|Design|Diagramas e fluxogramas em SVG com regras prontas.|Desenha o fluxo da edição
marp-slides|Design|Apresentações com gráficos, temas e animação.|Transforma esse roteiro em slides
"""

# skills que vêm dentro de plugins: chamada|grupo|descrição|exemplo|situação
SKILLS_PLUGIN = """
edit-labs-ai:motion-vox|Motion|Põe motion no estilo editorial da Vox e legenda queimada em um corte vertical. Pede Higgsfield, que não usamos.|Ilustra as palavras-chave desse corte|parcial
design:design-critique|Design|Critica uma arte ou tela: hierarquia, leitura e consistência.|Critica essa capa antes de eu postar|instalado
design:ux-copy|Design|Escreve e revisa texto de botão, erro, tela vazia e chamada.|Melhora o texto dos botões dessa página|instalado
design:design-system|Design|Organiza cores, fontes e componentes em um sistema só.|Confere se o site está usando as mesmas cores|instalado
design:accessibility-review|Design|Confere contraste, tamanho e leitura para todo mundo.|Vê se essa página dá para ler no celular|instalado
design:design-handoff|Design|Transforma um design em especificação para programar.|Descreve essa tela para virar código|instalado
design:research-synthesis|Design|Junta entrevistas e respostas em temas e conclusões.|Resume o que os clientes do kit falaram|instalado
design:user-research|Design|Planeja entrevista e teste com usuários.|Monta perguntas para quem comprou o kit|instalado
marketing:campaign-plan|Marketing|Monta campanha com público, mensagem, canais, calendário e metas.|Planeja o lançamento do próximo produto|instalado
marketing:content-creation|Marketing|Escreve conteúdo para post, blog, e-mail e página.|Escreve o texto da página do kit|instalado
marketing:draft-content|Marketing|Primeira versão de post, e-mail ou página no formato de cada canal.|Faz um rascunho para o LinkedIn|instalado
marketing:email-sequence|Marketing|Sequência de e-mails com texto, intervalo e condições.|Cria 5 e-mails para quem baixou a amostra|instalado
marketing:competitive-brief|Marketing|Compara concorrentes, mensagem e espaços livres.|Compara meu kit com três concorrentes|instalado
marketing:brand-review|Marketing|Confere se um texto segue a voz da marca.|Vê se esse post está no meu tom|instalado
marketing:performance-report|Marketing|Relatório com números, o que funcionou e o que mudar.|Faz o relatório do mês dos perfis|instalado
marketing:seo-audit|Marketing|Auditoria de SEO: palavras, páginas e pontos técnicos.|Confere o SEO do meu site|instalado
anthropic-skills:deep-research|Pesquisa|Pesquisa longa em várias fontes, com comparação.|Pesquisa o que mudou nos Reels este mês|instalado
anthropic-skills:skill-creator|Sistema|Cria, melhora e testa skills.|Transforma esse método em skill|instalado
anthropic-skills:consolidate-memory|Sistema|Limpa a memória: junta repetidos e corrige o que ficou velho.|Organiza a memória do projeto|instalado
anthropic-skills:import-memory|Sistema|Traz a memória de outro assistente.|Importa essa memória do ChatGPT|instalado
anthropic-skills:explain-usage|Sistema|Mostra onde os tokens da sessão foram gastos.|Onde gastei tokens hoje|instalado
anthropic-skills:setup-claude|Sistema|Configuração guiada de plugins e ferramentas.|Confere minha configuração|instalado
anthropic-skills:morning|Sistema|Resumo da manhã em uma página, avulso ou nos dias úteis.|Mostra meu resumo da manhã|instalado
anthropic-skills:chrome-browser|Navegador e apps|Regras para trabalhar no seu Chrome.|Abre o site no meu Chrome e confere|instalado
anthropic-skills:computer-use|Navegador e apps|Usa apps do Mac com clique e teclado.|Abre o CapCut e exporta esse projeto|instalado
anthropic-skills:docs|Documentos|Documento editável para compartilhar e comentar.|Faz a proposta em documento|instalado
anthropic-skills:docx|Documentos|Cria e edita arquivos do Word.|Passa esse contrato para Word|instalado
anthropic-skills:pdf|Documentos|Lê, junta, separa e cria PDF.|Junta esses dois PDFs|instalado
anthropic-skills:pptx|Documentos|Cria e edita apresentações do PowerPoint.|Monta uma apresentação do portfólio|instalado
anthropic-skills:xlsx|Documentos|Cria e edita planilhas.|Monta a planilha de ganhos|instalado
anthropic-skills:google-workspace|Documentos|Cria e edita Google Docs, Planilhas e Slides no seu Drive.|Cria a planilha no meu Drive|instalado
anthropic-skills:iphone-widget-builder|Sistema|Cria widget do Claude para iPhone e iPad.|Faz um widget com minhas metas|instalado
anthropic-skills:android-widget-builder|Sistema|Cria widget do Claude para Android.|Faz um widget de tarefas|instalado
cowork-plugin-management:create-cowork-plugin|Sistema|Cria um plugin do zero, com passo a passo.|Junta nossos motores num plugin|instalado
cowork-plugin-management:cowork-plugin-customizer|Sistema|Adapta um plugin pronto ao seu jeito de trabalhar.|Ajusta o plugin de marketing para os perfis|instalado
"""

PLUGINS = """
edit-labs-ai|Edição|Do vídeo longo aos verticais: acha momentos, corta, enquadra e coloca motion. A parte de motion pede Higgsfield, que não usamos.|Use a corte-viral nesse podcast|parcial
corte-viral|Edição|Parte do edit-labs-ai que encontra e corta os melhores trechos em 9:16, sem legenda.|Acha 5 cortes desse episódio|em uso
watch|Edição|Assiste a um link ou arquivo: baixa, tira quadros e transcreve.|Assiste esse vídeo e me diz como foi editado|em uso
design (plugin)|Design|Crítica de design, acessibilidade, sistema visual e texto de interface.|Critica essa capa|em uso
marketing (plugin)|Conteúdo|Campanha, concorrentes, sequência de e-mail, SEO e relatório.|Monta a campanha do kit|em uso
anthropic-skills|Sistema|Documentos, planilhas, PDF, pesquisa profunda, memória e criação de skills.|Cria uma skill com esse método|em uso
cowork-plugin-management|Sistema|Cria e adapta plugins próprios.|Transforma nossos motores num plugin|em uso
Magnific: cena 3D e lugar|3D e cena|Guias para montar cena, câmera e cenário em 3D. Pode gastar crédito, então só com autorização.|Monta a sala do sitcom em 3D|pede autorização
"""

REPOS = [  # owner/repo, nome, grupo, descrição, exemplo, status
 ("heygen-com/hyperframes","HyperFrames","Motion em código","Escreve a cena em HTML e exporta em vídeo. Feito para agentes como o Claude.","Faz a abertura em HyperFrames","testar"),
 ("remotion-dev/remotion","Remotion","Motion em código","Vídeo com React. Já é a base dos nossos VSLs.","Faz em Remotion","em uso"),
 ("motion-canvas/motion-canvas","Motion Canvas","Motion em código","Animação explicativa com linha do tempo e narração.","Explica esse processo em Motion Canvas","testar"),
 ("ManimCommunity/manim","Manim","Motion em código","Animação de fórmulas, gráficos e diagramas.","Anima esse gráfico no Manim","testar"),
 ("juliangarnier/anime","Anime.js","Animação web","Biblioteca leve para mexer elementos, texto e SVG.","Anima esse texto com Anime.js","testar"),
 ("motiondivision/motion","Motion","Animação web","Movimento com física de mola para interface.","Usa mola nesses cards","testar"),
 ("airbnb/lottie-web","Lottie","Animação web","Toca animações vetoriais do After Effects.","Exporta esse ícone em Lottie","testar"),
 ("darkroomengineering/lenis","Lenis","Animação web","Rolagem suave para sites.","Põe rolagem suave na página","testar"),
 ("theatre-js/theatre","Theatre.js","Animação web","Editor de linha do tempo para cena web. Sem atualização desde 2024.","Edita essa câmera com Theatre.js","parado"),
 ("mrdoob/three.js","Three.js","3D","3D no navegador, com câmera, luz e partículas.","Faz essa cena em Three.js","em uso"),
 ("pmndrs/react-three-fiber","React Three Fiber","3D","Three.js dentro do React. Combina com Remotion.","Põe 3D nesse Remotion","testar"),
 ("ahujasid/mcp-for-blender","Blender MCP","3D","O Claude controla o Blender: modela, ilumina e renderiza.","Modela esse mascote no Blender","testar"),
 ("dimforge/rapier","Rapier","3D","Física real para queda, colisão e empilhamento.","Faz as letras caírem com peso","testar"),
 ("CadQuery/cadquery","CadQuery","3D","Peças técnicas em 3D escritas em Python.","Modela essa peça com medidas","testar"),
 ("patriciogonzalezvivo/lygia","Lygia","3D","Coleção de shaders para luz, ruído e distorção. Conferir a licença antes de uso comercial.","Usa um ruído orgânico no fundo","licença própria"),
 ("flxrnc/glint","Glint","3D","Skill pequena de motion citada nos posts. Projeto novo, com pouca gente usando.","Testa a Glint numa vinheta","testar"),
 ("anthropics/skills","Skills da Anthropic","Claude","Skills oficiais para estudar e instalar.","Procura uma skill oficial para isso","em uso"),
 ("microsoft/playwright","Playwright","Claude","Abre páginas e grava quadro a quadro. Serve para exportar motion em HTML.","Grava essa página em vídeo","em uso"),
 ("FFmpeg/FFmpeg","FFmpeg","Edição","Corta, junta, converte e mistura áudio. Base de tudo.","Junta esses clipes sem perder qualidade","em uso"),
 ("WyattBlue/auto-editor","auto-editor","Edição","Remove silêncio automaticamente.","Corta as pausas","testar"),
 ("Breakthrough/PySceneDetect","PySceneDetect","Edição","Encontra as trocas de cena de um vídeo.","Separa as cenas dessa referência","testar"),
 ("browser-use/video-use","video-use","Edição","Edição por conversa com transcrição.","Edita conversando","em uso"),
 ("mifi/lossless-cut","LosslessCut","Edição","Corte rápido sem recomprimir.","Corta esse trecho sem renderizar","testar"),
 ("Zulko/moviepy","MoviePy","Edição","Edição de vídeo em Python.","Monta esses clipes em Python","em uso"),
 ("samuelgursky/davinci-resolve-mcp","DaVinci Resolve MCP","Edição","O Claude opera o DaVinci Resolve.","Monta a timeline no DaVinci","testar"),
 ("SYSTRAN/faster-whisper","faster-whisper","Áudio e fala","Transcreve rápido no próprio computador.","Transcreve esse áudio","em uso"),
 ("m-bain/whisperX","WhisperX","Áudio e fala","Transcrição com tempo exato de cada palavra.","Pega o tempo de cada palavra","em uso"),
 ("tmoroney/auto-subs","AutoSubs","Áudio e fala","Legenda automática dentro do DaVinci e Premiere.","Legenda no DaVinci","testar"),
 ("adefossez/demucs","Demucs","Áudio e fala","Separa voz, bateria, baixo e resto.","Tira a música e deixa a voz","testar"),
 ("Rikorose/DeepFilterNet","DeepFilterNet","Áudio e fala","Limpa ruído da voz.","Limpa esse áudio","testar"),
 ("Tonejs/Tone.js","Tone.js","Áudio e fala","Cria som e música por código.","Cria o som dessa vinheta","testar"),
 ("hkchengrex/MMAudio","MMAudio","Áudio e fala","Gera som sincronizado com a imagem. Os modelos têm licença própria: conferir antes de vender.","Cria o som desse clipe mudo","testar"),
 ("facebookresearch/sam2","SAM 2","Imagem e recorte","Recorta e acompanha qualquer objeto no vídeo.","Recorta essa pessoa e põe texto atrás","testar"),
 ("PeterL1n/RobustVideoMatting","Robust Video Matting","Imagem e recorte","Tira o fundo de pessoa sem tela verde.","Tira o fundo dessa gravação","testar"),
 ("sczhou/ProPainter","ProPainter","Imagem e recorte","Apaga objeto de vídeo. Licença não comercial.","Só estudo","só estudo"),
 ("xinntao/Real-ESRGAN","Real-ESRGAN","Imagem e recorte","Aumenta a resolução de imagem e vídeo.","Aumenta essa imagem antiga","testar"),
 ("yt-dlp/yt-dlp","yt-dlp","Edição","Baixa vídeo de link. É o motor do YT downloaD_.","Baixa essa referência","em uso"),
 ("lemomo-ai/lemo-opuscar","Lemo-Opuscar","Coleções","Biblioteca dos estilos de vídeo em código que aparecem na aba Estilos.","Faz no estilo mapa de metrô","em uso"),
 ("Vincentwei1021/mg-styles-15","mg-styles-15","Coleções","15 estilos de motion com clipe, prompt e código.","Usa o estilo 4 do mg-styles","em uso"),
 ("yihui-dev/awesome-opus5-5-videos","awesome-opus5-5-videos","Coleções","Vídeos feitos com IA e o prompt de cada um.","Procura um exemplo de tipografia","em uso"),
 ("athemeroy/awesome-claude-5-5-videos","awesome-claude-5-5-videos","Coleções","Centenas de vídeos catalogados com a fonte.","Procura referência de produto em 3D","em uso"),
 ("joeseesun/opus-video-prompts","opus-video-prompts","Coleções","Prompts de vídeo prontos.","Adapta um desses prompts","em uso"),
 ("JohnHeibel/ClaudeAnimationBase","ClaudeAnimationBase","Coleções","Personagem animado pronto com 31 emoções.","Usa o personagem explicando","em uso"),
 ("mexicat/pdoom-video","pdoom-video","Coleções","Clipe em Three.js com letra sincronizada.","Faz um clipe com letra em 3D","em uso"),
 ("JohnHeibel/PDoomVideo","PDoomVideo","Coleções","A mesma música em estilo de pincel.","Estuda a pincelada animada","em uso"),
]

NOVIDADES = [  # id, nome, grupo, desc, quando, pedido, link
 ("opus-56","Opus 5.6","Lançamento","Saiu em 21/12/2026 pelo mesmo preço do 5.5. Melhor em visão, noção de espaço, simulação, 3D e em criar imagem e vídeo por código. Também confere mais o próprio trabalho.","todo vídeo em código, cena 3D e revisão de render","Use o Opus 5.6. Renderize quadros parados primeiro, confira cada um e só depois anime.","https://www.anthropic.com/news/claude-opus-5-6"),
 ("limite-dobrado","Limite maior até 3 de janeiro","Lançamento","A Anthropic anunciou até 2 vezes mais uso entre 21/12 e 03/01 em planos pagos elegíveis. Confira no seu plano.","rodar os testes pesados agora","Liste os três testes de vídeo mais caros e rode primeiro o que mais ensina.","https://www.anthropic.com/news/claude-opus-5-6"),
 ("3d-builds","Claude 3D Builds","Lançamento","Tipo novo de página do Claude que modela peças em 3D, simula e exporta arquivo.","objeto, produto desmontado, cenário de peça","Crie este objeto em 3D Builds e exporte para eu usar na cena.","https://www.anthropic.com/news/claude-opus-5-6"),
 ("estudio-7","Estúdio de motion com 7 agentes","Fluxo para testar","Ideia do post do woodxbt: direção, animação, 3D, câmera, som, edição e revisão separados. A cena é uma página que desenha qualquer instante exato, com um único arquivo de tempos para imagem e som.","vinheta, anúncio e abertura de alto nível","Monte um estúdio com sete papéis: direção, animação, 3D, câmera, som, edição e revisão. Use um único arquivo de tempos, uma função que desenha qualquer segundo exato, quadros parados antes de animar e um revisor que não participou da criação.","https://x.com/woodxbt/status/2135151437453631831"),
 ("um-motor-por-plano","Um motor para cada plano","Fluxo para testar","Ideia do post do m4lkxx: em vez de fazer tudo numa ferramenta, cada plano usa a melhor para ele e a edição une.","vídeo que mistura tela, texto e 3D","Divida o roteiro em planos e escolha o motor de cada um: Three.js para espaço, Blender para close, HyperFrames ou Remotion para tipografia e interface. Depois confira as emendas.","https://x.com/m4lkxx/status/2135324556688511312"),
 ("rabisco-vermelho","Correção com rabisco","Fluxo para testar","Tire um print do quadro, risque de vermelho o que está errado e mande. O Claude lê a marca e corrige só ali.","revisar motion sem escrever muito","Corrija só o que está marcado em vermelho nesta imagem e mostre o mesmo quadro antes e depois.","https://x.com/m4lkxx/status/2135324556688511312"),
 ("movimento-numeros","Movimento por números","Fluxo para testar","Em vez de pedir algo suave, dê o amortecimento da mola: 0,3 gelatina, 0,5 mascote, 0,6 objeto, 0,7 logo, 1,0 texto.","quando a animação parece genérica","Use mola com amortecimento 0,5 no mascote, 0,7 no logo e 1,0 no texto. Som um quadro depois do contato.","https://x.com/woodxbt/status/2135151437453631831"),
 ("vinte-repos","20 repositórios de motion","Fluxo para testar","Lista do m4lkxx conferida no GitHub e já separada na aba Ferramentas. A ordem sugerida é HyperFrames, Blender MCP e Three.js.","escolher ferramenta nova","Teste o mesmo roteiro de 8 segundos em HyperFrames e Remotion e compare qualidade, tempo e facilidade de editar.","https://x.com/m4lkxx/status/2135348516251750696"),
]

COMBOS = [  # nome, desc, ids, pedido
 ("Vinheta de alto nível","Abertura curta com direção, som e revisão separados.",["novidades-estudio-7","novidades-movimento-numeros","estilos-swiss-motion","ferramentas-hyperframes"],"Vinheta de 8 segundos com abertura forte e logo no fim."),
 ("Notícia que prende","Investigação com prova real na tela.",["estilos-visual-investigation","motores-noticias","motion-marca-texto","legendas-uma"],"Reel de notícia de até 60 segundos, com gancho em 3 segundos."),
 ("Explicação simples","Quadro branco com passo a passo.",["estilos-whiteboard","motion-lista-topicos","motion-seta-curva","legendas-fantasma"],"Explique o assunto em 40 segundos, uma ideia por cena."),
 ("Produto em 3D","Objeto que se abre e mostra as partes.",["estilos-teardown","novidades-3d-builds","ferramentas-blender-mcp","lettering-apple"],"Mostre o produto por dentro em 15 segundos."),
 ("Corte de podcast","Vídeo longo que vira vertical.",["plugins-corte-viral","skills-padrao-qualidade-video","legendas-trio","motion-onda-audio"],"Encontre e monte os melhores cortes deste vídeo."),
 ("Tutorial de tela","Gravação de tela com profundidade.",["estilos-living-screencast","motion-cursor-clique","motion-circulo-mao","legendas-sublinha"],"Tutorial vertical de até 45 segundos."),
]

MOTORES = [  # id,nome,desc,quando,como,caminho,midia
 ("noticias","Notícias em infográfico","Motor vertical de política e economia: número grande, foto real, gráfico e fonte na tela.","notícia, imposto, dinheiro","Use o motor de notícias","/Volumes/ANDY 1TB/01-reforma-tributaria/motion.py","/Volumes/ANDY 1TB/01-reforma-tributaria/preview.jpg"),
 ("pontilhismo","Pontilhismo minimalista","Pontos formam figuras, se desfazem e viram a próxima cena com câmera 3D. Usar sempre a paleta pessoal.","abertura, conceito, poesia","Use o motor de pontilhismo com a paleta pessoal","/Volumes/ANDY 1TB/WOOB/_marca/minimal.py","mac:/Volumes/ANDY 1TB/WOOB/_marca/demo_minimal_woob.mp4"),
 ("quadrinho","Quadrinho com react","Você recortado falando dentro de quadros de HQ, com balão e retícula.","explicar ferramenta com você na tela","Use o motor HQ comigo recortado","/Volumes/ANDY 1TB/andersonbrito_marca/reels/02-consistencia-seedream/edit_hq.py","mac:/Volumes/ANDY 1TB/andersonbrito_marca/reels/02-consistencia-seedream/02-consistencia-HQ_vertical.mp4"),
 ("vidro","Vidro com blocos","Cartões de vidro que acompanham a fala, um bloco por assunto.","aula, VSL, resumo","Use o motor glass","/Volumes/ANDY 1TB/WOOB/thalita_freitas/vsl_7dias/glass.py","@glass"),
 ("capcut","Projeto do CapCut por script","Monta a linha do tempo no CapCut para você terminar na mão.","quando você quer mexer na edição","Use o capcut_build","/Volumes/ANDY 1TB/1. RENDERIZADOS/_gpt-capcut/capcut_build.py","mac:/Volumes/ANDY 1TB/1. RENDERIZADOS/_gpt-capcut/exemplo_vertical_720x1280.mp4"),
 ("toon","Toon Fato Indigesto","Caricatura em cenário ilustrado, com narração, investigação e fotos reais.","sátira, notícia com humor","Use o motor toon","/Volumes/ANDY 1TB/BANCO DE MIDIA/BACKUP FATOS INDIGESTOS (versoes antigas 2026-11-11)/_motor/toon","@toon"),
 ("motion97","Anúncio em motion","Preço gigante, celular e palavra colorida sobre fundo escuro. É o formato que vendemos.","anúncio de serviço, loja, igreja","Use a base do Motion","/Volumes/PEN 128GB/MOTION150","mac:/Volumes/PEN 128GB/MOTION150/ad97m/Motion97-masculina.mp4"),
 ("acai","Motion de loja","Exemplo de comércio local com produto grande e oferta curta.","delivery, restaurante","Use o exemplo do açaí como base","/Volumes/PEN 128GB/MOTION150/exemplos","mac:/Volumes/PEN 128GB/MOTION150/exemplos/acai_v.mp4"),
 ("kairos","Motor Kairos","Cena bíblica com frase, oração ou corte de música, em clima de luz.","frase, oração, música","Use o motor do Kairos","@kairos-dir","@kairos"),
 ("mazzaropi","Motor Mazzaropi","Selfie com print do jogo ou da notícia entrando na tela.","futebol, reação","Use o motor do Mazzaropi","@mazzaropi-dir","@mazzaropi"),
]

# Packs comprados: palavra da pasta -> (nome, descrição, categoria)
PACK = {
 "typography":("Tipografia animada","Frases e palavras com entrada animada.","titulos"),"typefaces":("Alfabetos animados","Letras que se montam uma a uma.","titulos"),"typo":("Letras desenhadas","Palavras com traço de desenho.","titulos"),
 "big titles":("Títulos gigantes","Título que ocupa a tela inteira.","titulos"),"kinetic titles":("Títulos cinéticos","Texto que se move no ritmo da fala.","titulos"),"kinetic posters":("Pôsteres cinéticos","Cartaz tipográfico em movimento.","titulos"),"comic titles":("Títulos de quadrinho","Palavra com explosão e contorno.","titulos"),
 "lower thirds":("Tarjas de nome","Nome e função no rodapé.","titulos"),"lowerthirds":("Tarjas de nome","Nome e função no rodapé.","titulos"),"titles":("Títulos","Cartelas de título prontas.","titulos"),"call-outs (left position)":("Chamadas à esquerda","Linha que puxa um detalhe para o texto.","titulos"),"call-outs (right position)":("Chamadas à direita","Linha que puxa um detalhe para o texto.","titulos"),"call-outs":("Chamadas com linha","Linha que puxa um detalhe para o texto.","titulos"),
 "speech bubbles":("Balões de fala","Balões de conversa e pensamento.","titulos"),
 "flat transitions":("Transições de formas","Formas chapadas cobrem e revelam a cena.","transicoes"),"overlay transitions":("Transições por cima","Clipe que fica sobre o corte.","transicoes"),"handy transitions":("Transições à mão","Rabisco e tinta passando pela tela.","transicoes"),"transitions":("Transições","Passagens de cena prontas.","transicoes"),"transition":("Transições de energia","Traço, líquido e raio trocando a cena.","transicoes"),
 "burning light transitions":("Luz queimada","Clarão quente de filme queimando.","transicoes"),"film strip burns transitions":("Película queimada","Tira de filme passando com queimado.","transicoes"),"flash transitions":("Flash","Clarão curto na troca.","transicoes"),"grunge light transitions":("Luz suja","Luz com textura gasta.","transicoes"),"light leaks overlay":("Vazamento de luz","Luz colorida entrando pela lateral.","transicoes"),
 "glitch elements":("Elementos glitch","Pedaços de imagem quebrada.","efeitos"),"glitch overlays":("Sobreposição glitch","Falha digital sobre a cena.","efeitos"),"electric":("Eletricidade","Raios e descargas desenhados.","efeitos"),"explosion":("Explosões","Estouros em desenho.","efeitos"),"fire":("Fogo","Chamas em desenho.","efeitos"),"gunshot":("Disparos","Clarão de tiro em desenho.","efeitos"),"liquid":("Líquido","Respingos e ondas.","efeitos"),"magic":("Magia","Brilho e feitiço.","efeitos"),"multi fx":("Efeitos variados","Mistura de impactos.","efeitos"),"nrg":("Energia","Aura e carga de energia.","efeitos"),"neon fx":("Neon","Traços de luz neon.","efeitos"),"rocks":("Pedras","Fragmentos e queda de rocha.","efeitos"),"slash":("Golpes","Risco de corte rápido.","efeitos"),"smoke":("Fumaça","Nuvem e poeira em desenho.","efeitos"),"sparks":("Faíscas","Brilho de impacto.","efeitos"),"water":("Água","Jatos e gotas.","efeitos"),"bubbles":("Bolhas","Bolhas subindo e estourando.","efeitos"),"brush stroke":("Pinceladas","Pincel que revela a imagem.","efeitos"),"bursts":("Estouros","Linhas que explodem do centro.","efeitos"),"cartoon":("Efeitos de desenho","Impacto, susto e velocidade.","efeitos"),
 "social media":("Redes sociais","Botões, perfil e aviso de rede.","graficos"),"devices":("Aparelhos","Celular, notebook e tela com espaço para vídeo.","graficos"),"backgrounds":("Fundos animados","Fundo em movimento.","graficos"),"background":("Fundos de energia","Fundo desenhado em movimento.","graficos"),"lines":("Linhas","Traços que guiam o olhar.","graficos"),"shapes lines":("Linhas e formas","Traços geométricos.","graficos"),"shape elements":("Formas","Peças geométricas animadas.","graficos"),"shapes":("Formas","Peças geométricas animadas.","graficos"),"basic shapes":("Formas básicas","Círculo, quadrado e variações.","graficos"),"interface icons":("Ícones de interface","Ícones de aplicativo animados.","graficos"),"weather icons":("Ícones de clima","Sol, chuva e vento.","graficos"),"interface items":("Peças de interface","Janela, botão e campo.","graficos"),"gradients":("Gradientes","Cor que se move devagar.","graficos"),"infographics":("Infográficos","Gráfico e número animado.","graficos"),"left position":("Mensagem recebida","Balão de mensagem à esquerda.","graficos"),"right position":("Mensagem enviada","Balão de mensagem à direita.","graficos"),"logo reveals":("Revelação de logo","Entrada de marca.","graficos"),"logos":("Logos em traço","Marca com efeito de energia.","graficos"),"arrows":("Setas","Setas desenhadas animadas.","graficos"),"hands":("Mãos","Gestos desenhados.","graficos"),"neon icon":("Ícones neon","Ícones em tubo de luz.","graficos"),"neon sign":("Placas neon","Letreiro de luz.","graficos"),
 "animals":("Animais","Bichos ilustrados animados.","graficos"),"countries":("Países","Mapas ilustrados.","graficos"),"destruction":("Destruição","Quebra e ruína.","graficos"),"educations":("Educação","Escola, livro e ciência.","graficos"),"emoticons":("Expressões","Carinhas animadas.","graficos"),"finance":("Finanças","Dinheiro, banco e gráfico.","graficos"),"flags":("Bandeiras","Bandeiras animadas.","graficos"),"food":("Comida","Pratos e ingredientes.","graficos"),"holidays":("Datas","Natal, festa e feriado.","graficos"),"houses":("Casas","Fachadas e prédios.","graficos"),"interior":("Interiores","Móveis e cômodos.","graficos"),"landscape objects":("Paisagem","Montanha, nuvem e árvore.","graficos"),"misc":("Diversos","Objetos soltos.","graficos"),"music":("Música","Instrumento e som.","graficos"),"panoramas":("Panoramas","Cenário largo ilustrado.","graficos"),"people":("Pessoas","Personagens em ação.","graficos"),"plants":("Plantas","Folhas e flores.","graficos"),"premade scenes":("Cenas prontas","Cena montada para editar.","graficos"),"showcase facades":("Vitrines","Fachadas de loja.","graficos"),"simple icons":("Ícones simples","Ícones animados de uso geral.","graficos"),"social media icons":("Ícones de redes","Marcas de redes sociais.","graficos"),"sport":("Esporte","Bola, quadra e treino.","graficos"),"street objects":("Rua","Poste, placa e banco.","graficos"),"technology":("Tecnologia","Chip, robô e tela.","graficos"),"textures":("Texturas","Superfícies em movimento.","graficos"),"transport":("Transporte","Carro, avião e barco.","graficos"),"travels":("Viagem","Mala, mapa e ponto turístico.","graficos"),"video":("Vídeo","Câmera, claquete e player.","graficos"),"weapons":("Armas","Objetos de ação ilustrados.","graficos"),"weather":("Clima","Chuva, neve e sol.","graficos"),
 "varios":("Stories variados","Modelos de stories.","graficos"),"shop & store":("Stories de loja","Produto, preço e oferta.","graficos"),"artistic":("Stories artísticos","Composição com colagem.","graficos"),"clean & minimal":("Stories limpos","Pouco texto e respiro.","graficos"),"glitch":("Glitch","Texto com falha digital.","titulos"),"miscellaneous":("Stories diversos","Modelos soltos.","graficos"),
 "box":("Legenda em caixa","Texto dentro de caixa animada.","titulos"),"criativa moderna":("Texto criativo moderno","Combinação de pesos e tamanhos.","titulos"),"criativas":("Texto criativo","Composições para frase curta.","titulos"),"listras":("Texto com listras","Faixas que revelam o texto.","titulos"),"lower midia":("Tarja de rede social","Arroba e rede no rodapé.","titulos"),"noticias lower":("Tarja de notícia","Faixas de jornal.","titulos"),"politica":("Tarja de política","Faixas para debate e eleição.","titulos"),"sociais":("Redes no rodapé","Arroba animada.","titulos"),
 "modern":("Título moderno","Entrada limpa e atual.","titulos"),"minimal":("Título minimalista","Pouco elemento, leitura rápida.","titulos"),"kinetic":("Título cinético","Movimento forte no texto.","titulos"),"broadcast":("Título de TV","Cara de emissora.","titulos"),"vintage":("Título vintage","Moldura e letra antiga.","titulos"),"wedding":("Título de casamento","Letra delicada.","titulos"),"slice":("Título fatiado","Texto cortado que se junta.","titulos"),"retro":("Título retrô","Cores e sombra anos 80.","titulos"),
 "color 2":("Título colorido 2","Blocos de cor atrás do texto.","titulos"),"colorido":("Título colorido","Cor forte em camadas.","titulos"),"digital glitch":("Título glitch","Falha digital na entrada.","titulos"),"glicth colorido":("Glitch colorido","Falha com separação de cor.","titulos"),"gradiente":("Título em gradiente","Cor degradê no texto.","titulos"),"moderno ll":("Título moderno 2","Variações limpas.","titulos"),"power":("Título de impacto","Entrada pesada.","titulos"),"shape":("Título com forma","Forma geométrica abre o texto.","titulos"),
}
PACK_FORCA = {"Titulos Pack":"titulos","Pack Titulos":"titulos"}  # nestes packs tudo é título

ATOM = {"Analog VHS Damage":"VHS danificado","Anamorphic Flares":"Reflexo anamórfico","Burning Punch Hole":"Furo queimando","Cine Snip":"Corte de película","Crumpled Paper":"Papel amassado","Dynamic Light Flares":"Luz em movimento","Film Burn":"Filme queimado","Film Projector":"Projetor","Marker and Tape":"Caneta e fita","Old Frame":"Moldura antiga","Optic Flares":"Reflexo de lente","Punch Hole":"Furo de película","Retro Slide":"Slide antigo","Rips and Folds":"Rasgos e dobras","Scratched Film":"Filme riscado","Spray Paint Drips":"Spray escorrendo","Torn Paper":"Papel rasgado","Vintage Film":"Filme antigo"}
ATOM2 = {"Background":("Fundos","graficos"),"Backgrounds":("Fundos","graficos"),"Duotone":("Duas cores","efeitos"),"Effects":("Efeitos de imagem","efeitos"),"Gradient":("Gradientes","graficos"),"LUTs Color":("Cor pronta","efeitos"),"Overlay FX":("Sobreposições","efeitos"),"Shapes":("Formas animadas","graficos"),"Transitions":("Transições","transicoes"),"02. Transitions":("Transições de YouTube","transicoes"),"Constructor":("Peças de tecnologia","graficos"),"Scenes":("Cenas de tecnologia","graficos"),"01. Design Elements":("Elementos de YouTube","graficos"),"03. Color Correction":("Correção de cor","efeitos"),"Color Grading":("Correção de cor","efeitos"),"Effects&Overlays":("Efeitos e sobreposições","efeitos"),"Logo Reveals":("Revelação de logo","graficos"),"Lower Thirds":("Tarjas de nome","titulos"),"Messages":("Mensagens","graficos"),"Social Media":("Redes sociais","graficos"),"Split Frames":("Tela dividida","graficos"),"Text Animation":("Animação de texto","titulos"),"Titles":("Títulos","titulos"),"Typography":("Tipografia","titulos")}

SFX = {"Ambientes e Natureza":("rua, chuva, vento e multidão","dar lugar à cena"),"Cameras e Flash":("clique, obturador e flash","foto, print, revelação"),"Cartoon":("pulo, mola, escorregão","humor"),"Cliques e UI":("toque, botão e menu","tela e tutorial"),"Dinheiro e Caixa":("moeda, caixa e nota","preço e venda"),"Erros Acertos e Alertas":("acerto e aviso. O som de erro clássico é proibido","quiz e lista"),"Fogo e Explosoes":("chama, tiro e explosão","ação"),"Foley e Objetos":("porta, passo, copo e tecido","deixar a cena real"),"Games":("moeda, fase e poder","jogo e conquista"),"Glitch e Estatica":("falha, ruído e corte digital","tecnologia"),"Hits e Impactos":("batida grave e impacto. No máximo 2 ou 3 por vídeo","palavra forte"),"MAGNIFIC (IA)":("efeitos gerados para nossos vídeos","uso livre nosso"),"Magia e Brilho":("brilho, sino e encanto","revelação delicada"),"Memes e Bordoes":("falas e sons de internet","reação"),"Notificacoes e Celular":("mensagem, vibração e chamada","prova e conversa"),"Outros":("sons soltos","quando nada mais serve"),"Papel":("folha, rasgo e dobra","documento, carrossel e colagem"),"Pessoas":("riso, susto e aplauso","reação humana"),"Relogio e Tic-Tac":("tempo correndo","urgência"),"Risers Reverses e Drops":("subida e queda","antes da virada"),"Sci-Fi e Tecnologia":("varredura, máquina e holograma","interface e futuro"),"Teclado e Digitacao":("tecla e escrita","texto surgindo"),"Texturas e Tensao":("grave contínuo e suspense","mistério"),"Veiculos e Transporte":("carro, moto e avião","movimento"),"Whooshes e Transicoes":("vento de passagem","troca de cena")}

GARIMPO = {  # código do arquivo: (nome, o que observar)
 "DfLZ6qCMn9R":("Jogador encolhido no quarto","Mudança brusca de escala: a bola vira cenário."),"DfYOBPciiIo":("Lista em painel escuro","Câmera andando num corredor com janela de produto no centro e mascote apontando."),
 "DfXYMqeyvsT":("Cachorro cozinheiro","Situação absurda filmada como documentário de rua."),"DfXUDDptYq9":("Coral de Natal no circo","Mesmo enquadramento trocando a pessoa a cada verso."),
 "DfWzUuNAeGd":("Despedida em arquivo","Filme de emoção: depoimento, arquivo de família e jogo intercalados."),"DfMaiBABy87":("Encontro na pista","Reencontro em pôr do sol, com cortes de olhar."),
 "DfVtwwCCcJB":("Comercial em cinema","Lançamento contado como cena de filme de estrada."),"DfIfX3GyJgn":("Tutorial em janelas","Janela flutuante no escuro, legenda pequena de duas palavras e um passo por cena."),
 "DfXnDgyvbuA":("Conversa no carro","Texto fixo em cima, lista crescendo e câmera caseira. Simples e muito salvo."),"DfNTIdgxKET":("Cena de série refeita","Continuidade de personagem andando pelo escritório."),
 "DfSAcA6PI5e":("Bicicleta minúscula","Piada de escala com cara de vídeo de celular."),"DfXaQcyoaJ5":("Lista de 34 luzes","A luz da própria cena muda a cada item da lista."),"DfX8nRYq068":("Boneco no quintal","Troca de tamanho e corte final seco."),
 "DeCOggsoKFN":("Vilão no sofá","Personagem gigante numa situação comum."),"DerJNhQhhlB":("Vilão no futebol","Lance de TV com personagem fora de contexto."),"Dexds6HJy26":("Gincana no gramado","Jogo de criança com figuras sérias."),
 "Df758qUP_h2":("Não foi a IA","Frase fixa e atuação caseira com virada."),"DfIiVpSvOYJ":("Quiz de auditório","Placar de TV antigo em tela dividida."),"DfP82wHpjx5":("Um dia com o Claude","Câmera em primeira pessoa num galpão cheio de telas."),
 "DfZ8Mxos34R":("Show com coral","Vários ângulos de palco mantendo o rosto."),"DftUpiRN0E8":("Três da manhã","Luz só do monitor, texto de situação e reação contida."),"Dg0sJ1DIiBg":("Salto na cachoeira","Ação em plano aberto com cara de vídeo de viagem."),
 "Dg4uOlYBb6n":("Corte com notícia","Apresentador no meio, prova em cima e legenda verde e branca."),"DgSdOp2iaSU":("Time na batalha","Trailer épico com uniforme esportivo."),"DgWCJOMJXKP":("Rosto na parede","Mesmo plano parado, pessoas diferentes reagindo."),
 "Dg_EmEHM8X2":("Trabalho na montanha-russa","Contraste simples entre rotina e caos."),"Dg_To1XNRlt":("Reflexo no robô","Close, luz fria e silêncio de cinema."),"DgaSqRNNzvt":("Autógrafo na cozinha","Cena doméstica com camisa de time."),
 "DgdLRO8BbY3":("IA depois de um mês","Corte do escritório para a fornalha: expectativa e realidade."),"Dgh8_2fBp4u":("Humor clássico no apocalipse","Personagens de comédia com luz de batalha."),"Dgn8VJEgQuS":("15 coisas numeradas","Fundo branco, índice no topo, número serifado e mascote por item."),
 "DgoF3b1RUXb":("Meme em novela de época","Meme brasileiro refeito como novela antiga."),"DgtCUCySi8V":("Vila no apocalipse","Mesma ideia, com plano aberto e fumaça."),"DgzAL8ARMzj":("Bastidor de efeito","Mostra a montagem do efeito e cria curiosidade."),
 "DhA4B0mCqNy":("Presente errado de Natal","Três presentes, três sustos, ritmo de esquete."),"DhE3stchKyB":("Almoço no sítio","Mesa cheia em luz de fim de tarde e nostalgia."),"DhOFWeCBP9M":("O mundo parado","Vários lugares do mundo no mesmo instante."),
}
REFS = {  # arquivo em REFERENCIAS (prefixo): (nome, o que observar)
 "Histriaenegcio1":("Fundo que alterna","Creme e escuro alternando, título condensado preto e laranja, tela real entrando."),"Motion150-feminina":("Nosso anúncio Motion","Fundo preto com grade fina, palavra colorida, celular e preço gigante."),
 "anabology":("Cinético cyber","Palavra gigante, letra solta, foto com texto vazado e dados na tela."),"condzxyz-2107493":("Uma cor por cena","Cor chapada, celular no centro, rabisco à mão e cursor clicando."),"condzxyz-2107660":("Produto em close","Comida real bem perto, serifa grande e texto atrás do objeto."),
 "condzxyz-2113761":("Prints em fundo claro","Tela real, rótulo pequeno em cima e nada sobrando."),"naometzger":("Preto e branco de cinema","Serifa itálica pequena dentro da cena, palavra por palavra."),"theisaacmed":("Partículas azul-noite","Pontos de luz, números finos e serifa dourada."),
 "BolhadeS":("Mural de recortes","Foto em preto e branco com fita, título vermelho e papel ao fundo."),"MafinhaBarba":("Dossiê com boneco","Boneco recortado, carimbo, clipe e texto de máquina."),
}

# ---------- Kit Editar com Claude, aula e posts (somado em 22/12/2026) ----------
CATS[1:1] = [("kit", "Kit e aula", "Tudo o que vai no Kit Editar com Claude: aula, e-book, modelos de arquivo e packs de som."),
             ("prompts", "Prompts", "Pedidos prontos para copiar, separados por tipo de vídeo. Troque o que está entre colchetes.")]

SKILLS_KIT = """
manual-de-estetica|Edição|Monta o design.md, o manual de estética, a partir de 3 a 5 referências, fontes, cores e prints.|Cria o manual de estética deste perfil com estas referências
corte-seco|Edição|Transcreve palavra por palavra, propõe em texto os cortes de erro, repetição e silêncio e só corta depois do OK.|Limpa a fala deste vídeo e me mostra os cortes antes
legenda-safe-zone|Edição|Regras de legenda de 1 a 3 palavras dentro da área segura. No nosso uso, o estilo vem sempre do pack oficial.|Confere se a legenda está dentro da área segura
motion-em-codigo|Motion|Animação e texto animado em HTML ou Remotion, no tempo exato da transcrição.|Anima os três números que eu falo neste trecho
som-e-trilha|Áudio|Efeito nas entradas, trilha contínua e baixa sob a voz e volume final em -14 LUFS.|Coloca som e trilha sem cobrir a minha voz
previa-e-feedback|Revisão|Gera uma prévia curta e leve, pede retorno com o tempo exato e grava cada correção como regra.|Me manda uma prévia de 10 segundos antes do vídeo inteiro
economia-de-tokens|Sistema|Analisa vídeo gastando pouco: lê a transcrição antes e olha quadros só onde precisa.|Analisa este vídeo gastando pouco limite
vertical-e-horizontal|Edição|Faz 9:16 e 16:9 do mesmo projeto, reposicionando enquadramento, legenda e texto.|Faz a versão para YouTube deste reel
conferir-render|Revisão|Confere o próprio render: ficha do arquivo, grade de quadros, volume, picos e lista final.|Confere este render antes de me entregar
"""

SKILLS_CATALOGO = """
manim-video|Motion|Animação de matemática e técnica no Manim: gráfico, algoritmo e diagrama. Vem dentro da video-use.|Explica este gráfico em animação|em uso|~/.claude/skills/video-use/skills/manim-video
setup-cowork|Sistema|Guia de configuração do Cowork, da Anthropic. Está no catálogo do kit.|Me ajuda a configurar o Cowork|no catálogo|
built-in-browser|Sistema|Uso do navegador interno do aplicativo do Claude. Está no catálogo do kit.|Abre esta página no navegador interno e confere|no catálogo|
"""

PECAS = [  # pacote-grafico: arquivo, nome, descrição, quando
 ("pk-card-titulo", "Cartão de título", "Cartão pronto para título ou frase curta por cima do vídeo.", "abertura e troca de assunto"),
 ("pk-lower-third", "Tarja de nome", "Faixa para nome e função de quem fala.", "entrevista e apresentação"),
 ("pk-hud", "Moldura de visor", "Interface de visor para pôr por cima da imagem.", "tecnologia e bastidor"),
 ("pk-fundo-9x16", "Fundo do kit vertical", "Fundo pronto em 9:16 na identidade do kit.", "atrás de texto em reel"),
 ("pk-fundo-4x5", "Fundo do kit para feed", "Fundo pronto em 4:5 na identidade do kit.", "lâmina de carrossel"),
 ("pk-fundo-16x9", "Fundo do kit horizontal", "Fundo pronto em 16:9 na identidade do kit.", "YouTube e apresentação"),
 ("pk-zona-segura-9x16", "Zona segura do kit", "Guia vertical do que o aplicativo cobre na tela.", "antes de posicionar texto"),
]

MODELOS = [  # arquivo, nome, descrição, pedido
 ("CLAUDE.md", "CLAUDE.md", "Regras fixas que o Claude lê ao abrir a pasta do projeto.", "Preencha este CLAUDE.md comigo, uma pergunta por vez."),
 ("design.md", "design.md", "Manual de estética: cores, fontes, legenda e o que é proibido no visual.", "Preencha este design.md com as minhas referências."),
 ("edicao.md", "edicao.md", "Regras de edição que crescem a cada correção sua.", "Anote no edicao.md as correções deste vídeo."),
 ("briefing-de-video.md", "Briefing de vídeo", "Ficha com objetivo, público, duração, formato e chamada.", "Monte o briefing deste vídeo neste modelo."),
 ("checklist-publicacao.md", "Checklist de publicação", "Última conferência antes de postar.", "Passe este vídeo pela checklist de publicação."),
]

SITES = [  # fora do GitHub: nome, grupo, desc, exemplo, status, link
 ("hairline", "Claude", "Skill de desenho em linha fina e interativo, a partir de uma ideia ou de um SVG. Veja as condições na página do autor.", "Desenha este objeto em linha fina com a hairline", "testar", "https://hairline.lucasmarkes.com/skills"),
 ("anatomy", "Claude", "Skill de máquinas e sistemas em vista isométrica, para explicar como algo funciona. Veja as condições na página do autor.", "Mostra como esta máquina funciona com a anatomy", "testar", "https://skills.wheresryan.sh/anatomy"),
 ("Openverse", "Áudio e fala", "Busca de imagem e áudio com licença aberta. Cada arquivo tem a própria licença: confira uso comercial e crédito.", "Procura no Openverse um som de chuva que permita uso comercial", "testar", "https://openverse.org"),
]

REPOS += [
 ("blender/blender","Blender","3D","Programa completo de 3D: modelar, animar, simular e renderizar. Licença GPL; o que você cria é seu.","Monta esta cena no Blender e me mostra um quadro parado antes","testar"),
 ("godotengine/godot","Godot","3D","Motor de jogos aberto, em 2D e 3D. Serve para cena interativa e visual de jogo. Licença MIT.","Cria uma cena de jogo no Godot para eu gravar a tela","testar"),
 ("3b1b/manim","Manim do 3Blue1Brown","Motion em código","Versão original do Manim, do autor do canal. A da comunidade é mais estável para o dia a dia. Licença MIT.","Anima esta explicação no estilo 3Blue1Brown","testar"),
 ("excalidraw/excalidraw","Excalidraw","Imagem e recorte","Quadro branco com traço de desenho à mão, para esquema e rascunho. Licença MIT.","Desenha este fluxo no Excalidraw para eu usar no vídeo","testar"),
 ("penpot/penpot","Penpot","Imagem e recorte","Ferramenta de design aberta, parecida com o Figma. Licença MPL-2.0.","Monta o layout desta capa no Penpot","testar"),
 ("google-ai-edge/mediapipe","MediaPipe","Imagem e recorte","Acha rosto, mãos e corpo no vídeo. Bom para enquadrar e prender um gráfico na pessoa. Licença Apache-2.0.","Usa o MediaPipe para manter meu rosto no centro do corte vertical","testar"),
 ("facebookresearch/audiocraft","AudioCraft","Áudio e fala","Gera música e efeito sonoro no computador. O código é MIT, mas os modelos prontos têm licença própria: conferir antes de anúncio.","Gera um som de passagem no AudioCraft para teste","avaliar"),
 ("openai/whisper","Whisper","Áudio e fala","Transcrição da fala no próprio computador, em português. Licença MIT.","Transcreve este vídeo com o Whisper","testar"),
 ("ml-explore/mlx-examples","MLX Whisper","Áudio e fala","Whisper acelerado para Mac com chip da Apple. Licença MIT.","Transcreve com o MLX Whisper, palavra por palavra","testar"),
 ("librosa/librosa","librosa","Áudio e fala","Acha a batida da música para o corte entrar no tempo. Licença ISC.","Marca as batidas desta trilha e corta em cima delas","testar"),
 ("Vanilagy/mediabunny","Mediabunny","Edição","Lê, grava e converte vídeo e áudio direto no navegador. Licença MPL-2.0.","Exporta esta animação em MP4 pelo navegador com o Mediabunny","testar"),
 ("digitalsamba/agent-video-toolkit","Agent Video Toolkit","Claude","Conjunto de skills, comandos e modelos para o Claude Code criar vídeo. Antes se chamava claude-code-video-toolkit. Licença MIT.","Vê o que este kit tem que ainda não temos","avaliar"),
 ("bradautomates/claude-video","claude-video (watch)","Claude","Origem da skill watch: o Claude assiste a um vídeo por quadros e transcrição. Licença MIT.","Assiste este vídeo e me diz como foi editado","em uso"),
 ("remotion-dev/skills","Skills do Remotion","Claude","Skills oficiais que ensinam o Claude a usar o Remotion. Sem licença declarada no repositório; o Remotion tem a própria.","Usa as skills do Remotion neste projeto","em uso"),
 ("VoltAgent/awesome-design-md","Awesome DESIGN.md","Coleções","Coleção de manuais visuais de sites conhecidos em formato que o Claude lê. Licença MIT.","Procura um DESIGN.md com cara de produto de tecnologia","em uso"),
 ("pkt-lab/svg-diagram","svg-diagram","Claude","Skill de diagrama e fluxograma em SVG para imagem de apoio. Licença MIT.","Faz o diagrama deste processo em SVG","em uso"),
 ("LottieFiles/motion-design-skill","Motion Design Skill","Claude","Ensina tempo, aceleração e os 12 princípios de animação ao Claude. Licença MIT.","Revisa o movimento desta cena com a motion design skill","testar"),
 ("motiondivision/ai-kit","Motion AI Kit","Claude","Regras de mola e revisão de movimento para a biblioteca Motion. Sem licença declarada.","Lê o ai-kit e me diz o que vale usar","avaliar"),
 ("scenario-labs/blender-plugin","Scenario para Blender","3D","Liga o Claude ao Blender para montar cena, material e câmera. Pede conta no Scenario, que tem plano pago. Licença GPL-3.0.","Avalia se vale usar o Scenario no Blender","avaliar"),
 ("pmndrs/react-three-rapier","React Three Rapier","3D","Física de queda, colisão e peso em cena 3D com React. Licença MIT.","Faz as letras caírem e baterem no chão","testar"),
 ("pmndrs/react-postprocessing","React Postprocessing","3D","Brilho, desfoque de profundidade e cara de filme por cima da cena 3D. Licença MIT.","Põe acabamento de cinema nesta cena 3D","testar"),
 ("Alchemist0823/three.quarks","three.quarks","3D","Partículas de fumaça, faísca, rastro e explosão em three.js. Licença MIT.","Coloca faíscas quando o logo bate","testar"),
 ("cocopon/tweakpane","Tweakpane","Animação web","Painel de controles para mexer na cena ao vivo sem pedir de novo. Licença MIT.","Põe um painel para eu ajustar velocidade e cor","testar"),
 ("robonuggets/marp-slides","Marp Slides","Claude","Origem da skill marp-slides: apresentação com gráfico, tema e animação. Sem licença declarada no repositório.","Transforma este roteiro em slides","em uso"),
 ("greensock/GSAP","GSAP","Animação web","Linha do tempo de animação para HTML e SVG. Gratuito, com licença própria.","Anima esta sequência com GSAP","testar"),
]

NOVIDADES += [
 ("dez-repositorios","10 repositórios de criação","Fluxo para testar","Lista do noisyb0y1 com ferramentas gratuitas que o Claude consegue operar: Blender, Godot, three.js, Remotion, Manim, FFmpeg, Excalidraw, Penpot, MediaPipe e AudioCraft. Todas estão em Ferramentas e GitHub.","escolher a ferramenta certa para cada cena","Leia o meu roteiro e diga qual destas ferramentas serve para cada cena: Blender, Godot, three.js, Remotion, Manim, FFmpeg, Excalidraw, Penpot, MediaPipe ou AudioCraft. Explique em uma linha cada escolha.","https://x.com/noisyb0y1/status/2135157791618748452"),
 ("pedido-com-pronto","Pedido com definição de pronto","Fluxo para testar","Ideia do guia de Opus 5.6 do noisyb0y1: dizer no pedido o objetivo, como conferir, as regras e quanto tempo gastar.","todo pedido grande de vídeo","Objetivo: [o que o vídeo precisa causar]. Pronto quando: [o que tem que estar certo]. Confira: [quadros, volume e legenda]. Regras: [o que não pode]. Limite: [tempo ou número de versões].","https://x.com/noisyb0y1/status/2135145396716372018"),
 ("segunda-revisao","Segunda revisão com limite","Fluxo para testar","Também do guia do noisyb0y1: pedir que o Claude revise o próprio trabalho com olhar novo, no máximo duas rodadas.","antes de entregar o render","Revise este vídeo como se outra pessoa tivesse feito. Liste os erros com o tempo exato, corrija e repita no máximo mais uma vez.","https://x.com/noisyb0y1/status/2135145396716372018"),
]
