# -*- coding: utf-8 -*-
"""Gera as páginas do site da Casa de Repouso Santa Sofia (Grupo Fabulosa Geração).
Reutiliza a estrutura-base do site do Apoio Domiciliário (../apoio-domiciliario):
mesmos componentes (sad_sections.py), mesmo CSS (sad.css) e JS (sad.js); aqui só mudam
dados, textos, fotos e cores (ss.css).
Editar CONFIG / SERVICOS / TESTEMUNHOS e correr:  python build_ss.py"""
import sys
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "apoio-domiciliario"))
import sad_sections as base
from sad_sections import make, ico, testemunhos, testemunhos_page, STAR, responsive

IMG = "../assets/img/real/"
SAD = "../apoio-domiciliario/"

CONFIG = {
    "sub": "Santa Sofia",
    "inst": "Casa de Repouso Santa Sofia",
    "tel1": ("213 529 212", "+351213529212"),
    "tel2": ("936 054 233", "+351936054233"),
    "email": "santasofia@gfg.pt",               # A CONFIRMAR — o site atual mostra também casaderepousostasofia@gmail.com
    "morada": "Rua Alves Torgo, nº 14 – r/c Dto.<br />1000-033 Lisboa",
    "mapa": "Rua Alves Torgo 14, 1000-033 Lisboa",
    "whatsapp": "351936054233",
    "wa_msg": "Olá, gostaria de obter informações sobre a Casa de Repouso Santa Sofia.",
    "facebook": "https://www.facebook.com/casaderepousostasofia",
    "instagram": "#",   # PENDENTE
    "alvara": "Alvará nº 14/2011",
    "video": "assets/video/santa-sofia.mp4",   # vídeo institucional (do site atual, comprimido) — ou link YouTube
    "endpoint_contacto": "",     # ex.: https://formspree.io/f/XXXX  (vazio = modo demonstração)
    "endpoint_testemunhos": "",
}
C = CONFIG

SERVICOS = [
    # (id, nº, título, resumo, imagem, posição, descrição longa, pontos)
    ("alojamento", "01", "Alojamento Permanente e Temporário",
     "Uma casa para viver com conforto — em permanência ou por períodos de descanso, convalescença ou férias da família.",
     "ssv-quarto-2", "center 50%",
     "Acolhemos residentes em permanência ou por períodos temporários: recuperação após cirurgia, convalescença, reabilitação ou simplesmente para dar descanso ao cuidador familiar.",
     ["Quartos duplos e triplos, com luz natural", "Estadias permanentes ou temporárias", "Acolhimento e integração personalizados", "Elevador e acessos adaptados"]),
    ("medico-enfermagem", "02", "Serviço Médico e de Enfermagem",
     "Acompanhamento médico regular e enfermagem presente, para cuidar da saúde com segurança.",
     "ssv-consulta", "center 40%",
     "A saúde de cada residente é acompanhada de perto por médico e equipa de enfermagem, em articulação com a família e com os serviços de saúde.",
     ["Consultas médicas regulares", "Cuidados de enfermagem e tratamentos", "Vigilância de sinais vitais", "Articulação com hospitais e centros de saúde"]),
    ("fisioterapia", "03", "Fisioterapia",
     "Reabilitação e manutenção da mobilidade, do equilíbrio e da autonomia.",
     "ssv-fisioterapia", "center 35%",
     "Planos de fisioterapia individuais para recuperar ou manter capacidades, prevenir quedas e promover o bem-estar físico.",
     ["Avaliação e plano individual", "Reabilitação pós-cirúrgica e pós-internamento", "Treino de marcha e equilíbrio", "Mobilizações a residentes acamados"]),
    ("animacao", "04", "Animação Sociocultural",
     "Atividades, festas e convívio que dão alegria e sentido a cada dia.",
     "ssv-jardim", "center 45%",
     "Um plano de atividades variado — exercício, música, jogos, trabalhos manuais, datas festivas e passeios — pensado para estimular e divertir.",
     ["Estimulação cognitiva e motora", "Música, jogos e trabalhos manuais", "Festas e datas especiais", "Convívio com as famílias"]),
    ("terapia-animais", "05", "Terapia Assistida por Animais",
     "Sessões com animais treinados que trazem calma, afeto e estímulo.",
     "ssv-jardim-residente", "center 35%",
     "A presença de animais treinados, com acompanhamento técnico, ajuda a reduzir a ansiedade, estimula a comunicação e traz momentos de enorme ternura.",
     ["Sessões regulares e acompanhadas", "Estímulo sensorial e emocional", "Redução da ansiedade e da solidão", "Momentos de afeto e alegria"]),
    ("higiene-conforto", "06", "Higiene e Conforto Pessoal",
     "Cuidados de higiene prestados com respeito, discrição e dignidade.",
     "ss-carinho", "center 30%",
     "Apoio na higiene diária, no vestir e no conforto, sempre com respeito pela privacidade e pelos hábitos de cada pessoa.",
     ["Higiene pessoal e banho assistido", "Apoio no vestir", "Cuidados com a pele e posicionamentos", "Tratamento de roupa"]),
    ("vida-diaria", "07", "Apoio nas Atividades da Vida Diária",
     "Ajuda no dia a dia — da mobilidade às rotinas — promovendo a autonomia possível.",
     "ss-passeio", "center 30%",
     "A equipa acompanha cada residente nas rotinas do dia, incentivando a autonomia e garantindo segurança em cada gesto.",
     ["Apoio na mobilidade e transferências", "Acompanhamento nas rotinas", "Incentivo à autonomia", "Acompanhamento a consultas"]),
    ("refeicoes", "08", "Confeção Própria e Refeições",
     "Refeições confecionadas na casa, equilibradas e adaptadas a cada residente.",
     "ss-refeicao", "center 35%",
     "As refeições são preparadas na nossa cozinha, com ementas variadas e dietas adaptadas, e servidas com o apoio de que cada pessoa precisa.",
     ["Cozinha própria", "Dietas adaptadas (diabetes, disfagia, etc.)", "Apoio e acompanhamento às refeições", "Hidratação vigiada"]),
    ("farmacia", "09", "Farmácia e Medicação",
     "Gestão segura da medicação, sem preocupações para a família.",
     "fg-maos", "center 40%",
     "Tratamos da aquisição, preparação e administração da medicação de cada residente, de acordo com a prescrição médica.",
     ["Preparação e administração da medicação", "Articulação com a farmácia", "Registo e controlo rigorosos", "Informação regular à família"]),
]
base.SVC_ICON.update({"alojamento": "home", "medico-enfermagem": "medico", "fisioterapia": "fisioterapia", "animacao": "music",
                      "terapia-animais": "paw", "higiene-conforto": "higiene", "vida-diaria": "hand", "refeicoes": "nutricao", "farmacia": "medicacao"})
SVC_ICON = base.SVC_ICON

# Testemunhos — EXEMPLOS ILUSTRATIVOS: substituir por testemunhos reais e autorizados (texto, nome, relação, foto opcional)
TESTEMUNHOS = [
    ("Desde o primeiro dia sentimos que a nossa mãe estava em boas mãos. É uma casa a sério, com pessoas que gostam do que fazem.", "Isabel F.", "Filha de residente"),
    ("A equipa conhece cada residente pelo nome, pelos gostos e pelas manias. Isso, para nós, vale tudo.", "Jorge P.", "Filho de residente"),
    ("Depois da cirurgia, o meu pai ficou cá uns meses a recuperar. Voltou para casa mais forte e cheio de saudades.", "Marta R.", "Familiar de residente"),
    ("Gosto do jardim, das festas e das minhas amigas da sala. Aqui não me sinto sozinha.", "D. Lurdes", "Residente"),
    ("Somos sempre bem recebidos e informados de tudo. Há carinho em cada pormenor.", "Helena S.", "Neta de residente"),
    ("Profissionais, atentos e muito humanos. Recomendo a Santa Sofia sem hesitar.", "António M.", "Familiar de residente"),
]

NAV = [
    ("index.html", "Home", []),
    ("sobre.html", "Sobre Nós", [("sobre.html#video", "Vídeo institucional"), ("sobre.html#quem-somos", "Quem Somos"), ("sobre.html#missao", "Missão, Visão e Valores"), ("sobre.html#a-casa", "A Casa"), ("sobre.html#equipa", "A Equipa")]),
    ("servicos.html", "Serviços", [("servicos.html#" + s[0], s[2]) for s in SERVICOS]),
    ("galeria.html", "Galeria", []),
    ("testemunhos.html", "Testemunhos", []),
    ("contactos.html", "Contacte-nos", []),
]

ICON_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
ICON_WA = '<svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor"><path d="M16.004 0h-.008C7.174 0 0 7.176 0 16c0 3.49 1.125 6.73 3.04 9.37L1.05 31.3l6.14-1.962A15.9 15.9 0 0 0 16.004 32C24.83 32 32 24.822 32 16S24.83 0 16.004 0zm9.31 22.597c-.386 1.09-1.92 1.994-3.144 2.258-.836.178-1.93.32-5.61-1.205-4.71-1.95-7.744-6.737-7.98-7.048-.227-.31-1.906-2.54-1.906-4.846s1.21-3.44 1.64-3.910c.353-.388.94-.565 1.5-.565.182 0 .345.01.49.017.43.018.646.044.93.724.354.84 1.205 2.91 1.306 3.12.103.21.172.456.034.766-.13.31-.244.448-.456.69-.212.243-.4.43-.612.69-.195.23-.414.48-.17.9.244.42 1.084 1.787 2.327 2.894 1.606 1.43 2.923 1.874 3.396 2.085.353.157.772.122 1.05-.183.353-.388.788-1.030 1.230-1.662.31-.45.704-.505 1.110-.353.42.152 2.655 1.252 3.108 1.478.453.226.754.336.867.525.11.19.11 1.090-.276 2.180z"/></svg>'
ICON_FB = '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.4H7.7V14h2.7v8z"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'

S = make(C, SERVICOS, IMG)
carousel = S["carousel"]
TEL = lambda t: f'<a href="tel:{t[1]}">{t[0]}</a>'
WA = lambda msg=None: f"https://wa.me/{C['whatsapp']}?text={quote(msg or C['wa_msg'])}"
CONSENT = 'Autorizo o tratamento dos meus dados pessoais para {fim}, nos termos da <a href="privacidade.html" style="text-decoration:underline">Política de Privacidade</a> (RGPD).'
HONEYPOT = '<label class="hp" aria-hidden="true">Não preencher<input type="text" name="_gotcha" tabindex="-1" autocomplete="off" /></label>'
SITE = "Casa de Repouso Santa Sofia | Grupo Fabulosa Geração"


def head(title, desc, og_img, prop_b=False):
    b = f'\n  <link rel="stylesheet" href="../opcao-b/styles-b.css" />' if prop_b else ""
    return f"""<!DOCTYPE html>
<html lang="pt">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="https://kawawangatiti.github.io/grupo-fabulosa-geracao/assets/img/real/{og_img}.jpg" />
  <meta property="og:locale" content="pt_PT" />
  <meta name="theme-color" content="#157280" />
  <link rel="icon" type="image/png" href="assets/favicon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../styles.css" />{b}
  <link rel="stylesheet" href="{SAD}sad.css" />
  <link rel="stylesheet" href="ss.css" />
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"NursingHome","name":"{C['inst']}","parentOrganization":"Grupo Fabulosa Geração","telephone":"{C['tel1'][1]}","email":"{C['email']}","address":{{"@type":"PostalAddress","streetAddress":"Rua Alves Torgo, nº 14 – r/c Dto.","postalCode":"1000-033","addressLocality":"Lisboa","addressCountry":"PT"}}}}</script>
</head>
<body class="site-ss{' prop-b' if prop_b else ''}">
"""


def header(active, home="index.html", light=False):
    items = []
    for href, label, sub in NAV:
        if href == "index.html": href = home
        cls = "nav__link" + (" is-active" if href == active else "") + (" nav__cta" if href == "contactos.html" else "")
        if sub:
            subs = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in sub)
            items.append(f'<li class="has-sub"><a href="{href}" class="{cls}">{label} <i class="caret"></i></a><ul class="submenu"><li><a href="{href}"><strong>{label}</strong></a></li>{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{href}" class="{cls}">{label}</a></li>')
    return f"""
  <div class="topbar{' topbar--light' if light else ''}">
    <div class="container topbar__inner">
      <div class="topbar__contacts">{TEL(C['tel1'])}<span class="sep">·</span>{TEL(C['tel2'])}<span class="sep">·</span><a href="mailto:{C['email']}">{C['email']}</a></div>
      <div class="topbar__social">
        <span class="topbar__umbrella"><a href="../index.html">Grupo Fabulosa Geração</a></span>
        <a href="{C['facebook']}" aria-label="Facebook" target="_blank" rel="noopener">{ICON_FB}</a><a href="{C['instagram']}" aria-label="Instagram">{ICON_IG}</a>
      </div>
    </div>
  </div>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="{home}" class="brand" aria-label="Grupo Fabulosa Geração — Casa de Repouso Santa Sofia — início">
        <img src="assets/ss-simbolo.png" alt="" class="brand__mark" />
        <span class="brand__name">Grupo Fabulosa<br />Geração<small>{C['sub']}</small></span>
      </a>
      <a class="header-call" href="tel:{C['tel2'][1]}" aria-label="Ligar para o {C['tel2'][0]}">{ICON_PHONE}<span>Ligar</span></a>
      <button class="nav-toggle" id="navToggle" aria-label="Abrir menu" aria-expanded="false"><span></span><span></span><span></span></button>
      <nav class="nav" id="nav" aria-label="Menu principal">
        <ul class="nav__list">
          {''.join(items)}
        </ul>
      </nav>
    </div>
  </header>
"""


SS_FOTOS = ["ss-equipa-jardim", "ssv-quarto-2", "ss-abraco", "ss-carinho", "ssv-jardim", "ss-convivio", "ssv-fisioterapia", "ss-refeicao", "ss-retrato", "ssv-vista"]
FOOT_GAL = '<div class="foot-gallery">' + "".join(f'<a href="galeria.html"><img src="{IMG}{f}-sm.jpg" alt="" loading="lazy" /></a>' for f in SS_FOTOS[:8]) + '</div>'


def footer(of=False, tour_on=False):
    quick = "".join(f'<a href="{h}">{l}</a>' for h, l, _ in NAV)
    svcs = "".join(f'<a href="servicos.html#{s[0]}">{s[2]}</a>' for s in SERVICOS[:4])
    return f"""
  <footer class="footer{' footer--of' if of else ''}">
    <div class="container footer__inner">
      <div class="footer__brand">
        <img src="assets/ss-logo-circulo.png" alt="Grupo Fabulosa Geração — Casa de Repouso Santa Sofia" />
        <p>Uma casa no coração de Lisboa, com cuidados 24 horas. Conheça também o <a href="../index.html" style="text-decoration:underline">Grupo Fabulosa Geração</a>.</p>
      </div>
      <div class="footer__col"><h4>Navegação</h4>{quick}</div>
      <div class="footer__col"><h4>{'Galeria' if of else 'Serviços'}</h4>{FOOT_GAL if of else svcs + '<a href="servicos.html">Todos os serviços →</a>'}</div>
      <div class="footer__col">
        <h4>Contactos</h4>
        <span>{C['morada']}</span>
        {TEL(C['tel1'])}{TEL(C['tel2'])}
        <a href="mailto:{C['email']}">{C['email']}</a>
        <p class="footer__ids">Estabelecimento licenciado pelo Instituto da Segurança Social, I.P.<br />{C['alvara']}</p>
      </div>
    </div>
    <div class="container footer__legal">
      <a href="privacidade.html">Política de Privacidade</a>
      <a href="cookies.html">Política de Cookies</a>
      <a href="https://www.livroreclamacoes.pt" target="_blank" rel="noopener">Livro de Reclamações</a>
      <a href="informacao-legal.html#canal-denuncias">Canal de Denúncias</a>
      <a href="informacao-legal.html#cumprimento-normativo">Programa de Cumprimento Normativo</a>
      <a href="informacao-legal.html#seguranca-social">Segurança Social</a>
    </div>
    <div class="footer__bar"><div class="container">© <span id="year"></span> Grupo Fabulosa Geração — Casa de Repouso Santa Sofia</div></div>
  </footer>

  <a class="wa-float" href="{WA()}" target="_blank" rel="noopener" aria-label="Falar connosco no WhatsApp">{ICON_WA}</a>

  <nav class="mbar" aria-label="Contacto rápido">
    <a href="tel:{C['tel2'][1]}">{ico('phone')}<span>Ligar</span></a>
    <a href="{WA()}" target="_blank" rel="noopener" class="mbar__wa">{ICON_WA}<span>WhatsApp</span></a>
    <a href="contactos.html?assunto=Marcar%20visita" class="mbar__go">{ico('calendar')}<span>Marcar visita</span></a>
  </nav>

  <div class="lightbox" id="lightbox" aria-hidden="true">
    <button class="lightbox__close" id="lbClose" aria-label="Fechar">&times;</button>
    <button class="lightbox__nav lightbox__prev" id="lbPrev" aria-label="Anterior">&#8249;</button>
    <figure class="lightbox__figure"><img id="lbImg" src="" alt="" /><figcaption class="lightbox__cap" id="lbCap"></figcaption></figure>
    <button class="lightbox__nav lightbox__next" id="lbNext" aria-label="Seguinte">&#8250;</button>
  </div>

  {TOUR_VIEWER if tour_on else ""}
  <script src="../script.js"></script>
  {'<script src="tour.js"></script>' if tour_on else ""}
  <script src="{SAD}sad.js"></script>
</body>
</html>
"""


def page_hero(kicker, title, text, img, pos="center"):
    return f"""
  <section class="inst-hero">
    <div class="inst-hero__media"><img src="{IMG}{img}.jpg" alt="" style="object-position:{pos}" /></div>
    <div class="inst-hero__ov"></div>
    <div class="container">
      <nav class="crumbs" aria-label="Estou em"><a href="index.html">Início</a><span>›</span>{kicker}</nav>
      <h1>{title}</h1>
      <p>{text}</p>
    </div>
    <svg class="inst-hero__wave" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path d="M0 80V40c240 30 480 40 720 20S1200 0 1440 30v50z"/></svg>
  </section>
"""


CTA = """
  <section class="cta-band">
    <div class="container">
      <h2>Venha conhecer a Santa Sofia</h2>
      <p>Marque uma visita e conheça a casa, a equipa e o nosso dia a dia. Teremos todo o gosto em recebê-lo.</p>
      <a href="contactos.html?assunto=Marcar%20visita" class="btn btn--light">Marcar visita</a>
    </div>
  </section>
"""

MISSAO = "Garantir a cada residente as condições necessárias ao seu bem-estar físico e emocional, através de cuidados humanizados, de excelência e centrados na pessoa."
VISAO = "Ser reconhecida como uma casa inovadora nos cuidados humanizados à pessoa idosa e dependente, assente na dignidade, no respeito, na inovação e na gentileza."
VALORES = ["Transparência", "Dignidade", "Respeito pela individualidade", "Conforto", "Respeito", "Alegria"]
PILLARS = f"""
      <div class="pillars" id="missao">
        <div class="pillar"><span class="pillar__kicker">Missão</span><p>{MISSAO}</p></div>
        <div class="pillar" id="visao"><span class="pillar__kicker">Visão</span><p>{VISAO}</p></div>
        <div class="pillar" id="valores"><span class="pillar__kicker">Valores</span><ul class="pillar__values">{''.join(f'<li>{v}</li>' for v in VALORES)}</ul></div>
      </div>"""

CASA = [("home", "3 pisos com elevador"), ("team", "2 salas de convívio"), ("check", "Quartos duplos e triplos"),
        ("companhia", "Jardim renovado com relva"), ("clock", "Cuidados 24 horas"), ("shield", "Licenciada pela Segurança Social")]
CASA_HTML = '<ul class="ss-feats">' + "".join(f'<li><span>{ico(i)}</span>{t}</li>' for i, t in CASA) + "</ul>"


TOUR = [
    ("rua", "A nossa rua", "No centro de Lisboa, junto a um dos bairros mais antigos da cidade."),
    ("quartos", "Os quartos", "Quartos duplos e triplos, com luz natural e o conforto de casa."),
    ("seguranca", "Pensada para a segurança", "Corredores com corrimão, casas de banho adaptadas e elevador."),
    ("jardim", "O jardim", "Um jardim renovado, com relva, para festas e momentos ao ar livre."),
    ("fisioterapia", "Fisioterapia", "Exercício e reabilitação para manter a mobilidade e a autonomia."),
    ("atividades", "Atividades", "Desenho, conversa e convívio — cada dia com sentido."),
    ("cuidar", "Cuidar", "Atenção, carinho e acompanhamento de saúde, todos os dias."),
    ("equipa", "A equipa", "Pessoas que cuidam de pessoas, 24 horas por dia."),
    ("vista", "Vista sobre Lisboa", "Uma casa com alma, no coração da cidade."),
]


def tour(alt="", head=True):
    bubbles = "".join(f'''<button class="tour__b" type="button" data-tour-open="{k}" aria-label="Ver: {t}"><span class="tour__ring"><img src="assets/tour/{sid}.jpg" alt="" loading="lazy" /></span><small>{t}</small></button>''' for k, (sid, t, _) in enumerate(TOUR))
    data = "".join(f'<li data-src="assets/tour/{sid}.mp4" data-poster="assets/tour/{sid}.jpg" data-title="{t}" data-text="{d}"></li>' for sid, t, d in TOUR)
    h = f'''
      <div class="section__head section__head--center">
        <p class="eyebrow">Visita guiada</p>
        <h2 class="section__title">Entre e conheça a Santa Sofia</h2>
        <p class="section__lead">Imagens reais da nossa casa. Toque num espaço — ou comece a visita do início.</p>
      </div>''' if head else ""
    return f'''
  <section class="section tour {alt}" id="visita">
    <div class="container">{h}
      <div class="tour__row">{bubbles}</div>
      <p class="tour__cta"><button class="btn btn--primary" type="button" data-tour-open="0">{ico('play')} Começar a visita guiada</button></p>
      <ol class="tour__data" hidden>{data}</ol>
    </div>
  </section>'''


TOUR_VIEWER = """
  <div class="tv" id="tourViewer" role="dialog" aria-modal="true" aria-label="Visita guiada" hidden>
    <div class="tv__bg"></div>
    <div class="tv__stage">
      <div class="tv__bars"></div>
      <div class="tv__top"><img src="assets/ss-simbolo.png" alt="" /><b>Santa Sofia</b><span class="tv__count"></span>
        <button class="tv__btn tv__pause" type="button" aria-label="Pausar">❚❚</button><button class="tv__btn tv__close" type="button" aria-label="Fechar">&times;</button></div>
      <div class="tv__media"><video muted playsinline preload="auto"></video></div>
      <button class="tv__nav tv__prev" type="button" aria-label="Anterior"></button>
      <button class="tv__nav tv__next" type="button" aria-label="Seguinte"></button>
      <div class="tv__cap"><h3></h3><p></p></div>
      <div class="tv__end" hidden>
        <img src="assets/ss-logo-circulo.png" alt="" />
        <h3>Gostou do que viu?</h3>
        <p>Venha conhecer a Santa Sofia pessoalmente. Teremos todo o gosto em recebê-lo.</p>
        <a href="contactos.html?assunto=Marcar%20visita" class="btn btn--light">Marcar visita</a>
        <button class="tv__again" type="button">↺ Ver outra vez</button>
      </div>
      <p class="tv__hint">Toque para avançar · deslize para baixo para fechar</p>
    </div>
  </div>
"""


def hero_card():
    return f"""
        <aside class="hero-card" aria-label="Contacto rápido">
          <p class="hero-card__t">Quer conhecer a Santa Sofia?</p>
          <p class="hero-card__s">Fale connosco ou venha visitar-nos — sem compromisso.</p>
          <a class="hero-card__row" href="tel:{C['tel2'][1]}"><span>{ico('phone')}</span><b>Ligar agora<small>{C['tel2'][0]}</small></b></a>
          <a class="hero-card__row" href="{WA()}" target="_blank" rel="noopener"><span>{ico('chat')}</span><b>WhatsApp<small>Resposta por mensagem</small></b></a>
          <a class="hero-card__row" href="contactos.html?assunto=Marcar%20visita"><span>{ico('calendar')}</span><b>Marcar visita<small>Conheça a casa e a equipa</small></b></a>
        </aside>"""


def steps(alt=""):
    st = [("chat", "Primeiro contacto", "Ligue, envie mensagem ou preencha o formulário. Explicamos tudo."),
          ("home", "Visita à casa", "Venha conhecer os espaços, a equipa e o nosso dia a dia."),
          ("plan", "Avaliação", "Conhecemos a pessoa, a sua saúde, hábitos e preferências."),
          ("companhia", "Acolhimento", "Preparamos uma integração tranquila, com a família sempre por perto.")]
    items = "".join(f'<li class="step"><span class="step__ico">{ico(i)}</span><span class="step__n">0{k+1}</span><h3>{t}</h3><p>{d}</p></li>' for k, (i, t, d) in enumerate(st))
    return f"""
  <section class="section {alt}" id="como-funciona">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Admissão</p>
        <h2 class="section__title">Como chegar até nós</h2>
        <p class="section__lead">Quatro passos simples para uma mudança serena e bem acompanhada.</p>
      </div>
      <ol class="steps" data-animate>{items}</ol>
    </div>
  </section>"""


def faq(alt=""):
    qs = [("Onde fica a Casa de Repouso Santa Sofia?", "No centro de Lisboa, na Rua Alves Torgo, nº 14, junto a um dos bairros mais antigos da cidade, com bons acessos e transportes."),
          ("Aceitam estadias temporárias?", "Sim. Além do alojamento permanente, acolhemos residentes por períodos temporários — convalescença, recuperação após cirurgia, reabilitação ou descanso do cuidador."),
          ("Posso visitar a casa antes de decidir?", "Claro. Recomendamos mesmo uma visita: conhece os espaços, a equipa e o ambiente. Basta marcar pelo telefone, WhatsApp ou formulário."),
          ("Como funcionam as visitas da família?", "A família é sempre bem-vinda. Os horários de visita são flexíveis e combinados para respeitar o descanso e as rotinas dos residentes."),
          ("Há acompanhamento médico e de enfermagem?", "Sim. A casa tem serviço médico e de enfermagem, cuidados 24 horas e articulação com hospitais e centros de saúde."),
          ("A casa está licenciada?", f"Sim. A Casa de Repouso Santa Sofia é licenciada pelo Instituto da Segurança Social, I.P. ({C['alvara']}).")]
    items = "".join(f'<details class="faq__item"><summary>{q}<i></i></summary><p>{a}</p></details>' for q, a in qs)
    return f"""
  <section class="section {alt}" id="faq">
    <div class="container faq">
      <div class="faq__head">
        <p class="eyebrow">Perguntas frequentes</p>
        <h2 class="section__title">Tem dúvidas? Respondemos.</h2>
        <p class="section__lead">Se não encontrar aqui a resposta, fale connosco.</p>
        <a href="contactos.html" class="btn btn--outline-ink">Fazer uma pergunta</a>
      </div>
      <div class="faq__list">{items}</div>
    </div>
  </section>"""


def video(eyebrow=True):
    src = C["video"]
    tag = "" if src else '<span class="video__tag">Brevemente</span>'
    return f"""
      <div class="video" data-video="{src}">
        <img src="{IMG}ss-equipa.jpg" alt="Equipa da Casa de Repouso Santa Sofia no jardim" loading="lazy" style="object-position:center 40%" />
        <div class="video__ov"></div>
        <button class="video__play" type="button" aria-label="Ver o vídeo institucional"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5l11 7-11 7z"/></svg></button>
        <p class="video__cap">Vídeo institucional · Santa Sofia {tag}</p>
        <span class="video__msg">O vídeo institucional vai ser publicado brevemente.</span>
      </div>"""


GAL = [
    ("ss-fachada", "instalacoes", "Fachada da Casa de Repouso Santa Sofia", "is-wide"),
    ("ss-equipa-jardim", "equipa", "A equipa da Santa Sofia", "is-tall"),
    ("ssv-quarto-2", "quartos", "Quarto duplo", ""),
    ("ssv-jardim", "espacos", "Festa no jardim", ""),
    ("ss-carinho", "momentos", "Momento de carinho", ""),
    ("ssv-vista", "instalacoes", "Vista sobre Lisboa", "is-wide"),
    ("ssv-fisioterapia", "atividades", "Fisioterapia", "is-tall"),
    ("ssv-quarto-1", "quartos", "Quarto", ""),
    ("ss-equipa", "equipa", "Equipa no jardim", "is-wide"),
    ("ss-convivio", "espacos", "Sala de convívio", ""),
    ("ssv-atividade", "atividades", "Atividade no quarto", ""),
    ("ss-passeio", "momentos", "Residente e cuidadora", "is-tall"),
    ("ss-abraco", "momentos", "Um abraço", "is-tall"),
    ("ss-retrato", "momentos", "Residente a sorrir", "is-tall"),
    ("ssv-wc", "quartos", "Casa de banho adaptada", ""),
    ("ssv-corredor", "instalacoes", "Corredor com corrimão", ""),
    ("ssv-carinho-2", "momentos", "Cuidado e proximidade", ""),
    ("ssv-jardim-residente", "espacos", "Jardim com relva", ""),
    ("ss-refeicao", "espacos", "Hora da refeição", "is-wide"),
    ("ssv-consulta", "atividades", "Acompanhamento médico", ""),
    ("ssv-equipa-hd", "equipa", "Equipa na sala de convívio", ""),
    ("ssv-sala", "espacos", "Sala de atividades", ""),
    ("ssv-elevador", "instalacoes", "Elevador", ""),
    ("ssv-gabinete", "equipa", "Gabinete de fisioterapia", ""),
]


def gal_items(fotos):
    return "".join(f'\n        <button class="gallery__item {cls}" data-cat="{cat}" data-inst="{alt}"><img src="{IMG}{f}-sm.jpg" data-full="{IMG}{f}.jpg" alt="{alt}" loading="lazy" /></button>' for f, cat, alt, cls in fotos)


GAL_FILTERS = """
      <div class="gallery-filters" data-filter-group="cat" role="group" aria-label="Filtrar por tema">
        <span class="gfilter-label">Tema</span>
        <button class="gfilter is-active" data-filter="all">Todas</button>
        <button class="gfilter" data-filter="instalacoes">Instalações</button>
        <button class="gfilter" data-filter="quartos">Quartos</button>
        <button class="gfilter" data-filter="espacos">Espaços comuns</button>
        <button class="gfilter" data-filter="atividades">Atividades</button>
        <button class="gfilter" data-filter="equipa">Equipa</button>
        <button class="gfilter" data-filter="momentos">Momentos especiais</button>
      </div>"""


def contact_block(alt="section--alt", h=380, page=False):
    assuntos = ["Pedido de informações", "Marcar visita", "Alojamento permanente", "Estadia temporária / convalescença", "Outro assunto"]
    opts = "".join(f"<option>{a}</option>" for a in assuntos)
    return f"""
  <section class="section {alt}" id="contactos">
    <div class="container contact">
      <div class="contact__info">
        <p class="eyebrow">Contacte-nos</p>
        <h2 class="section__title">{'Fale connosco' if page else 'Estamos aqui para ajudar'}</h2>
        <p class="section__lead">Esclareça dúvidas, peça informações ou marque uma visita à Santa Sofia.</p>
        <ul class="contact__list">
          <li><strong>Morada</strong>{C['morada']}</li>
          <li><strong>Telefones</strong>{TEL(C['tel1'])} · {TEL(C['tel2'])}</li>
          <li><strong>Email</strong><a href="mailto:{C['email']}">{C['email']}</a></li>
          <li><strong>WhatsApp</strong><a href="{WA()}" target="_blank" rel="noopener">Enviar mensagem →</a></li>
          {'<li><strong>Redes sociais</strong><a href="' + C['facebook'] + '" target="_blank" rel="noopener">Facebook</a></li>' if page else ''}
        </ul>
      </div>
      <form class="contact__form" data-sad-form data-endpoint="{C['endpoint_contacto']}" novalidate
            data-ok-title="Pedido enviado" data-ok-text="Obrigado pelo seu contacto! A nossa equipa irá responder-lhe com a maior brevidade possível.">
        <input type="hidden" name="_subject" value="Pedido de informação — Casa de Repouso Santa Sofia" />
        <label>Nome completo *<input type="text" name="nome" required autocomplete="name" /></label>
        <label>Email *<input type="email" name="email" required autocomplete="email" /></label>
        <label>Telefone<input type="tel" name="telefone" autocomplete="tel" /></label>
        <label>Assunto *<select name="assunto" id="assunto" required><option value="">Selecione</option>{opts}</select></label>
        <label>Mensagem *<textarea name="mensagem" rows="4" required></textarea></label>
        {HONEYPOT}
        <label class="consent"><input type="checkbox" name="consentimento" required /> <span>{CONSENT.format(fim="efeitos de resposta a este pedido")}</span></label>
        <button type="submit" class="btn btn--primary">Enviar pedido de informação</button>
      </form>
    </div>
    <div class="container">
      <div class="map">
        <iframe title="Localização — Casa de Repouso Santa Sofia" src="https://www.google.com/maps?q={quote(C['mapa'])}&output=embed" width="100%" height="{h}" style="border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </div>
  </section>"""


# ------------------------------------------------------------------ páginas

def p_index():
    faces = "".join(f'<figure><img src="{IMG}{f}-sm.jpg" alt="" loading="lazy" /></figure>' for f in ["ss-retrato", "ssv-jardim-residente", "ss-carinho", "ssv-fisioterapia", "ss-passeio", "ssv-carinho-2", "ss-equipa", "ssv-atividade", "ss-refeicao", "ssv-equipa-hd"])
    return head("Casa de Repouso Santa Sofia — Grupo Fabulosa Geração | Lisboa",
                "Casa de Repouso Santa Sofia, no centro de Lisboa: alojamento permanente e temporário, cuidados 24 horas, enfermagem, fisioterapia e animação. Grupo Fabulosa Geração.",
                "ss-equipa") + header("index.html") + f"""
  <!-- ===== HERO ===== -->
  <section class="hero" id="home">
    <div class="hero__media slides" data-slides data-captions>
      <img src="{IMG}ss-equipa.jpg" alt="Equipa da Casa de Repouso Santa Sofia no jardim" data-caption="A nossa equipa" style="object-position:50% 40%" />
      <img src="{IMG}ss-carinho.jpg" alt="Cuidadora abraça uma residente" data-caption="Carinho todos os dias" style="object-position:40% 30%" loading="lazy" />
      <img src="{IMG}ssv-jardim.jpg" alt="Festa no jardim" data-caption="O nosso jardim" style="object-position:50% 45%" loading="lazy" />
      <img src="{IMG}ssv-vista.jpg" alt="Vista sobre Lisboa" data-caption="No coração de Lisboa" style="object-position:50% 50%" loading="lazy" />
      <img src="{IMG}ss-abraco.jpg" alt="Abraço entre familiares" data-caption="As famílias sempre por perto" style="object-position:50% 32%" loading="lazy" />
      <img src="{IMG}ss-retrato.jpg" alt="Residente a sorrir" data-caption="Os nossos residentes" style="object-position:50% 30%" loading="lazy" />
    </div>
    <div class="hero__overlay"></div>
    <div class="container hero__grid">
      <div class="hero__content">
        <span class="hero__eyebrow">Grupo Fabulosa Geração · Lisboa</span>
        <h1 class="hero__title">Casa de Repouso <span class="hl">Santa Sofia</span></h1>
        <p class="hero__sub">Uma casa acolhedora no coração de Lisboa, com cuidados 24 horas e uma equipa que trata cada residente como família.</p>
        <div class="hero__actions">
          <a href="sobre.html" class="btn btn--light">Conheça a Santa Sofia</a>
          <a href="contactos.html?assunto=Marcar%20visita" class="btn btn--ghost">Marcar visita</a>
        </div>
      </div>
      {hero_card()}
    </div>
    <a href="#blocos" class="hero__scroll" aria-label="Ver mais">&#8595;</a>
  </section>

  <!-- ===== 3 BLOCOS ===== -->
  <section class="blocks" id="blocos">
    <div class="container blocks__grid" data-carousel>
      <a href="sobre.html" class="card">
        <div class="card__media"><img src="{IMG}ss-fachada-sm.jpg" alt="A casa" loading="lazy" /></div>
        <div class="card__body"><h3 class="card__title">Sobre Nós</h3><p class="card__text">Conheça a casa, a equipa e o nosso vídeo.</p><span class="card__link">Saber mais →</span></div>
      </a>
      <a href="servicos.html" class="card">
        <div class="card__media"><img src="{IMG}ss-refeicao-sm.jpg" alt="Os nossos serviços" loading="lazy" /></div>
        <div class="card__body"><h3 class="card__title">Os nossos serviços</h3><p class="card__text">Saúde, conforto e alegria em cada dia.</p><span class="card__link">Saber mais →</span></div>
      </a>
      <a href="testemunhos.html" class="card">
        <div class="card__media"><img src="{IMG}ss-abraco-sm.jpg" alt="Testemunhos" loading="lazy" style="object-position:center 35%" /></div>
        <div class="card__body"><h3 class="card__title">Testemunhos</h3><p class="card__text">O que dizem as famílias que nos conhecem.</p><span class="card__link">Saber mais →</span></div>
      </a>
    </div>
  </section>

  {tour()}

  <!-- ===== APRESENTAÇÃO ===== -->
  <section class="section" id="sobre">
    <div class="container">
      <div class="split" id="quem-somos">
        <div class="split__media">
          <img src="{IMG}ss-fachada.jpg" alt="Fachada da Casa de Repouso Santa Sofia" loading="lazy" data-parallax style="object-position:center 40%" />
          <div class="badge"><b data-count="40" data-prefix="+">+40</b><span>anos de história</span></div>
        </div>
        <div class="split__text">
          <p class="eyebrow">Quem Somos</p>
          <h2>Uma casa com mais de 40 anos de história</h2>
          <p>A <strong>Casa de Repouso Santa Sofia</strong> fica no centro de Lisboa, junto a um dos bairros mais antigos da cidade. Desde 2021 faz parte do <strong>Grupo Fabulosa Geração</strong>, que renovou a casa e o projeto de cuidados.</p>
          <p>Três pisos com elevador, duas salas de convívio, quartos com luz natural e um jardim renovado — com uma equipa experiente, presente 24 horas por dia.</p>
          <a href="sobre.html" class="btn btn--primary">Conheça a Santa Sofia</a>
        </div>
      </div>
      {PILLARS}
    </div>
  </section>

  <!-- ===== SERVIÇOS — CARROSSEL ===== -->
  <section class="section section--alt" id="servicos">
    <div class="container">
      <div class="section__head">
        <p class="eyebrow">Serviços</p>
        <h2 class="section__title">Os nossos serviços</h2>
        <p class="section__lead">Tudo o que é preciso para viver bem, num só lugar. Deslize ou use as setas.</p>
      </div>
      {carousel()}
    </div>
  </section>

  {steps()}

  <!-- ===== ROSTOS (faixa animada) ===== -->
  <section class="faces" aria-label="O dia a dia na Santa Sofia">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">O nosso dia a dia</p>
        <h2 class="section__title">Cada sorriso é a razão do que fazemos</h2>
        <p class="section__lead">Residentes, famílias e equipa — uma só casa.</p>
      </div>
    </div>
    <div class="faces__track"><div class="faces__row">{faces}</div></div>
  </section>

  {testemunhos(TESTEMUNHOS)}

  <!-- ===== EQUIPA ===== -->
  <section class="section section--warm" id="equipa">
    <div class="container split split--rev">
      <div class="split__media"><img src="{IMG}ss-equipa-jardim.jpg" alt="Equipa da Casa de Repouso Santa Sofia no jardim" loading="lazy" data-parallax style="object-position:center 30%" /></div>
      <div class="split__text">
        <p class="eyebrow">A nossa equipa</p>
        <h2>Pessoas que cuidam de pessoas</h2>
        <p>Médico, enfermeiros, fisioterapeuta, animadores e auxiliares com mais de 15 anos de experiência, que fazem da dedicação uma missão diária.</p>
        <p>Conhecem cada residente pelo nome, pelos gostos e pelas rotinas — porque cuidar bem começa por conhecer.</p>
        <a href="sobre.html#equipa" class="btn btn--primary">Conhecer a equipa</a>
      </div>
    </div>
  </section>

  <!-- ===== GALERIA ===== -->
  <section class="section" id="galeria">
    <div class="container">
      <div class="section__head">
        <p class="eyebrow">Galeria</p>
        <h2 class="section__title">A Santa Sofia por dentro</h2>
        <p class="section__lead">Espaços, atividades e momentos reais. Clique numa imagem para ampliar.</p>
      </div>
      {GAL_FILTERS}
      <div class="gallery" id="gallery">{gal_items(GAL)}
      </div>
      <p class="gallery-empty" id="galleryEmpty" hidden>Fotografias deste tema brevemente.</p>
    </div>
  </section>
  {CTA}
  {contact_block()}
""" + footer(tour_on=True)


def p_opcao_b():
    why = [("home", "Ambiente familiar", "Uma casa a sério, com espaços acolhedores, jardim e luz natural."),
           ("clock", "Cuidados 24 horas", "Médico, enfermagem e equipa presentes, todos os dias do ano."),
           ("shield", "Licenciada e segura", f"Licenciada pela Segurança Social ({C['alvara']}) e parte do Grupo Fabulosa Geração.")]
    why_html = "".join(f'<div class="why__item"><div class="why__ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)
    run = "".join(f'<button class="gallery__item" data-inst="Santa Sofia"><img src="{IMG}{f}-sm.jpg" data-full="{IMG}{f}.jpg" alt="Casa de Repouso Santa Sofia" loading="lazy" /></button>' for f in SS_FOTOS)
    return head("Casa de Repouso Santa Sofia — Grupo Fabulosa Geração", "Casa de Repouso Santa Sofia, no centro de Lisboa — Grupo Fabulosa Geração.", "ss-equipa", prop_b=True) + header("opcao-b.html", home="opcao-b.html", light=True) + f"""
  <section class="hero-of" id="home">
    <div class="hero-of__media hero-of__media--video">
      <video autoplay muted loop playsinline preload="metadata" poster="assets/video/hero-poster.jpg" aria-hidden="true" data-hero-video><source src="assets/video/hero-loop-m.mp4" type="video/mp4" media="(max-width: 760px)" /><source src="assets/video/hero-loop.mp4" type="video/mp4" /></video>
    </div>
    <div class="hero-of__ov"></div>
    <div class="hero-of__inner">
      <h1 class="hero-of__title">Santa Sofia</h1>
      <p class="hero-of__sub">Casa de Repouso · Grupo Fabulosa Geração</p>
      <div class="hero-of__actions">
        <a href="sobre.html" class="btn btn--light">Conheça a Santa Sofia</a>
        <a href="contactos.html?assunto=Marcar%20visita" class="btn btn--ghost">Marcar visita</a>
      </div>
    </div>
  </section>

  {tour("section--alt")}

  <section class="section" id="servicos">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Serviços</p>
        <h2 class="section__title">Tudo para viver bem, num só lugar</h2>
      </div>
      {carousel()}
    </div>
  </section>

  <section class="section section--alt" id="sobre">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Sobre Nós</p>
        <h2 class="section__title">Porquê a Santa Sofia</h2>
      </div>
      <div class="why">{why_html}</div>
    </div>
  </section>

  {testemunhos(TESTEMUNHOS)}

  <section class="cta-band">
    <div class="container">
      <h2>Marque uma visita</h2>
      <p>Venha conhecer a casa, a equipa e o nosso dia a dia. Teremos todo o gosto em recebê-lo.</p>
      <a href="contactos.html?assunto=Marcar%20visita" class="btn btn--light">Marcar visita</a>
    </div>
  </section>

  <section class="section" id="galeria">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Galeria</p>
        <h2 class="section__title">A Santa Sofia por dentro</h2>
        <p class="section__lead">Toque ou clique numa imagem para a ver em grande.</p>
      </div>
    </div>
    <div class="faces__track gal-run"><div class="faces__row" id="gallery">{run}</div></div>
    <p style="text-align:center;margin-top:10px"><a href="galeria.html" class="btn btn--outline-ink">Ver galeria completa</a></p>
  </section>

  <section class="news-band">
    <div class="container news-band__inner">
      <h2>Conheça-nos em vídeo</h2>
      <p>Veja o vídeo institucional da Casa de Repouso Santa Sofia e descubra como é o nosso dia a dia.</p>
      <a href="sobre.html#video" class="btn btn--light">Ver o vídeo</a>
    </div>
  </section>
  {contact_block("", 360)}
""" + footer(of=True, tour_on=True)


def p_sobre():
    return head("Sobre Nós — " + SITE, "Quem somos, vídeo institucional, missão, visão e valores da Casa de Repouso Santa Sofia.", "ss-fachada") + header("sobre.html") + page_hero(
        "Sobre Nós", "Uma casa com história, um cuidado com futuro", "Conheça a Casa de Repouso Santa Sofia, a nossa equipa e a forma como cuidamos.", "ss-fachada", "center 40%") + f"""
  <section class="section" id="video">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Quem Somos</p>
        <h2 class="section__title">Conheça a Santa Sofia</h2>
        <p class="section__lead">Carregue no botão para ver o nosso vídeo institucional.</p>
      </div>
      {video()}
    </div>
  </section>
  {tour("section--alt")}

  <section class="section section--alt" id="quem-somos">
    <div class="container split">
      <div class="split__media">
        <img src="{IMG}ss-fachada.jpg" alt="Fachada da Casa de Repouso Santa Sofia" loading="lazy" data-parallax style="object-position:center 40%" />
        <div class="badge"><b data-count="40" data-prefix="+">+40</b><span>anos de história</span></div>
      </div>
      <div class="split__text" id="a-casa">
        <p class="eyebrow">A residência</p>
        <h2>No coração de Lisboa, com alma de casa</h2>
        <p>Com mais de 40 anos de história e nova gerência desde 2021, a <strong>Casa de Repouso Santa Sofia</strong> integra o <strong>Grupo Fabulosa Geração</strong>, presente na região de Lisboa e Setúbal.</p>
        <p>Recebemos residentes em permanência ou por períodos temporários — convalescença, recuperação após cirurgia ou reabilitação — com um ambiente familiar e um cuidado centrado em cada pessoa.</p>
        {CASA_HTML}
      </div>
    </div>
  </section>

  <section class="section" id="espacos">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">A casa por dentro</p>
        <h2 class="section__title">Quartos e espaços</h2>
        <p class="section__lead">Clique numa imagem para ampliar.</p>
      </div>
      <div class="gallery" id="gallery">
        <button class="gallery__item is-wide" data-inst="Quarto duplo"><img src="{IMG}ssv-quarto-2-sm.jpg" data-full="{IMG}ssv-quarto-2.jpg" alt="Quarto duplo" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Quarto"><img src="{IMG}ssv-quarto-1-sm.jpg" data-full="{IMG}ssv-quarto-1.jpg" alt="Quarto" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Casa de banho adaptada"><img src="{IMG}ssv-wc-sm.jpg" data-full="{IMG}ssv-wc.jpg" alt="Casa de banho adaptada" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Jardim"><img src="{IMG}ssv-jardim-sm.jpg" data-full="{IMG}ssv-jardim.jpg" alt="Jardim" loading="lazy" /></button>
        <button class="gallery__item is-wide" data-inst="Vista sobre Lisboa"><img src="{IMG}ssv-vista-sm.jpg" data-full="{IMG}ssv-vista.jpg" alt="Vista sobre Lisboa" loading="lazy" /></button>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">O que nos move</p>
        <h2 class="section__title">Missão, Visão e Valores</h2>
      </div>
      {PILLARS}
    </div>
  </section>

  <section class="section section--warm" id="equipa">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">A Equipa</p>
        <h2 class="section__title">Pessoas que cuidam de pessoas</h2>
        <p class="section__lead">Uma equipa multidisciplinar com mais de 15 anos de experiência e formação contínua.</p>
      </div>
      <div class="chips" style="justify-content:center">
        <span>Direção técnica</span><span>Medicina</span><span>Enfermagem</span><span>Fisioterapia</span><span>Animação sociocultural</span><span>Auxiliares de ação direta</span><span>Cozinha</span>
      </div>
      <div class="gallery" style="margin-top:46px">
        <button class="gallery__item is-tall" data-inst="Equipa"><img src="{IMG}ss-equipa-jardim-sm.jpg" data-full="{IMG}ss-equipa-jardim.jpg" alt="A equipa da Santa Sofia" loading="lazy" /></button>
        <button class="gallery__item is-wide" data-inst="Equipa"><img src="{IMG}ss-equipa-sm.jpg" data-full="{IMG}ss-equipa.jpg" alt="Equipa no jardim" loading="lazy" /></button>
        <button class="gallery__item is-tall" data-inst="Equipa"><img src="{IMG}ss-passeio-sm.jpg" data-full="{IMG}ss-passeio.jpg" alt="Cuidadora com residente" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Equipa"><img src="{IMG}ssv-equipa-hd-sm.jpg" data-full="{IMG}ssv-equipa-hd.jpg" alt="Equipa na sala" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Equipa"><img src="{IMG}ss-carinho-sm.jpg" data-full="{IMG}ss-carinho.jpg" alt="Momento de carinho" loading="lazy" /></button>
      </div>
    </div>
  </section>
  {faq()}
""" + CTA + footer(tour_on=True)


def p_servicos():
    blocks = "".join(f"""
      <article class="svc-detail" id="{sid}">
        <div class="svc-detail__media"><img src="{IMG}{img}.jpg" alt="{t}" loading="lazy" style="object-position:{pos}" /></div>
        <div>
          <span class="svc-detail__n"><i>{ico(SVC_ICON[sid])}</i>{n}</span>
          <h2>{t}</h2>
          <p>{longd}</p>
          <ul>{''.join(f'<li>{x}</li>' for x in pts)}</ul>
          <a href="contactos.html?assunto={quote('Pedido de informações')}" class="btn btn--primary">Pedir informações</a>
        </div>
      </article>""" for sid, n, t, short, img, pos, longd, pts in SERVICOS)
    subnav = "".join(f'<a href="#{s[0]}">{ico(SVC_ICON[s[0]])}{s[2]}</a>' for s in SERVICOS)
    return head("Serviços — " + SITE, "Alojamento permanente e temporário, serviço médico e de enfermagem, fisioterapia, animação, terapia assistida por animais, refeições e mais.", "ss-refeicao") + header("servicos.html") + page_hero(
        "Serviços", "Cuidados completos, num só lugar", "Saúde, conforto e alegria — tudo o que é preciso para viver bem.", "ss-refeicao", "center 35%") + f"""
  <section class="section section--alt">
    <div class="container">
      <div class="section__head">
        <p class="eyebrow">Os nossos serviços</p>
        <h2 class="section__title">Conheça as nossas respostas</h2>
      </div>
      {carousel("#")}
    </div>
  </section>

  <nav class="svc-subnav" aria-label="Ir para o serviço"><div class="container">{subnav}</div></nav>
  <section class="section" style="padding-top:20px">
    <div class="container">{blocks}
    </div>
  </section>
""" + CTA + footer()


def p_galeria():
    return head("Galeria — " + SITE, "Fotografias da Casa de Repouso Santa Sofia: instalações, espaços comuns, atividades, equipa e momentos especiais.", "ss-convivio") + header("galeria.html") + page_hero(
        "Galeria", "A Santa Sofia por dentro", "Espaços, atividades e momentos do nosso dia a dia.", "ss-convivio", "center 40%") + f"""
  <section class="section">
    <div class="container">
      {GAL_FILTERS}
      <div class="gallery" id="gallery">{gal_items(GAL)}
      </div>
      <p class="gallery-empty" id="galleryEmpty" hidden>Fotografias deste tema brevemente.</p>
      <p class="form-note" style="text-align:center;margin-top:30px">Todas as fotografias são publicadas com autorização dos residentes e respeitando a sua privacidade.</p>
    </div>
  </section>
""" + CTA + footer()


def p_testemunhos():
    return head("Testemunhos — " + SITE, "O que dizem as famílias e os residentes da Casa de Repouso Santa Sofia.", "ss-carinho") + header("testemunhos.html") + page_hero(
        "Testemunhos", "O que dizem as famílias", "A confiança de quem nos conhece é o nosso maior orgulho.", "ss-abraco", "center 35%") + testemunhos_page(
        TESTEMUNHOS, IMG, C["endpoint_testemunhos"], CONSENT.format(fim="efeitos de gestão deste testemunho"), HONEYPOT, "Casa de Repouso Santa Sofia") + CTA + footer()


def p_contactos():
    return head("Contacte-nos — " + SITE, "Contactos, morada e formulário da Casa de Repouso Santa Sofia. Marque uma visita.", "ss-fachada") + header("contactos.html") + page_hero(
        "Contacte-nos", "Estamos aqui para ajudar", "Peça informações ou marque uma visita à Santa Sofia.", "ss-fachada", "center 40%") + contact_block(page=True) + """
  <script>
    // pré-selecionar o assunto vindo de um botão (ex.: Marcar visita)
    (function(){var a=new URLSearchParams(location.search).get("assunto"),s=document.getElementById("assunto");if(a&&s){[].forEach.call(s.options,function(o){if(o.text===a)s.value=a;});}})();
  </script>
""" + footer()


def legal(title, body):
    return head(title + " — " + SITE, title, "ss-fachada") + header("") + f"""
  <section class="section" style="padding-top:70px">
    <div class="container legal">
      <p class="eyebrow">Informação legal</p>
      <h1 class="section__title">{title}</h1>
      {body}
    </div>
  </section>
""" + footer()


PRIV = f"""
      <p><span class="todo">Texto-base a validar pelo cliente / jurista.</span></p>
      <h2>Responsável pelo tratamento</h2><p>Grupo Fabulosa Geração — Casa de Repouso Santa Sofia, {C['morada'].replace('<br />', ', ')}. Contacto: <a href="mailto:{C['email']}">{C['email']}</a>.</p>
      <h2>Dados recolhidos e finalidades</h2>
      <ul><li><strong>Pedidos de informação e visitas:</strong> nome, email, telefone, assunto e mensagem — para responder ao pedido.</li>
      <li><strong>Testemunhos:</strong> nome, relação com a instituição, email e texto — para análise e, com autorização, publicação.</li></ul>
      <h2>Fundamento e conservação</h2><p>O tratamento baseia-se no seu consentimento. Os dados são conservados apenas pelo tempo necessário à finalidade.</p>
      <h2>Os seus direitos</h2><p>Pode pedir acesso, retificação, apagamento, limitação, portabilidade ou retirar o consentimento a qualquer momento, por email. Tem ainda direito a apresentar reclamação à CNPD (www.cnpd.pt).</p>
      <h2>Fotografias</h2><p>As imagens de residentes são publicadas apenas com autorização expressa do próprio ou do seu representante.</p>
"""
COOK = """
      <h2>O que são cookies</h2><p>Pequenos ficheiros guardados no seu navegador para que o site funcione corretamente.</p>
      <h2>Cookies utilizados</h2>
      <ul><li><strong>Essenciais:</strong> guardam a sua escolha sobre este aviso (armazenamento local).</li>
      <li><strong>Terceiros:</strong> o mapa do Google Maps, o tipo de letra Google Fonts e, quando disponível, o vídeo institucional (YouTube, modo de privacidade reforçada) podem definir cookies próprios.</li></ul>
      <p>Não utilizamos cookies de publicidade. Pode apagar ou bloquear cookies nas definições do seu navegador.</p>
"""
LEGAL = f"""
      <p><span class="todo">Dados oficiais a confirmar pela entidade.</span></p>
      <h2 id="seguranca-social">Segurança Social e licenciamento</h2><p>Estrutura Residencial para Pessoas Idosas (ERPI), licenciada pelo Instituto da Segurança Social, I.P. — {C['alvara']}.</p>
      <h2 id="livro-reclamacoes">Livro de Reclamações</h2><p>Disponível em formato físico nas nossas instalações e em formato eletrónico em <a href="https://www.livroreclamacoes.pt" target="_blank" rel="noopener">www.livroreclamacoes.pt</a>.</p>
      <h2 id="canal-denuncias">Canal de Denúncias</h2><p>Nos termos da Lei n.º 93/2021, as denúncias de infrações podem ser feitas de forma confidencial através de <span class="todo">[email / plataforma a indicar]</span>.</p>
      <h2 id="cumprimento-normativo">Programa de Cumprimento Normativo</h2><p>Nos termos do Decreto-Lei n.º 109-E/2021, a entidade dispõe de um Programa de Cumprimento Normativo. <span class="todo">[documento/link a fornecer]</span></p>
"""

PAGES = {
    "index.html": p_index,
    "opcao-b.html": p_opcao_b,
    "sobre.html": p_sobre,
    "servicos.html": p_servicos,
    "galeria.html": p_galeria,
    "testemunhos.html": p_testemunhos,
    "contactos.html": p_contactos,
    "privacidade.html": lambda: legal("Política de Privacidade", PRIV),
    "cookies.html": lambda: legal("Política de Cookies", COOK),
    "informacao-legal.html": lambda: legal("Informação Legal", LEGAL),
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        (HERE / name).write_text(responsive(fn()), encoding="utf-8")
        print("ok", name)
