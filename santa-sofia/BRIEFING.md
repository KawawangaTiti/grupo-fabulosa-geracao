# Site 3 — Casa de Repouso Santa Sofia (Grupo Fabulosa Geração)

Briefing do cliente (09/12/2026): "Exactamente ao mesmo [que o SAD]. Mas no site quem somos entra o vídeo. Mas sem recrutamento.
Testemunhos (inserir também no promo e diretrizes do SAD)." + documento "BRIEFING 03 — CASA DE REPOUSO SANTA SOFIA":
1. Menu: Home, Sobre Nós, Serviços, Galeria, Testemunhos, Contacte-nos. SEM Recrutamento. Mesmo cabeçalho/tipografia/navegação do SAD.
2. Home = estrutura do SAD: hero foto/vídeo, título "Casa de Repouso Santa Sofia", apresentação, botão «Conheça a Santa Sofia»,
   apresentação institucional, serviços, galeria, testemunhos, botão de contacto.
3. Sobre Nós: vídeo institucional em destaque (reproduz na página), descrição da residência, missão, visão, valores.
4. Serviços: mesmo carrossel do SAD com os serviços reais (foto, título, descrição, mais informação). Confirmar serviços.
5. Galeria: instalações, quartos, espaços comuns, atividades, equipa, momentos especiais.
6. Testemunhos (secção nova): cartões, nome autorizado, foto opcional, texto, carrossel na home. Só testemunhos reais e autorizados.
   Também acrescentar ao SAD (secção na home + área própria).
7. Contacte-nos: igual ao SAD (nome, email, telefone, assunto, mensagem, consentimento, telefones, morada, mapa).
8. Rodapé/funcionalidades = SAD: WhatsApp, Livro de Reclamações, Canal de Denúncias, Cumprimento Normativo, Segurança Social/licença,
   Privacidade, Cookies, SEO, painel de administração, responsivo, preparação HubSpot.
9. (secção 9 não recebida — pedir ao cliente)
10. Diretriz: estrutura-base reutilizável (SAD) para todos os sites → por isso este site usa os componentes do SAD.

## Como está feito
- Gerador: `python build_ss.py` (usa ../apoio-domiciliario/sad_sections.py, sad.css e sad.js; cores próprias em ss.css).
- Proposta A = index.html (slideshow com legendas). Proposta B = opcao-b.html (vídeo real da casa em fundo).
- Logótipo: retirado do site atual (santasofia.pt/_images/logo.png) — escudo ciano #1AC0E2 + texto #157280. Pedir versão oficial/vetorial.
- Vídeo institucional: o vídeo que está na home do site atual (Sequence02_1.mp4, 183 MB) comprimido para assets/video/santa-sofia.mp4 (7 MB).
  hero-loop.mp4 = excerto sem som (4–43 s) para o fundo da Proposta B.
- Fotos: 7 reais da sessão fotográfica (ss-*), 1 do site atual (equipa na sala) e 17 imagens tiradas do vídeo (ssv-*: quartos, wc, corredor,
  elevador, jardim, fisioterapia, consulta, vista...). As 3 fotos do site atual que são de banco de imagens NÃO foram usadas.
- Textos baseados no site atual: +40 anos, nova gerência desde 2021, 3 pisos, 2 salas, quartos duplos/triplos, elevador, jardim com relva,
  equipa com +15 anos de experiência, missão/visão/valores, lista de serviços, Alvará nº 14/2011.

## Recebido do cliente (09/12/2026, 2.ª entrega)
- Logótipo oficial (círculo ciano com escudo + "Grupo Fabulosa Geração / Santa Sofia") → assets/logo-santa-sofia-oficial.png, usado no rodapé.
- Foto da equipa completa no jardim → ss-equipa-jardim (secção Equipa, galeria, Sobre Nós).
- Foto de um abraço → ss-abraco (Testemunhos, slideshow, galeria).
- Foto da equipa na sala (já tínhamos, do site atual).

## Otimização mobile + Visita guiada (09/12/2026)
- VISITA GUIADA (tour.js, assets/tour/): 9 clipes reais cortados do vídeo institucional, em formato "stories" (bolinhas + leitor em
  ecrã inteiro com barras de progresso, toque/deslizar, pausa ao manter o dedo, cartão final "Marcar visita"). Na home A, B e Sobre Nós.
- Barra fixa no telemóvel: Ligar · WhatsApp · Marcar visita (aparece depois do topo).
- Fotos responsivas (telemóvel descarrega a versão leve): home 3,3 MB → 1,3 MB. Vídeo de fundo da B: versão de 1 MB no telemóvel,
  não arranca em poupança de dados. Galeria ampliada: deslizar para mudar de foto / para baixo para fechar (também no SAD).

## Dinâmica subtil + tablet (09/12/2026)
- Topo de cada página entra suavemente (uma vez). Todas as secções aparecem com o mesmo efeito leve ao descer (só Santa Sofia).
- Rede de segurança: nada fica invisível (faixas horizontais, fim de página). "Reduzir movimento" = tudo parado.
- Tablet 761–1000px: menu compacto numa linha. Ícone Instagram da B corrigido (também SAD B).
- Vídeo de fundo da B agora começa na rua (sem o logótipo antigo); imagem de espera limpa.

## PENDENTE — pedir ao cliente
- Logótipo em vetorial (SVG/PDF), se existir. Mais fotos, sobretudo quartos e atividades em boa resolução.
- Email oficial: o site atual mostra santasofia@gfg.pt e casaderepousostasofia@gmail.com — qual usar? (provisório: santasofia@gfg.pt)
- Testemunhos REAIS e autorizados (os atuais são exemplos ilustrativos, assinalados no site).
- Confirmar lista final de serviços e textos (ex.: Terapia Assistida por Animais — sem foto própria).
- Instagram (se existir); Canal de Denúncias; Programa de Cumprimento Normativo; secção 9 do briefing.
- Técnico: serviço de formulários (endpoint), painel de administração, HubSpot.
