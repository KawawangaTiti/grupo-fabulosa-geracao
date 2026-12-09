# -*- coding: utf-8 -*-
"""Gera as páginas do site SAD (Apoio Domiciliário — Grupo Fabulosa Geração).
Editar os dados em CONFIG / SERVICOS e correr:  python build_sad.py
Cabeçalho, rodapé, WhatsApp e lightbox são partilhados por todas as páginas."""
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).parent
IMG = "../assets/img/real/"

CONFIG = {
    "nome": "Grupo Fabulosa Geração",
    "sub": "Apoio Domiciliário",
    "tel1": ("213 529 212", "+351213529212"),
    "tel2": ("936 054 233", "+351936054233"),
    "tel3": ("930 611 906", "+351930611906"),
    "email": "fabulosageracao@gfg.pt",          # PROVISÓRIO — confirmar email do SAD
    "email_rh": "fabulosageracao@gfg.pt",       # PROVISÓRIO — email que recebe candidaturas
    "morada": "Rua Alves Torgo, nº 14 – r/c Dto.<br />1000-033 Lisboa",
    "mapa": "Rua Alves Torgo 14, 1000-033 Lisboa",
    "whatsapp": "351936054233",
    "wa_msg": "Olá, gostaria de obter informações sobre o Serviço de Apoio Domiciliário.",
    "facebook": "#",   # PENDENTE — link real
    "instagram": "#",  # PENDENTE — link real
    "endpoint_contacto": "",     # ex.: https://formspree.io/f/XXXX  (vazio = modo demonstração)
    "endpoint_recrutamento": "",
    "endpoint_testemunhos": "",
}

SERVICOS = [
    # (id, nº, título, resumo, imagem, posição, descrição longa, pontos)
    ("estimulacao-cognitiva", "01", "Estimulação Cognitiva",
     "Atividades orientadas para estimular a memória, a atenção e o raciocínio, no conforto de casa.",
     "fg-atividade-utente", "center 30%",
     "Sessões individuais e personalizadas, planeadas por técnicos, que ajudam a manter as capacidades cognitivas, a autonomia e a autoestima — sempre ao ritmo de cada pessoa.",
     ["Exercícios de memória, linguagem e atenção", "Jogos, leitura, música e reminiscência", "Plano adaptado ao perfil e à evolução do utente", "Partilha regular de progressos com a família"]),
    ("fisioterapia", "02", "Fisioterapia",
     "Acompanhamento e reabilitação física para manter a mobilidade, o equilíbrio e a autonomia.",
     "fg-fisioterapia-2", "center 35%",
     "O fisioterapeuta desloca-se a casa do utente para avaliar, tratar e prevenir — recuperação após internamento, dor, perda de mobilidade ou prevenção de quedas.",
     ["Avaliação inicial e plano de tratamento", "Reabilitação pós-cirúrgica e pós-internamento", "Treino de marcha, equilíbrio e prevenção de quedas", "Apoio a utentes acamados e mobilizações"]),
    ("medico-ao-domicilio", "03", "Médico ao Domicílio",
     "Consultas médicas e cuidados de enfermagem em casa, sem deslocações nem esperas.",
     "fg-cuidados", "center 35%",
     "Acompanhamento médico e de enfermagem no domicílio, em articulação com a família e com o médico de família, para mais segurança e tranquilidade.",
     ["Consultas médicas ao domicílio", "Cuidados de enfermagem e tratamentos", "Administração e gestão da medicação", "Monitorização de sinais vitais"]),
    ("nutricao", "04", "Nutrição",
     "Acompanhamento nutricional e apoio nas refeições, para uma alimentação equilibrada e segura.",
     "fg-apoio-refeicao", "center 30%",
     "Planos alimentares adequados à idade, à saúde e aos gostos de cada pessoa, com apoio na confeção e na toma das refeições.",
     ["Avaliação e plano nutricional", "Confeção de refeições em casa", "Apoio na alimentação e hidratação", "Dietas adaptadas (diabetes, disfagia, etc.)"]),
    ("higiene-e-conforto", "05", "Higiene e Conforto",
     "Apoio na higiene pessoal, no vestir e no conforto diário, com respeito e dignidade.",
     "fg-maos", "center 40%",
     "Cuidados de higiene e conforto prestados com discrição e carinho, respeitando os hábitos e a privacidade de cada utente.",
     ["Higiene pessoal e banho assistido", "Apoio a utentes acamados", "Cuidados com a pele e posicionamentos", "Arrumação e higiene do espaço do utente"]),
    ("acompanhamento-exterior", "06", "Acompanhamento ao Exterior",
     "Companhia em consultas, exames, compras e passeios — para que ninguém fique sozinho.",
     "fg-caminhada", "center 30%",
     "Acompanhamos o utente fora de casa com viatura própria do serviço, em segurança, para consultas, exames, recados ou simplesmente um passeio.",
     ["Consultas, exames e tratamentos", "Compras e recados", "Passeios e convívio", "Transporte em viatura do serviço"]),
]

NAV = [
    ("index.html", "Home", []),
    ("sobre.html", "Sobre Nós", [("sobre.html#quem-somos", "Quem Somos"), ("sobre.html#missao", "Missão, Visão e Valores"), ("sobre.html#o-servico", "O Serviço"), ("sobre.html#equipa", "A Equipa")]),
    ("servicos.html", "Serviços", [("servicos.html#" + s[0], s[2]) for s in SERVICOS]),
    ("galeria.html", "Galeria", []),
    ("testemunhos.html", "Testemunhos", []),
    ("recrutamento.html", "Recrutamento", []),
    ("contactos.html", "Contacte-nos", []),
]

ICON_PHONE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
ICON_WA = '<svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor"><path d="M16.004 0h-.008C7.174 0 0 7.176 0 16c0 3.49 1.125 6.73 3.04 9.37L1.05 31.3l6.14-1.962A15.9 15.9 0 0 0 16.004 32C24.83 32 32 24.822 32 16S24.83 0 16.004 0zm9.31 22.597c-.386 1.09-1.92 1.994-3.144 2.258-.836.178-1.93.32-5.61-1.205-4.71-1.95-7.744-6.737-7.98-7.048-.227-.31-1.906-2.54-1.906-4.846s1.21-3.44 1.64-3.91c.353-.388.94-.565 1.5-.565.182 0 .345.01.49.017.43.018.646.044.93.724.354.84 1.205 2.91 1.306 3.12.103.21.172.456.034.766-.13.31-.244.448-.456.69-.212.243-.4.43-.612.69-.195.23-.414.48-.17.9.244.42 1.084 1.787 2.327 2.894 1.606 1.43 2.923 1.874 3.396 2.085.353.157.772.122 1.05-.183.353-.388.788-1.03 1.23-1.662.31-.45.704-.505 1.11-.353.42.152 2.655 1.252 3.108 1.478.453.226.754.336.867.525.11.19.11 1.09-.276 2.18z"/></svg>'
ICON_FB = '<svg viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.4H7.7V14h2.7v8z"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'

C = CONFIG

# Testemunhos — EXEMPLOS ILUSTRATIVOS: substituir por testemunhos reais e autorizados (texto, nome, relação, foto opcional)
TESTEMUNHOS = [
    ("A minha mãe pôde continuar em casa, com as coisas dela, e nós ficámos muito mais descansados. A equipa é de uma enorme delicadeza.", "Ana M.", "Filha de utente"),
    ("Depois da operação, a fisioterapia em casa fez toda a diferença. Hoje o meu pai já anda sozinho pelo bairro.", "Ricardo S.", "Filho de utente"),
    ("São pontuais, carinhosas e explicam-nos sempre tudo. Sentimos que não estamos sozinhos.", "Teresa L.", "Familiar de utente"),
    ("Gosto muito das senhoras que me vêm ajudar. Conversamos, rimo-nos e o dia passa melhor.", "D. Rosa", "Utente do serviço"),
    ("O acompanhamento às consultas tirou-nos um peso enorme. Profissionais e muito humanos.", "Paulo C.", "Neto de utente"),
]
from sad_sections import make, ico, SVC_ICON, testemunhos, testemunhos_page, responsive
S = make(C, SERVICOS, IMG)
TEL = lambda t: f'<a href="tel:{t[1]}">{t[0]}</a>'


def head(title, desc, og_img):
    return f"""<!DOCTYPE html>
<html lang="pt">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="https://kawawangatiti.github.io/grupo-fabulosa-geracao/assets/img/real/{og_img}.jpg" />
  <meta property="og:locale" content="pt_PT" />
  <meta name="theme-color" content="#2B5163" />
  <link rel="icon" type="image/png" href="assets/favicon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../styles.css" />
  <link rel="stylesheet" href="sad.css" />
</head>
<body>
"""


def header(active, home="index.html", light=False, switch=""):
    items = []
    for href, label, sub in NAV:
        if href == "index.html": href = home
        cls = "nav__link" + (" is-active" if href == active else "") + (" nav__cta" if href == "contactos.html" else "")
        if sub:
            subs = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in sub)
            items.append(f'<li class="has-sub"><a href="{href}" class="{cls}">{label} <i class="caret"></i></a><ul class="submenu"><li><a href="{href}"><strong>{label}</strong></a></li>{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{href}" class="{cls}">{label}</a></li>')
    return f"""{switch}
  <div class="topbar{' topbar--light' if light else ''}">
    <div class="container topbar__inner">
      <div class="topbar__contacts">{TEL(C['tel1'])}<span class="sep">·</span>{TEL(C['tel2'])}<span class="sep">·</span><a href="mailto:{C['email']}">{C['email']}</a></div>
      <div class="topbar__social">
        <span class="topbar__umbrella"><a href="../index.html">Grupo Fabulosa Geração</a></span>
        <a href="{C['facebook']}" aria-label="Facebook">{ICON_FB}</a><a href="{C['instagram']}" aria-label="Instagram">{ICON_IG}</a>
      </div>
    </div>
  </div>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="{home}" class="brand" aria-label="Grupo Fabulosa Geração — Apoio Domiciliário — início">
        <img src="assets/sad-simbolo.png" alt="" class="brand__mark" />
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


FOOT_GAL = '<div class="foot-gallery">' + "".join(f'<a href="galeria.html"><img src="{IMG}{f}-sm.jpg" alt="" loading="lazy" /></a>' for f in ["ad-sala","fg-fisioterapia-1","ad-utente-sorriso","fg-caminhada","ad-carro-logo","fg-maos","ad-tecnica","fg-apoio-refeicao"]) + '</div>'


def footer(of=False):
    quick = "".join(f'<a href="{h}">{l}</a>' for h, l, _ in NAV)
    svcs = "".join(f'<a href="servicos.html#{s[0]}">{s[2]}</a>' for s in SERVICOS[:4])
    return f"""
  <footer class="footer{' footer--of' if of else ''}">
    <div class="container footer__inner">
      <div class="footer__brand">
        <img src="assets/sad-logo-circulo.png" alt="Grupo Fabulosa Geração — Apoio Domiciliário" />
        <p>Cuidados de proximidade, no conforto de casa. Conheça também o <a href="../index.html" style="text-decoration:underline">Grupo Fabulosa Geração</a>.</p>
      </div>
      <div class="footer__col"><h4>Navegação</h4>{quick}</div>
      <div class="footer__col"><h4>{'Galeria' if of else 'Serviços'}</h4>{FOOT_GAL if of else svcs + '<a href="servicos.html">Todos os serviços →</a>'}</div>
      <div class="footer__col">
        <h4>Contactos</h4>
        <span>{C['morada']}</span>
        {TEL(C['tel1'])}{TEL(C['tel2'])}{TEL(C['tel3'])}
        <a href="mailto:{C['email']}">{C['email']}</a>
        <p class="footer__ids">Entidade sujeita a licenciamento pelo Instituto da Segurança Social, I.P.<br />Licença de funcionamento nº <span class="todo">[a confirmar]</span></p>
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
    <div class="footer__bar"><div class="container">© <span id="year"></span> Grupo Fabulosa Geração — Apoio Domiciliário</div></div>
  </footer>

  <a class="wa-float" href="https://wa.me/{C['whatsapp']}?text={quote(C['wa_msg'])}" target="_blank" rel="noopener" aria-label="Falar connosco no WhatsApp">{ICON_WA}</a>

  <div class="lightbox" id="lightbox" aria-hidden="true">
    <button class="lightbox__close" id="lbClose" aria-label="Fechar">&times;</button>
    <button class="lightbox__nav lightbox__prev" id="lbPrev" aria-label="Anterior">&#8249;</button>
    <figure class="lightbox__figure"><img id="lbImg" src="" alt="" /><figcaption class="lightbox__cap" id="lbCap"></figcaption></figure>
    <button class="lightbox__nav lightbox__next" id="lbNext" aria-label="Seguinte">&#8250;</button>
  </div>

  <script src="../script.js"></script>
  <script src="sad.js"></script>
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


carousel = S["carousel"]


CTA = f"""
  <section class="cta-band">
    <div class="container">
      <h2>Precisa de apoio para um familiar?</h2>
      <p>Fale connosco sem compromisso. Avaliamos as necessidades e propomos um plano de cuidados à medida.</p>
      <a href="contactos.html" class="btn btn--light">Pedir informações</a>
    </div>
  </section>
"""

CONSENT = 'Autorizo o tratamento dos meus dados pessoais para {fim}, nos termos da <a href="privacidade.html" style="text-decoration:underline">Política de Privacidade</a> (RGPD).'
HONEYPOT = '<label class="hp" aria-hidden="true">Não preencher<input type="text" name="_gotcha" tabindex="-1" autocomplete="off" /></label>'

# ------------------------------------------------------------------ páginas

FACES = ["ad-utente-sorriso","fg-fisioterapia-1","ad-tecnica","fg-atividade-sorriso","ad-visita","fg-apoio-refeicao","fg-auxiliar-sorriso","fg-caminhada","ss-passeio","fg-maos","ad-sala","fg-atividade-utente"]
GAL_HOME = [
    ("ad-sala", "momentos", "Visita ao domicílio", "is-wide"),
    ("ad-visita", "momentos", "Técnica e utente", "is-tall"),
    ("fg-fisioterapia-1", "servicos", "Fisioterapia", ""),
    ("ad-utente-sorriso", "momentos", "Utente a sorrir", ""),
    ("fg-fisioterapia-2", "servicos", "Fisioterapia ao domicílio", "is-tall"),
    ("ad-tecnica", "equipa", "Técnica do serviço", ""),
    ("ad-carrinha-lateral", "institucional", "Viatura do Apoio Domiciliário", "is-wide"),
    ("fg-atividade-utente", "servicos", "Estimulação e exercício", "is-tall"),
    ("fg-apoio-refeicao", "servicos", "Apoio na alimentação", ""),
    ("fg-cuidados", "equipa", "Cuidados de saúde", ""),
    ("fg-caminhada", "momentos", "Acompanhamento ao exterior", ""),
    ("ad-carro-logo", "institucional", "Viatura do serviço", ""),
]


def gal_items(fotos):
    return "".join(f'\n        <button class="gallery__item {cls}" data-cat="{cat}" data-inst="{alt}"><img src="{IMG}{f}-sm.jpg" data-full="{IMG}{f}.jpg" alt="{alt}" loading="lazy" /></button>' for f, cat, alt, cls in fotos)


def contact_block(alt="section--alt", h=380):
    assuntos = ["Pedido de informações", "Pedido de avaliação / orçamento"] + [s[2] for s in SERVICOS] + ["Outro assunto"]
    opts = "".join(f"<option>{a}</option>" for a in assuntos)
    return f"""
  <section class="section {alt}" id="contactos">
    <div class="container contact">
      <div class="contact__info">
        <p class="eyebrow">Contacte-nos</p>
        <h2 class="section__title">Estamos aqui para ajudar</h2>
        <p class="section__lead">Fale connosco para esclarecer dúvidas ou pedir uma avaliação em casa, sem compromisso.</p>
        <ul class="contact__list">
          <li><strong>Morada</strong>{C['morada']}</li>
          <li><strong>Telefones</strong>{TEL(C['tel1'])} · {TEL(C['tel2'])} · {TEL(C['tel3'])}</li>
          <li><strong>Email</strong><a href="mailto:{C['email']}">{C['email']}</a></li>
          <li><strong>WhatsApp</strong><a href="https://wa.me/{C['whatsapp']}?text={quote(C['wa_msg'])}" target="_blank" rel="noopener">Enviar mensagem →</a></li>
        </ul>
      </div>
      <form class="contact__form" data-sad-form data-endpoint="{C['endpoint_contacto']}" novalidate
            data-ok-title="Pedido enviado" data-ok-text="Obrigado pelo seu contacto! A nossa equipa irá responder-lhe com a maior brevidade possível.">
        <input type="hidden" name="_subject" value="Pedido de informação — Apoio Domiciliário" />
        <label>Nome completo *<input type="text" name="nome" required autocomplete="name" /></label>
        <label>Email *<input type="email" name="email" required autocomplete="email" /></label>
        <label>Telefone<input type="tel" name="telefone" autocomplete="tel" /></label>
        <label>Assunto *<select name="assunto" required><option value="">Selecione</option>{opts}</select></label>
        <label>Mensagem *<textarea name="mensagem" rows="4" required></textarea></label>
        {HONEYPOT}
        <label class="consent"><input type="checkbox" name="consentimento" required /> <span>{CONSENT.format(fim="efeitos de resposta a este pedido")}</span></label>
        <button type="submit" class="btn btn--primary">Enviar pedido de informação</button>
      </form>
    </div>
    <div class="container">
      <div class="map">
        <iframe title="Localização — Apoio Domiciliário" src="https://www.google.com/maps?q={quote(C['mapa'])}&output=embed" width="100%" height="{h}" style="border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </div>
  </section>"""


def p_index():
    faces = "".join(f'<figure><img src="{IMG}{f}-sm.jpg" alt="" loading="lazy" /></figure>' for f in FACES)
    return head("Apoio Domiciliário — Grupo Fabulosa Geração | Cuidados no conforto de casa",
                "Serviço de Apoio Domiciliário do Grupo Fabulosa Geração: estimulação cognitiva, fisioterapia, médico ao domicílio, nutrição, higiene e acompanhamento. Lisboa e Setúbal.",
                "ad-sala") + header("index.html") + f"""
  <!-- ===== HERO (igual ao site do grupo: slideshow com legendas) ===== -->
  <section class="hero" id="home">
    <div class="hero__media slides" data-slides data-captions>
      <img src="{IMG}ad-visita.jpg" alt="Técnica do Apoio Domiciliário em visita a uma utente" data-caption="Visita ao domicílio" style="object-position:50% 30%" />
      <img src="{IMG}fg-fisioterapia-2.jpg" alt="Fisioterapia ao domicílio" data-caption="Fisioterapia" style="object-position:60% 40%" loading="lazy" />
      <img src="{IMG}ad-sala.jpg" alt="Equipa do Apoio Domiciliário à conversa com uma utente" data-caption="Acompanhamento em casa" style="object-position:70% 50%" loading="lazy" />
      <img src="{IMG}fg-apoio-refeicao.jpg" alt="Apoio na alimentação" data-caption="Nutrição e refeições" style="object-position:50% 30%" loading="lazy" />
      <img src="{IMG}ad-utente-sorriso.jpg" alt="Utente do Apoio Domiciliário a sorrir" data-caption="Proximidade" style="object-position:60% 30%" loading="lazy" />
    </div>
    <div class="hero__overlay"></div>
    <div class="container hero__grid">
      <div class="hero__content">
        <span class="hero__eyebrow">Grupo Fabulosa Geração · Apoio Domiciliário</span>
        <h1 class="hero__title">Cuidar de quem mais gosta, <span class="hl">no conforto da sua casa.</span></h1>
        <p class="hero__sub">Cuidados de saúde, bem-estar e companhia em casa de cada pessoa, com a experiência de mais de 12 anos do Grupo Fabulosa Geração.</p>
        <div class="hero__actions">
          <a href="servicos.html" class="btn btn--light">Conheça os nossos serviços</a>
          <a href="contactos.html" class="btn btn--ghost">Fale connosco</a>
        </div>
      </div>
      {S["hero_card"]()}
    </div>
    <a href="#blocos" class="hero__scroll" aria-label="Ver mais">&#8595;</a>
  </section>

  <!-- ===== 3 BLOCOS ===== -->
  <section class="blocks" id="blocos">
    <div class="container blocks__grid" data-carousel>
      <a href="sobre.html" class="card">
        <div class="card__media"><img src="{IMG}ad-sala-sm.jpg" alt="Sobre nós" loading="lazy" /></div>
        <div class="card__body"><h3 class="card__title">Sobre Nós</h3><p class="card__text">Conheça o serviço e a forma como cuidamos.</p><span class="card__link">Saber mais →</span></div>
      </a>
      <a href="servicos.html" class="card">
        <div class="card__media"><img src="{IMG}fg-fisioterapia-2-sm.jpg" alt="Os nossos serviços" loading="lazy" /></div>
        <div class="card__body"><h3 class="card__title">Os nossos serviços</h3><p class="card__text">Cuidados de saúde e bem-estar levados até casa.</p><span class="card__link">Saber mais →</span></div>
      </a>
      <a href="recrutamento.html" class="card">
        <div class="card__media"><img src="{IMG}ad-tecnica-sm.jpg" alt="Trabalhe connosco" loading="lazy" style="object-position:center 25%" /></div>
        <div class="card__body"><h3 class="card__title">Trabalhe connosco</h3><p class="card__text">Faça parte de uma equipa que cuida de pessoas.</p><span class="card__link">Saber mais →</span></div>
      </a>
    </div>
  </section>

  <!-- ===== SOBRE NÓS ===== -->
  <section class="section" id="sobre">
    <div class="container">
      <div class="split" id="quem-somos">
        <div class="split__media">
          <img src="{IMG}ad-visita.jpg" alt="Técnica em visita a uma utente em sua casa" loading="lazy" data-parallax style="object-position:center 30%" />
          <div class="badge"><b data-count="12" data-prefix="+">+12</b><span>anos a cuidar</span></div>
        </div>
        <div class="split__text">
          <p class="eyebrow">Quem Somos</p>
          <h2>Ficar em casa, com toda a segurança</h2>
          <p>O <strong>Apoio Domiciliário do Grupo Fabulosa Geração</strong> presta cuidados personalizados a pessoas idosas e dependentes, sem que tenham de sair do seu ambiente, dos seus hábitos e das suas memórias.</p>
          <p>Cada plano de cuidados é pensado com a família — da higiene e alimentação à fisioterapia, à estimulação cognitiva e ao acompanhamento médico — com uma equipa especializada e viaturas próprias.</p>
          <a href="sobre.html" class="btn btn--primary">Saber mais sobre nós</a>
        </div>
      </div>
      <div class="pillars">
        <div class="pillar" id="missao"><span class="pillar__kicker">Missão</span><p>Prestar cuidados domiciliários humanos, seguros e de qualidade, promovendo o bem-estar, a autonomia e a dignidade de cada pessoa no seu próprio lar.</p></div>
        <div class="pillar" id="visao"><span class="pillar__kicker">Visão</span><p>Ser uma referência em apoio domiciliário, reconhecida pela proximidade, pela confiança das famílias e por um cuidado centrado na pessoa.</p></div>
        <div class="pillar" id="valores"><span class="pillar__kicker">Valores</span><ul class="pillar__values"><li>Humanidade</li><li>Respeito</li><li>Proximidade</li><li>Profissionalismo</li><li>Confiança</li><li>Dignidade</li></ul></div>
      </div>
    </div>
  </section>

  <!-- ===== SERVIÇOS — CARROSSEL ===== -->
  <section class="section section--alt" id="servicos">
    <div class="container">
      <div class="section__head">
        <p class="eyebrow">Serviços</p>
        <h2 class="section__title">Os nossos serviços</h2>
        <p class="section__lead">Cuidados à medida de cada pessoa, no conforto de casa. Deslize ou use as setas.</p>
      </div>
      {carousel()}
    </div>
  </section>

  {S["steps"]()}
  {S["plano"]()}

  <!-- ===== ROSTOS (faixa animada) ===== -->
  <section class="faces" aria-label="Os rostos do nosso cuidado">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Proximidade</p>
        <h2 class="section__title">Cada sorriso é a razão do que fazemos</h2>
        <p class="section__lead">O dia a dia de quem cuidamos — e de quem cuida.</p>
      </div>
    </div>
    <div class="faces__track"><div class="faces__row">{faces}</div></div>
  </section>

  {testemunhos(TESTEMUNHOS)}

  <!-- ===== EQUIPA ===== -->
  <section class="section section--warm" id="equipa">
    <div class="container split split--rev">
      <div class="split__media"><img src="{IMG}ad-tecnica.jpg" alt="Técnica do Apoio Domiciliário" loading="lazy" data-parallax style="object-position:center 25%" /></div>
      <div class="split__text">
        <p class="eyebrow">A nossa equipa</p>
        <h2>Pessoas que cuidam de pessoas</h2>
        <p>Enfermeiros, fisioterapeutas, nutricionistas, técnicos de serviço social e ajudantes familiares com formação em geriatria, que fazem da dedicação uma missão diária.</p>
        <p>É a nossa equipa que transforma cuidado em confiança — em casa de cada pessoa.</p>
        <a href="recrutamento.html" class="btn btn--primary">Faça parte da equipa</a>
      </div>
    </div>
  </section>

  <!-- ===== GALERIA ===== -->
  <section class="section" id="galeria">
    <div class="container">
      <div class="section__head">
        <p class="eyebrow">Galeria</p>
        <h2 class="section__title">O nosso dia a dia</h2>
        <p class="section__lead">Momentos reais de proximidade e cuidado. Clique numa imagem para ampliar.</p>
      </div>
      <div class="gallery-filters" data-filter-group="cat" role="group" aria-label="Filtrar por tema">
        <span class="gfilter-label">Por tema</span>
        <button class="gfilter is-active" data-filter="all">Todos</button>
        <button class="gfilter" data-filter="servicos">Serviços</button>
        <button class="gfilter" data-filter="equipa">Equipa</button>
        <button class="gfilter" data-filter="momentos">Momentos</button>
        <button class="gfilter" data-filter="institucional">Institucional</button>
      </div>
      <div class="gallery" id="gallery">{gal_items(GAL_HOME)}
      </div>
      <p class="gallery-empty" id="galleryEmpty" hidden>Ainda não há fotos neste tema.</p>
    </div>
  </section>

  <!-- ===== CTA ===== -->
  <section class="cta-band">
    <div class="container">
      <h2>Precisa de apoio para um familiar?</h2>
      <p>Fale connosco sem compromisso. Avaliamos as necessidades em casa e propomos um plano de cuidados à medida.</p>
      <a href="contactos.html" class="btn btn--light">Pedir informações</a>
    </div>
  </section>
  {contact_block()}
""" + footer()


def p_opcao_b():
    why = [("home", "Em sua casa", "Cuidados no ambiente que a pessoa conhece, com os seus hábitos e as suas memórias."),
           ("team", "Equipa especializada", "Enfermagem, fisioterapia, nutrição e geriatria dedicadas a cada utente."),
           ("shield", "A confiança de um grupo", "Mais de 12 anos de experiência do Grupo Fabulosa Geração.")]
    why_html = "".join(f'<div class="why__item"><div class="why__ico">{ico(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)
    fotos = ["ad-sala", "fg-fisioterapia-2", "ad-utente-sorriso", "fg-caminhada", "ad-visita", "fg-apoio-refeicao", "ad-tecnica", "fg-maos", "fg-atividade-utente", "ad-carrinha-lateral"]
    run = "".join(f'<button class="gallery__item" data-inst="Apoio Domiciliário"><img src="{IMG}{f}-sm.jpg" data-full="{IMG}{f}.jpg" alt="Apoio Domiciliário" loading="lazy" /></button>' for f in fotos)
    h = head("Apoio Domiciliário — Grupo Fabulosa Geração", "Serviço de Apoio Domiciliário do Grupo Fabulosa Geração — cuidados no conforto de casa.", "ad-visita")
    h = h.replace('<link rel="stylesheet" href="sad.css" />', '<link rel="stylesheet" href="../opcao-b/styles-b.css" />\n  <link rel="stylesheet" href="sad.css" />').replace("<body>", '<body class="prop-b">')
    return h + header("opcao-b.html", home="opcao-b.html", light=True) + f"""
  <!-- HERO estilo Ofélia: imagem grande + título centrado (igual à Proposta B do grupo) -->
  <section class="hero-of" id="home">
    <div class="hero-of__media slides" data-slides>
      <img src="{IMG}ad-visita.jpg" alt="Visita do Apoio Domiciliário" style="object-position:50% 30%" />
      <img src="{IMG}ad-sala.jpg" alt="Equipa em casa de uma utente" loading="lazy" />
      <img src="{IMG}fg-fisioterapia-2.jpg" alt="Fisioterapia ao domicílio" loading="lazy" />
      <img src="{IMG}ad-utente-sorriso.jpg" alt="Utente a sorrir" loading="lazy" />
    </div>
    <div class="hero-of__ov"></div>
    <div class="hero-of__inner">
      <h1 class="hero-of__title">Apoio Domiciliário</h1>
      <p class="hero-of__sub">Grupo Fabulosa Geração</p>
      <div class="hero-of__actions">
        <a href="contactos.html" class="btn btn--light">Pedir avaliação</a>
        <a href="#servicos" class="btn btn--ghost">Os nossos serviços</a>
      </div>
    </div>
  </section>

  <!-- SERVIÇOS — carrossel -->
  <section class="section" id="servicos">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Serviços</p>
        <h2 class="section__title">Respostas pensadas para cada necessidade</h2>
      </div>
      {carousel()}
    </div>
  </section>

  <!-- PORQUÊ NÓS -->
  <section class="section section--alt" id="sobre">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Sobre Nós</p>
        <h2 class="section__title">Porquê o nosso Apoio Domiciliário</h2>
      </div>
      <div class="why">{why_html}</div>
    </div>
  </section>

  {testemunhos(TESTEMUNHOS)}

  <!-- CTA -->
  <section class="cta-band">
    <div class="container">
      <h2>Peça uma avaliação em casa</h2>
      <p>Visitamos o utente, conhecemos as suas necessidades e propomos um plano de cuidados à medida.</p>
      <a href="contactos.html" class="btn btn--light">Pedir avaliação</a>
    </div>
  </section>

  <!-- GALERIA — faixa em movimento -->
  <section class="section" id="galeria">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Galeria</p>
        <h2 class="section__title">Momentos do nosso dia a dia</h2>
        <p class="section__lead">Toque ou clique numa imagem para a ver em grande.</p>
      </div>
    </div>
    <div class="faces__track gal-run"><div class="faces__row" id="gallery">{run}</div></div>
    <p style="text-align:center;margin-top:10px"><a href="galeria.html" class="btn btn--outline-ink">Ver galeria completa</a></p>
  </section>

  <!-- RECRUTAMENTO (banda) -->
  <section class="news-band">
    <div class="container news-band__inner">
      <h2>Faça parte da nossa equipa</h2>
      <p>Procuramos pessoas com vocação para cuidar. Envie-nos o seu CV e venha trabalhar connosco.</p>
      <a href="recrutamento.html" class="btn btn--light">Candidatar-me</a>
    </div>
  </section>
  {contact_block("", 360)}
""" + footer(of=True)


def p_opcao_c():
    return head("Apoio Domiciliário — Grupo Fabulosa Geração | Cuidados no conforto de casa",
                "Serviço de Apoio Domiciliário do Grupo Fabulosa Geração: estimulação cognitiva, fisioterapia, médico ao domicílio, nutrição, higiene e acompanhamento. Lisboa e Setúbal.",
                "ad-sala") .replace("<body>", '<body class="prop-c">') + header("opcao-c.html", home="opcao-c.html").replace('<div class="topbar', '<div class="scroll-progress" aria-hidden="true"><i></i></div>\n  <div class="topbar', 1) + f"""
  <section class="hero" id="home">
    <div class="hero__media slides" data-slides>
      <img src="{IMG}ad-visita.jpg" alt="Técnica do Apoio Domiciliário em visita a uma utente em sua casa" style="object-position:50% 30%" />
      <img src="{IMG}ad-sala.jpg" alt="Equipa do Apoio Domiciliário à conversa com uma utente na sala" style="object-position:70% 50%" loading="lazy" />
      <img src="{IMG}ad-utente-sorriso.jpg" alt="Utente do Apoio Domiciliário a sorrir" style="object-position:60% 30%" loading="lazy" />
    </div>
    <div class="hero__overlay"></div>
    <div class="container hero__grid">
      <div class="hero__content">
        <span class="hero__eyebrow">Grupo Fabulosa Geração · Apoio Domiciliário</span>
        <h1 class="hero__title">Cuidar de quem mais gosta, <span class="hl">no conforto da sua casa.</span></h1>
        <p class="hero__sub">Uma equipa de profissionais que leva cuidados de saúde, bem-estar e companhia até casa de cada pessoa.</p>
        <div class="hero__actions">
          <a href="#plano" class="btn btn--peach">Montar o meu plano</a>
          <a href="servicos.html" class="btn btn--ghost">Conhecer os serviços</a>
        </div>
      </div>
      {S["hero_card"]()}
    </div>
  </section>
  {S["trust"]()}

  <section class="section" id="apresentacao">
    <div class="container split">
      <div class="split__media">
        <img src="{IMG}ad-utente-sorriso.jpg" alt="Utente do serviço a sorrir em casa" loading="lazy" data-parallax style="object-position:center 30%" />
        <div class="badge"><b data-count="12" data-prefix="+">+12</b><span>anos de experiência do grupo</span></div>
      </div>
      <div class="split__text">
        <p class="eyebrow">O Serviço de Apoio Domiciliário</p>
        <h2>Ficar em casa, com toda a segurança</h2>
        <p>O <strong>Apoio Domiciliário do Grupo Fabulosa Geração</strong> presta cuidados personalizados a pessoas idosas e dependentes, sem que tenham de sair do seu ambiente, dos seus hábitos e das suas memórias.</p>
        <p>Cada plano de cuidados é pensado com a família: da higiene e alimentação à fisioterapia, à estimulação cognitiva e ao acompanhamento médico.</p>
        <ul class="ticks"><li>{ico('check')}Avaliação inicial em casa do utente</li><li>{ico('check')}Equipa multidisciplinar e qualificada</li><li>{ico('check')}Família sempre informada</li></ul>
        <a href="sobre.html" class="btn btn--primary">Saber mais sobre nós</a>
      </div>
    </div>
  </section>

  <section class="section section--alt" id="servicos">
    <div class="container">
      <div class="section__head section__head--split">
        <div><p class="eyebrow">Serviços</p>
        <h2 class="section__title">Cuidados à medida de cada pessoa</h2></div>
        <p class="section__lead">Deslize, use as setas ou deixe avançar sozinho.</p>
      </div>
      {carousel()}
    </div>
  </section>
  {S["steps"]()}
  {S["plano"]()}

  <section class="section" id="equipa">
    <div class="container split split--rev">
      <div class="split__media"><img src="{IMG}ad-tecnica.jpg" alt="Técnica do Apoio Domiciliário" loading="lazy" data-parallax style="object-position:center 25%" /></div>
      <div class="split__text">
        <p class="eyebrow">A nossa equipa</p>
        <h2>Profissionais que entram em sua casa como família</h2>
        <p>Técnicos de serviço social, enfermeiros, fisioterapeutas, nutricionistas e ajudantes familiares com formação em geriatria — escolhidos pela competência e pela forma como cuidam.</p>
        <p class="team-quote">“O nosso trabalho é que cada pessoa se sinta segura, acompanhada e respeitada em sua casa.”</p>
        <a href="recrutamento.html" class="btn btn--primary">Faça parte da equipa</a>
      </div>
    </div>
  </section>

  <section class="section section--alt" id="galeria">
    <div class="container">
      <div class="section__head section__head--split">
        <div><p class="eyebrow">Galeria</p><h2 class="section__title">O nosso dia a dia</h2></div>
        <a href="galeria.html" class="btn btn--outline-ink">Ver toda a galeria →</a>
      </div>
      <div class="gallery" id="gallery">
        <button class="gallery__item is-wide" data-inst="Apoio Domiciliário"><img src="{IMG}ad-sala-sm.jpg" data-full="{IMG}ad-sala.jpg" alt="Visita ao domicílio" loading="lazy" /></button>
        <button class="gallery__item is-tall" data-inst="Apoio Domiciliário"><img src="{IMG}ad-visita-sm.jpg" data-full="{IMG}ad-visita.jpg" alt="Técnica e utente" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Apoio Domiciliário"><img src="{IMG}fg-fisioterapia-1-sm.jpg" data-full="{IMG}fg-fisioterapia-1.jpg" alt="Fisioterapia" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Apoio Domiciliário"><img src="{IMG}ad-carrinha-lateral-sm.jpg" data-full="{IMG}ad-carrinha-lateral.jpg" alt="Viatura do Apoio Domiciliário" loading="lazy" /></button>
      </div>
    </div>
  </section>
  {S["faq"]()}
""" + CTA + f"""
  <div class="container umbrella">
    <img src="../assets/logo/fabulosa-geracao-simbolo.png" alt="Grupo Fabulosa Geração" />
    <span>O Apoio Domiciliário é uma das respostas do <a href="../index.html">Grupo Fabulosa Geração</a>, junto com as nossas residências sénior, há mais de 12 anos a cuidar na região de Lisboa e Setúbal.</span>
  </div>
""" + footer()


def p_sobre():
    return head("Sobre Nós — Apoio Domiciliário | Grupo Fabulosa Geração", "Quem somos, missão, visão e valores do Serviço de Apoio Domiciliário — Grupo Fabulosa Geração.", "ad-sala") + header("sobre.html") + page_hero(
        "Sobre Nós", "Proximidade, confiança e cuidado em casa", "Conheça o Serviço de Apoio Domiciliário do Grupo Fabulosa Geração e a forma como cuidamos.", "ad-sala", "70% 50%") + f"""
  <section class="section" id="sobre">
    <div class="container">
      <div class="split" id="quem-somos">
        <div class="split__media">
          <img src="{IMG}ad-visita.jpg" alt="Técnica em visita a uma utente" loading="lazy" data-parallax style="object-position:center 30%" />
          <div class="badge"><b data-count="12" data-prefix="+">+12</b><span>anos de experiência do grupo</span></div>
        </div>
        <div class="split__text">
          <p class="eyebrow">Quem Somos</p>
          <h2>O cuidado do Grupo Fabulosa Geração, agora em sua casa</h2>
          <p>O <strong>Apoio Domiciliário</strong> é a resposta do Grupo Fabulosa Geração para quem quer continuar a viver em casa com qualidade de vida, segurança e acompanhamento profissional.</p>
          <p>Levamos até ao domicílio a experiência de mais de 12 anos a cuidar de pessoas idosas e dependentes na região de Lisboa e Setúbal, com uma equipa multidisciplinar e viaturas próprias.</p>
        </div>
      </div>

      <div class="pillars" id="missao">
        <div class="pillar"><span class="pillar__kicker">Missão</span><p>Prestar cuidados domiciliários humanos, seguros e de qualidade, promovendo o bem-estar, a autonomia e a dignidade de cada pessoa no seu próprio lar, em parceria com a família.</p></div>
        <div class="pillar" id="visao"><span class="pillar__kicker">Visão</span><p>Ser a referência em apoio domiciliário na região, reconhecida pela proximidade, pela confiança das famílias e por um cuidado verdadeiramente centrado na pessoa.</p></div>
        <div class="pillar" id="valores"><span class="pillar__kicker">Valores</span><ul class="pillar__values"><li>Humanidade</li><li>Respeito</li><li>Proximidade</li><li>Profissionalismo</li><li>Confiança</li><li>Dignidade</li></ul></div>
      </div>
    </div>
  </section>

  <section class="section section--alt" id="o-servico">
    <div class="container split split--rev">
      <div class="split__media"><img src="{IMG}ad-carrinha-lateral.jpg" alt="Viatura do Apoio Domiciliário" loading="lazy" data-parallax /></div>
      <div class="split__text">
        <p class="eyebrow">O Serviço</p>
        <h2>Como funciona</h2>
        <p><strong>1. Contacto e avaliação</strong> — falamos com a família e visitamos o utente para conhecer as suas necessidades.</p>
        <p><strong>2. Plano de cuidados</strong> — definimos em conjunto os serviços, a frequência e os horários.</p>
        <p><strong>3. Acompanhamento</strong> — a equipa presta os cuidados e mantém a família informada, ajustando o plano sempre que necessário.</p>
        <a href="contactos.html" class="btn btn--primary">Pedir avaliação</a>
      </div>
    </div>
  </section>

  <section class="section" id="equipa">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">A Equipa</p>
        <h2 class="section__title">Pessoas que cuidam de pessoas</h2>
        <p class="section__lead">Uma equipa multidisciplinar, com formação contínua em geriatria.</p>
      </div>
      <div class="chips" style="justify-content:center">
        <span>Direção técnica</span><span>Serviço social</span><span>Enfermagem</span><span>Medicina</span><span>Fisioterapia</span><span>Nutrição</span><span>Ajudantes familiares</span><span>Motoristas</span>
      </div>
      <div class="gallery" id="gallery" style="margin-top:46px">
        <button class="gallery__item is-tall" data-inst="Equipa"><img src="{IMG}ad-tecnica-sm.jpg" data-full="{IMG}ad-tecnica.jpg" alt="Técnica do Apoio Domiciliário" loading="lazy" /></button>
        <button class="gallery__item is-wide" data-inst="Equipa"><img src="{IMG}ad-sala-sm.jpg" data-full="{IMG}ad-sala.jpg" alt="Equipa em visita" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Equipa"><img src="{IMG}fg-fisioterapia-1-sm.jpg" data-full="{IMG}fg-fisioterapia-1.jpg" alt="Fisioterapeuta" loading="lazy" /></button>
        <button class="gallery__item" data-inst="Equipa"><img src="{IMG}fg-cuidados-sm.jpg" data-full="{IMG}fg-cuidados.jpg" alt="Equipa de cuidados" loading="lazy" /></button>
      </div>
    </div>
  </section>
  {S["faq"]("section--alt")}
""" + CTA + footer()


def p_servicos():
    blocks = "".join(f"""
      <article class="svc-detail" id="{sid}">
        <div class="svc-detail__media"><img src="{IMG}{img}.jpg" alt="{t}" loading="lazy" style="object-position:{pos}" /></div>
        <div>
          <span class="svc-detail__n"><i>{ico(SVC_ICON[sid])}</i>{n}</span>
          <h2>{t}</h2>
          <p>{longd}</p>
          <ul>{''.join(f'<li>{x}</li>' for x in pts)}</ul>
          <a href="contactos.html?assunto={quote(t)}" class="btn btn--primary">Pedir informações</a>
        </div>
      </article>""" for sid, n, t, short, img, pos, longd, pts in SERVICOS)
    subnav = "".join(f'<a href="#{s[0]}">{ico(SVC_ICON[s[0]])}{s[2]}</a>' for s in SERVICOS)
    return head("Serviços — Apoio Domiciliário | Grupo Fabulosa Geração", "Estimulação cognitiva, fisioterapia, médico ao domicílio, nutrição, higiene e conforto, acompanhamento ao exterior.", "fg-fisioterapia-2") + header("servicos.html") + page_hero(
        "Serviços", "Cuidados completos, sem sair de casa", "Escolha os serviços de que precisa — nós adaptamos o plano a cada pessoa.", "fg-fisioterapia-2", "center 40%") + f"""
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
      <div class="section__head section__head--center" style="margin:70px auto 26px">
        <p class="eyebrow">E ainda</p>
        <h2 class="section__title">Outros apoios</h2>
      </div>
      <div class="chips" style="justify-content:center">
        <span>Apoio a acamados</span><span>Higiene pessoal</span><span>Administração de medicação</span><span>Confeção de refeições</span><span>Tratamento de roupa</span><span>Companhia e convívio</span><span>Serviço de enfermagem</span>
      </div>
    </div>
  </section>
""" + CTA + footer()


def p_galeria():
    fotos = [
        ("ad-sala", "momentos", "Visita ao domicílio", "is-wide"),
        ("ad-visita", "momentos", "Técnica e utente", "is-tall"),
        ("fg-fisioterapia-1", "servicos", "Fisioterapia", ""),
        ("ad-utente-sorriso", "momentos", "Utente a sorrir", ""),
        ("fg-fisioterapia-2", "servicos", "Fisioterapia ao domicílio", "is-tall"),
        ("ad-tecnica", "equipa", "Técnica do serviço", ""),
        ("ad-carrinha-lateral", "institucional", "Viatura do Apoio Domiciliário", "is-wide"),
        ("fg-atividade-utente", "atividades", "Estimulação e exercício", "is-tall"),
        ("fg-apoio-refeicao", "servicos", "Apoio na alimentação", ""),
        ("fg-cuidados", "equipa", "Cuidados de saúde", ""),
        ("ad-carro-logo", "institucional", "Viatura do serviço", ""),
        ("fg-caminhada", "atividades", "Acompanhamento ao exterior", "is-tall"),
        ("fg-maos", "momentos", "Mãos dadas", ""),
        ("ad-carrinha", "institucional", "Carrinha do serviço", ""),
        ("fg-atividade-arcos", "atividades", "Atividade de grupo", ""),
        ("ad-carro-palmeiras", "institucional", "Sempre a caminho", "is-tall"),
    ]
    items = "".join(f'\n        <button class="gallery__item {cls}" data-cat="{cat}" data-inst="Apoio Domiciliário"><img src="{IMG}{f}-sm.jpg" data-full="{IMG}{f}.jpg" alt="{alt}" loading="lazy" /></button>' for f, cat, alt, cls in fotos)
    return head("Galeria — Apoio Domiciliário | Grupo Fabulosa Geração", "Fotografias do trabalho do Serviço de Apoio Domiciliário — Grupo Fabulosa Geração.", "ad-visita") + header("galeria.html") + page_hero(
        "Galeria", "Momentos de proximidade", "O nosso trabalho, todos os dias, em casa de quem cuidamos.", "ad-utente-sorriso", "center 30%") + f"""
  <section class="section">
    <div class="container">
      <div class="gallery-filters" data-filter-group="cat" role="group" aria-label="Filtrar por tema">
        <span class="gfilter-label">Tema</span>
        <button class="gfilter is-active" data-filter="all">Todas</button>
        <button class="gfilter" data-filter="servicos">Serviços</button>
        <button class="gfilter" data-filter="equipa">Profissionais</button>
        <button class="gfilter" data-filter="atividades">Atividades</button>
        <button class="gfilter" data-filter="momentos">Proximidade e convívio</button>
        <button class="gfilter" data-filter="institucional">Institucional</button>
      </div>
      <div class="gallery" id="gallery">{items}
      </div>
      <p class="gallery-empty" id="galleryEmpty" hidden>Ainda não há fotos neste tema.</p>
      <p class="form-note" style="text-align:center;margin-top:30px">Todas as fotografias são publicadas com autorização dos utentes e respeitando a sua privacidade.</p>
    </div>
  </section>
""" + CTA + footer()


def p_testemunhos():
    return head("Testemunhos — Apoio Domiciliário | Grupo Fabulosa Geração", "O que dizem as famílias e os utentes do Serviço de Apoio Domiciliário do Grupo Fabulosa Geração.", "ad-utente-sorriso") + header("testemunhos.html") + page_hero(
        "Testemunhos", "O que dizem as famílias", "A confiança de quem nos conhece é o nosso maior orgulho.", "ad-utente-sorriso", "center 30%") + testemunhos_page(
        TESTEMUNHOS, IMG, C["endpoint_testemunhos"], CONSENT.format(fim="efeitos de gestão deste testemunho"), HONEYPOT, "Apoio Domiciliário") + CTA + footer()


def p_recrutamento():
    funcoes = ["Ajudante familiar / Auxiliar de ação direta", "Enfermeiro(a)", "Fisioterapeuta", "Nutricionista", "Técnico(a) de serviço social", "Animador(a) / Estimulação cognitiva", "Motorista", "Candidatura espontânea"]
    opts = "".join(f"<option>{f}</option>" for f in funcoes)
    return head("Recrutamento — Faça parte da nossa equipa | Apoio Domiciliário do Grupo Fabulosa Geração", "Candidate-se ao Serviço de Apoio Domiciliário — Grupo Fabulosa Geração. Envie o seu CV.", "ad-tecnica") + header("recrutamento.html") + page_hero(
        "Recrutamento", "Faça parte da nossa equipa", "Procuramos pessoas com vocação para cuidar.", "fg-auxiliar-sorriso", "center 25%") + f"""
  <section class="section">
    <div class="container rec-grid">
      <div>
        <p class="eyebrow">Trabalhar connosco</p>
        <h2 class="section__title">Cuidar é a nossa profissão — e a nossa vocação</h2>
        <p>No Apoio Domiciliário do Grupo Fabulosa Geração, cada profissional faz a diferença na vida de uma pessoa e da sua família. Se se identifica com os nossos valores de humanidade, respeito e profissionalismo, gostávamos de o conhecer.</p>
        <ul class="rec-perks">
          <li><i>{ico("team")}</i><div><b>Equipa próxima</b><span>Integração acompanhada e espírito de entreajuda.</span></div></li>
          <li><i>{ico("cap")}</i><div><b>Formação contínua</b><span>Formação em geriatria e cuidados ao domicílio.</span></div></li>
          <li><i>{ico("car")}</i><div><b>Meios próprios</b><span>Viaturas do serviço para as deslocações.</span></div></li>
          <li><i>{ico("companhia")}</i><div><b>Um grupo sólido</b><span>Mais de 12 anos de experiência do Grupo Fabulosa Geração.</span></div></li>
        </ul>
      </div>

      <form class="contact__form" data-sad-form data-endpoint="{C['endpoint_recrutamento']}" enctype="multipart/form-data" novalidate
            data-ok-title="Candidatura enviada" data-ok-text="Obrigado pelo seu interesse! Recebemos a sua candidatura e entraremos em contacto caso o seu perfil corresponda às nossas necessidades.">
        <h3 style="font-size:1.4rem">Formulário de candidatura</h3>
        <input type="hidden" name="_subject" value="Nova candidatura — Apoio Domiciliário — Grupo Fabulosa Geração" />
        <label>Nome completo *<input type="text" name="nome" required autocomplete="name" /></label>
        <label>Email *<input type="email" name="email" required autocomplete="email" /></label>
        <label>Telefone *<input type="tel" name="telefone" required autocomplete="tel" pattern="[0-9 +()-]{{9,}}" /></label>
        <label>Função a que se candidata *<select name="funcao" required><option value="">Selecione</option>{opts}</select></label>
        <label>Mensagem de apresentação<textarea name="mensagem" rows="4"></textarea></label>
        <label>Curriculum Vitae (CV) *
          <span class="file-drop"><input type="file" name="cv" accept=".pdf,.doc,.docx,application/pdf,application/msword,application/vnd.openxmlformats-officedocument.wordprocessingml.document" required />
          <span data-file-label>Arraste o ficheiro ou <b>clique para escolher</b><br /><small>PDF, DOC ou DOCX · máx. 5 MB</small></span></span>
        </label>
        {HONEYPOT}
        <label class="consent"><input type="checkbox" name="consentimento" required /> <span>{CONSENT.format(fim="efeitos de recrutamento e seleção. Os dados são conservados apenas pelo tempo necessário a este processo")}</span></label>
        <button type="submit" class="btn btn--primary">Enviar candidatura</button>
        <p class="form-note">* Campos obrigatórios. Não pedimos NIF nem outros dados desnecessários nesta fase.</p>
      </form>
    </div>
  </section>
""" + footer()


def p_contactos():
    assuntos = ["Pedido de informações", "Pedido de avaliação / orçamento"] + [s[2] for s in SERVICOS] + ["Outro assunto"]
    opts = "".join(f"<option>{a}</option>" for a in assuntos)
    return head("Contacte-nos — Apoio Domiciliário | Grupo Fabulosa Geração", "Contactos, morada e formulário de pedido de informação do Serviço de Apoio Domiciliário — Grupo Fabulosa Geração.", "ad-carrinha-lateral") + header("contactos.html") + page_hero(
        "Contacte-nos", "Estamos aqui para ajudar", "Fale connosco para esclarecer dúvidas ou pedir uma avaliação sem compromisso.", "ad-carro-logo", "center 45%") + f"""
  <section class="section section--alt" id="contactos">
    <div class="container contact">
      <div class="contact__info">
        <p class="eyebrow">Contactos</p>
        <h2 class="section__title">Fale connosco</h2>
        <p class="section__lead">Responderemos ao seu pedido com a maior brevidade possível.</p>
        <ul class="contact__list">
          <li><strong>Telefones</strong>{TEL(C['tel1'])} · {TEL(C['tel2'])} · {TEL(C['tel3'])}</li>
          <li><strong>Email</strong><a href="mailto:{C['email']}">{C['email']}</a></li>
          <li><strong>Morada</strong>{C['morada']}</li>
          <li><strong>WhatsApp</strong><a href="https://wa.me/{C['whatsapp']}?text={quote(C['wa_msg'])}" target="_blank" rel="noopener">Enviar mensagem →</a></li>
          <li><strong>Redes sociais</strong><a href="{C['facebook']}">Facebook</a> · <a href="{C['instagram']}">Instagram</a></li>
        </ul>
      </div>

      <form class="contact__form" data-sad-form data-endpoint="{C['endpoint_contacto']}" novalidate
            data-ok-title="Pedido enviado" data-ok-text="Obrigado pelo seu contacto! A nossa equipa irá responder-lhe com a maior brevidade possível.">
        <input type="hidden" name="_subject" value="Pedido de informação — Apoio Domiciliário — Grupo Fabulosa Geração" />
        <label>Nome completo *<input type="text" name="nome" required autocomplete="name" /></label>
        <label>Email *<input type="email" name="email" required autocomplete="email" /></label>
        <label>Telefone<input type="tel" name="telefone" autocomplete="tel" /></label>
        <label>Assunto *<select name="assunto" id="assunto" required><option value="">Selecione</option>{opts}</select></label>
        <label>Mensagem *<textarea name="mensagem" rows="5" required></textarea></label>
        {HONEYPOT}
        <label class="consent"><input type="checkbox" name="consentimento" required /> <span>{CONSENT.format(fim="efeitos de resposta a este pedido")}</span></label>
        <button type="submit" class="btn btn--primary">Enviar pedido de informação</button>
      </form>
    </div>
    <div class="container">
      <div class="map">
        <iframe title="Localização — Apoio Domiciliário | Grupo Fabulosa Geração" src="https://www.google.com/maps?q={quote(C['mapa'])}&output=embed" width="100%" height="380" style="border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
      </div>
    </div>
  </section>
  {S["plano"]("")}
  <script>
    // pré-selecionar o assunto vindo de "Pedir informações" num serviço
    (function(){{var q=new URLSearchParams(location.search),a=q.get("assunto"),pl=q.get("plano"),s=document.getElementById("assunto"),m=document.querySelector("textarea[name=mensagem]");if(pl){{a="Pedido de avaliação / orçamento";if(m)m.value=pl;}}if(a&&s){{[].forEach.call(s.options,function(o){{if(o.text===a)s.value=a;}});}}}})();
  </script>
""" + footer()


def legal(fname, title, body):
    return head(title + " — Apoio Domiciliário | Grupo Fabulosa Geração", title, "ad-sala") + header("") + f"""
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
      <h2>Responsável pelo tratamento</h2><p>Grupo Fabulosa Geração — Apoio Domiciliário, {C['morada'].replace('<br />', ', ')}. Contacto: <a href="mailto:{C['email']}">{C['email']}</a>.</p>
      <h2>Dados recolhidos e finalidades</h2>
      <ul><li><strong>Pedidos de informação:</strong> nome, email, telefone, assunto e mensagem — para responder ao pedido.</li>
      <li><strong>Candidaturas:</strong> nome, email, telefone, função, mensagem e CV — para recrutamento e seleção.</li></ul>
      <p>Não recolhemos dados desnecessários (por exemplo, NIF) através do site.</p>
      <h2>Fundamento e conservação</h2><p>O tratamento baseia-se no seu consentimento. Os pedidos de informação são conservados pelo tempo necessário à resposta; as candidaturas até ao fim do processo de recrutamento (máx. 12 meses, salvo autorização para conservação adicional).</p>
      <h2>Os seus direitos</h2><p>Pode pedir acesso, retificação, apagamento, limitação, portabilidade ou retirar o consentimento a qualquer momento, por email. Tem ainda direito a apresentar reclamação à CNPD (www.cnpd.pt).</p>
      <h2>Fotografias</h2><p>As imagens de utentes são publicadas apenas com autorização expressa do próprio ou do seu representante.</p>
"""
COOK = """
      <h2>O que são cookies</h2><p>Pequenos ficheiros guardados no seu navegador para que o site funcione corretamente.</p>
      <h2>Cookies utilizados</h2>
      <ul><li><strong>Essenciais:</strong> guardam a sua escolha sobre este aviso (armazenamento local).</li>
      <li><strong>Terceiros:</strong> o mapa do Google Maps (página de contactos) e o tipo de letra Google Fonts podem definir cookies próprios.</li></ul>
      <p>Não utilizamos cookies de publicidade. Pode apagar ou bloquear cookies nas definições do seu navegador.</p>
"""
LEGAL = f"""
      <p><span class="todo">Dados oficiais a fornecer pela entidade — conteúdo provisório.</span></p>
      <h2 id="seguranca-social">Segurança Social e licenciamento</h2><p>Resposta social de Serviço de Apoio Domiciliário, sujeita a licenciamento e fiscalização do Instituto da Segurança Social, I.P. Licença de funcionamento nº <span class="todo">[a confirmar]</span>.</p>
      <h2 id="livro-reclamacoes">Livro de Reclamações</h2><p>Disponível em formato físico nas nossas instalações e em formato eletrónico em <a href="https://www.livroreclamacoes.pt" target="_blank" rel="noopener">www.livroreclamacoes.pt</a>.</p>
      <h2 id="canal-denuncias">Canal de Denúncias</h2><p>Nos termos da Lei n.º 93/2021, as denúncias de infrações podem ser feitas de forma confidencial através de <span class="todo">[email / plataforma a indicar]</span>.</p>
      <h2 id="cumprimento-normativo">Programa de Cumprimento Normativo</h2><p>Nos termos do Decreto-Lei n.º 109-E/2021, a entidade dispõe de um Programa de Cumprimento Normativo. <span class="todo">[documento/link a fornecer]</span></p>
"""

PAGES = {
    "index.html": p_index,
    "opcao-b.html": p_opcao_b,
    "opcao-c.html": p_opcao_c,
    "sobre.html": p_sobre,
    "servicos.html": p_servicos,
    "galeria.html": p_galeria,
    "testemunhos.html": p_testemunhos,
    "recrutamento.html": p_recrutamento,
    "contactos.html": p_contactos,
    "privacidade.html": lambda: legal("privacidade.html", "Política de Privacidade", PRIV),
    "cookies.html": lambda: legal("cookies.html", "Política de Cookies", COOK),
    "informacao-legal.html": lambda: legal("informacao-legal.html", "Informação Legal", LEGAL),
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        (HERE / name).write_text(responsive(fn()), encoding="utf-8")
        print("ok", name)
