#!/usr/bin/env python3
"""Gera as 6 paginas individuais das instituicoes (design v2, fotos reais)."""
import os

OUT = os.path.join(os.path.dirname(__file__), "instituicoes")
os.makedirs(OUT, exist_ok=True)
IMG = "../assets/img/"
# fotos verticais ocupam 2 linhas no mosaico da galeria
PORTRAIT = {
    "real/fg-fisioterapia-1", "real/fg-apoio-refeicao", "real/fg-fisioterapia-2", "real/fg-cuidados",
    "real/fg-maos", "real/fg-santos-populares", "real/fg-auxiliar-sorriso", "real/fg-atividade-arcos",
    "real/fg-atividade-utente", "real/fg-atividade-sorriso", "real/fg-retrato", "real/fg-caminhada",
    "real/ra-retrato-1", "real/ra-retrato-2", "real/ra-retrato-3", "real/ra-retrato-4", "real/ra-revista",
    "real/ra-retrato-5", "real/ra-cuidado", "real/ra-retrato-6", "real/ss-retrato", "real/ss-passeio",
    "real/ad-carro-palmeiras", "real/ad-carrinha",
}

def sm(path):
    """versão leve (900px) para miniaturas; o stock não tem."""
    return path + "-sm" if path.startswith("real/") else path
GROUP_ADDR = "Rua Alves Torgo, nº 14 – r/c Dto.<br>1000-033 Lisboa"

ICONS = {
    "Enfermagem": "🩺", "Enfermagem ao domicílio": "🩺", "Fisioterapia": "🧘",
    "Serviço Social": "🤝", "Cuidados 24 horas": "🕐", "Alojamento permanente": "🏠",
    "Atividades e convívio": "🎶", "Apoio à família": "💬", "Higiene e conforto": "🧼",
    "Apoio na alimentação": "🍽️", "Companhia e acompanhamento": "🤝",
    "Apoio e acompanhamento": "🤝", "Articulação com as instituições": "🔗",
}

# slug, num, nome, tagline, desc, servicos[], tel, email, hero_img, galeria[]
INSTS = [
    ("fabulosa-geracao", "01", "Fabulosa Geração",
     "A instituição que dá nome e identidade ao grupo.",
     "A Fabulosa Geração é o rosto do grupo: há mais de 12 anos a cuidar de pessoas idosas e dependentes na região de Lisboa e Setúbal, com uma equipa especializada e cuidados disponíveis 24 horas por dia. É daqui que nasce o compromisso que une todas as nossas respostas.",
     ["Enfermagem", "Fisioterapia", "Serviço Social", "Cuidados 24 horas"],
     "213 529 212", "fabulosageracao@gfg.pt", "real/fg-festa-jardim",
     ["real/fg-auxiliar-sorriso", "real/fg-atividade-arcos", "real/fg-refeicao", "real/fg-cuidados",
      "real/fg-santos-populares", "real/fg-fisioterapia-2", "real/fg-atividade-sorriso", "real/fg-maos",
      "real/fg-apoio-refeicao", "real/fg-caminhada", "real/fg-atividade-utente", "real/fg-fisioterapia-1",
      "real/fg-retrato"]),

    ("feliz-manjerico", "02", "Feliz Manjerico",
     "Residência de idosos com cuidado próximo e personalizado.",
     "A Residência Feliz Manjerico oferece um ambiente acolhedor e familiar, com acompanhamento permanente e cuidados personalizados a cada utente. Um espaço pensado para o bem-estar, a segurança e a dignidade de quem nele vive.",
     ["Alojamento permanente", "Enfermagem", "Atividades e convívio", "Apoio à família"],
     "925 820 850", "felizmanjerico@gfg.pt", "real/fm-fachada",
     ["real/fm-abraco-1", "real/fm-equipa", "real/fm-coracao", "real/fm-abraco-2", "real/fm-fachada"]),

    ("casa-repouso-santa-sofia", "03", "Casa de Repouso Santa Sofia",
     "Estrutura residencial com acompanhamento permanente.",
     "A Casa de Repouso Santa Sofia proporciona uma resposta residencial completa, com equipa de saúde presente e um dia a dia tranquilo, ativo e cuidado. Conforto, proximidade e profissionalismo ao serviço de cada residente.",
     ["Alojamento permanente", "Enfermagem", "Fisioterapia", "Cuidados 24 horas"],
     "213 529 212", "casaderepousostasofia@gmail.com", "real/ss-carinho",
     ["real/ss-passeio", "real/ss-equipa", "real/ss-retrato", "real/ss-refeicao", "real/ss-convivio",
      "real/ss-carinho", "real/ss-fachada"]),

    ("recanto-anciao", "04", "Recanto de Ancião",
     "Um espaço de conforto, convívio e cuidados diferenciados.",
     "O Recanto de Ancião é um espaço dedicado ao conforto e ao convívio, com cuidados diferenciados e uma atenção verdadeiramente centrada na pessoa. Um lugar onde cada dia é vivido com qualidade e tranquilidade.",
     ["Alojamento permanente", "Enfermagem", "Atividades e convívio", "Serviço Social"],
     "213 529 212", "fabulosageracao@gfg.pt", "real/ra-equipa",
     ["real/ra-retrato-3", "real/ra-retrato-2", "real/ra-cuidado", "real/ra-retrato-1", "real/ra-revista",
      "real/ra-retrato-4", "real/ra-retrato-5", "real/ra-retrato-6", "real/ra-equipa"]),

    ("apoio-domiciliario-santa-sofia", "05", "Apoio Domiciliário Santa Sofia",
     "Cuidados e apoio no conforto da própria casa.",
     "O Apoio Domiciliário Santa Sofia leva o cuidado a casa de quem dele precisa: higiene, alimentação, acompanhamento e companhia, com a mesma qualidade e profissionalismo de todas as respostas do grupo — sem o utente ter de sair do seu ambiente.",
     ["Higiene e conforto", "Apoio na alimentação", "Enfermagem ao domicílio", "Companhia e acompanhamento"],
     "936 054 233", "fabulosageracao@gfg.pt", "real/ad-sala",
     ["real/ad-utente-sorriso", "real/ad-visita", "real/ad-carro-palmeiras", "real/ad-carrinha-lateral",
      "real/ad-tecnica", "real/ad-carrinha", "real/ad-carro-logo", "real/ad-sala"]),

    ("lasc", "06", "LASC",
     "Entidade integrante do Grupo Fabulosa Geração.",
     "A LASC integra o Grupo Fabulosa Geração, reforçando a nossa capacidade de resposta no apoio e acompanhamento sénior. Partilha os mesmos valores de humanidade, respeito e proximidade que orientam todo o grupo.",
     ["Apoio e acompanhamento", "Serviço Social", "Articulação com as instituições", "Apoio à família"],
     # LASC: ainda sem fotos reais — mantém o stock até chegarem
     "213 529 212", "fabulosageracao@gfg.pt", "stock/p-6129646",
     ["stock/p-7551686", "stock/p-7345450", "stock/p-9893525", "stock/p-7345474", "stock/p-5790824", "stock/p-7551583"]),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="pt">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{name} — Grupo Fabulosa Geração</title>
  <meta name="description" content="{tagline}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{name} — Grupo Fabulosa Geração" />
  <meta property="og:description" content="{tagline}" />
  <meta property="og:image" content="{IMG}{hero}.jpg" />
  <meta property="og:locale" content="pt_PT" />
  <link rel="icon" type="image/png" href="../assets/logo/favicon-512.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../styles.css" />
</head>
<body>
  <div class="topbar">
    <div class="container topbar__inner">
      <div class="topbar__contacts">
        <a href="tel:+351213529212">213 529 212</a><span class="sep">·</span>
        <a href="mailto:fabulosageracao@gfg.pt">fabulosageracao@gfg.pt</a>
      </div>
      <div class="topbar__meta">Lisboa · Setúbal — Cuidados 24h</div>
    </div>
  </div>

  <header class="header" id="header">
    <div class="container header__inner">
      <a href="../index.html" class="brand" aria-label="Grupo Fabulosa Geração — início">
        <img src="../assets/logo/fabulosa-geracao-simbolo.png" alt="Grupo Fabulosa Geração" class="brand__mark" />
        <span class="brand__name">Grupo Fabulosa<br />Geração</span>
      </a>
      <a class="header-call" href="tel:+351213529212" aria-label="Ligar para o 213 529 212"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg><span>Ligar</span></a>
      <button class="nav-toggle" id="navToggle" aria-label="Abrir menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
      <nav class="nav" id="nav">
        <ul class="nav__list">
          <li><a href="../index.html#home" class="nav__link">Home</a></li>
          <li><a href="../index.html#sobre" class="nav__link">Sobre Nós</a></li>
          <li><a href="../index.html#grupo" class="nav__link is-active">Grupo Fabulosa Geração</a></li>
          <li><a href="../index.html#servicos" class="nav__link">Serviços</a></li>
          <li><a href="../index.html#galeria" class="nav__link">Galeria</a></li>
          <li><a href="../index.html#contactos" class="nav__link nav__cta">Contacte-nos</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <section class="inst-hero">
    <div class="inst-hero__media"><img src="{IMG}{hero}.jpg" alt="{name}" /></div>
    <div class="inst-hero__ov"></div>
    <div class="container">
      <a href="../index.html#grupo" class="inst-hero__back">← Voltar ao Grupo</a>
      <span class="inst-hero__n">Instituição {num}</span>
      <h1>{name}</h1>
      <p>{tagline}</p>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div class="split__media"><img src="{IMG}{gal0}.jpg" alt="{name}" loading="lazy" data-parallax style="object-position:center 30%" /></div>
      <div class="split__text">
        <p class="eyebrow">Apresentação</p>
        <h2>Sobre a instituição</h2>
        <p>{desc}</p>
        <a href="../index.html#contactos" class="btn btn--primary">Pedir informações</a>
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="section__head">
        <p class="eyebrow">Serviços</p>
        <h2 class="section__title">Serviços disponíveis</h2>
      </div>
      <div class="svc-grid">
        {services}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section__head">
        <p class="eyebrow">Galeria</p>
        <h2 class="section__title">Espaços e momentos</h2>
        <p class="section__lead">Clique numa imagem para ampliar.</p>
      </div>
      <div class="gallery" id="gallery">
        {gallery}
      </div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container contact">
      <div class="contact__info">
        <p class="eyebrow">Contactos</p>
        <h2 class="section__title">Fale connosco</h2>
        <ul class="contact__list">
          <li><strong>Morada</strong>{address}</li>
          <li><strong>Telefone</strong><a href="tel:+351{phone_raw}">{phone}</a></li>
          <li><strong>Email</strong><a href="mailto:{email}">{email}</a></li>
          <li><strong>Horário</strong>Cuidados 24 horas · 7 dias por semana</li>
        </ul>
        <a href="../index.html#contactos" class="btn btn--primary" style="margin-top:22px">Pedir informações</a>
      </div>
      <div class="map">
        <iframe title="Localização" src="https://www.google.com/maps?q=Rua%20Alves%20Torgo%2014%2C%201000-033%20Lisboa&output=embed" width="100%" height="360" style="border:0" loading="lazy"></iframe>
      </div>
    </div>
  </section>

  <footer class="footer">
    <div class="container footer__inner">
      <div class="footer__brand"><img src="../assets/logo/fabulosa-geracao-logo.png" alt="Grupo Fabulosa Geração" /><p>Cuidar, acompanhar e proporcionar qualidade de vida em todas as etapas.</p></div>
      <div class="footer__col">
        <h4>Navegação</h4>
        <a href="../index.html#sobre">Sobre Nós</a>
        <a href="../index.html#grupo">O Grupo</a>
        <a href="../index.html#servicos">Serviços</a>
        <a href="../index.html#contactos">Contacte-nos</a>
      </div>
      <div class="footer__col">
        <h4>Contactos</h4>
        <span>Rua Alves Torgo, nº 14 – r/c Dto.<br />1000-033 Lisboa</span>
        <a href="tel:+351213529212">213 529 212</a>
        <a href="mailto:fabulosageracao@gfg.pt">fabulosageracao@gfg.pt</a>
      </div>
    </div>
    <div class="footer__bar"><div class="container">© <span id="year"></span> Grupo Fabulosa Geração · Cuidar, acompanhar e proporcionar qualidade de vida.</div></div>
  </footer>

  <a class="wa-float" href="https://wa.me/351936054233?text=Ol%C3%A1%2C%20gostaria%20de%20obter%20informa%C3%A7%C3%B5es%20sobre%20o%20Grupo%20Fabulosa%20Gera%C3%A7%C3%A3o." target="_blank" rel="noopener" aria-label="Falar connosco no WhatsApp">
    <svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor"><path d="M16.004 0h-.008C7.174 0 0 7.176 0 16c0 3.49 1.125 6.73 3.04 9.37L1.05 31.3l6.14-1.962A15.9 15.9 0 0 0 16.004 32C24.83 32 32 24.822 32 16S24.83 0 16.004 0zm9.31 22.597c-.386 1.09-1.92 1.994-3.144 2.258-.836.178-1.93.32-5.61-1.205-4.71-1.95-7.744-6.737-7.98-7.048-.227-.31-1.906-2.54-1.906-4.846s1.21-3.44 1.64-3.91c.353-.388.94-.565 1.5-.565.182 0 .345.01.49.017.43.018.646.044.93.724.354.84 1.205 2.91 1.306 3.12.103.21.172.456.034.766-.13.31-.244.448-.456.69-.212.243-.4.43-.612.69-.195.23-.414.48-.17.9.244.42 1.084 1.787 2.327 2.894 1.606 1.43 2.923 1.874 3.396 2.085.353.157.772.122 1.05-.183.353-.388.788-1.03 1.23-1.662.31-.45.704-.505 1.11-.353.42.152 2.655 1.252 3.108 1.478.453.226.754.336.867.525.11.19.11 1.09-.276 2.18z"/></svg>
  </a>

  <div class="lightbox" id="lightbox" aria-hidden="true">
    <button class="lightbox__close" id="lbClose" aria-label="Fechar">&times;</button>
    <button class="lightbox__nav lightbox__prev" id="lbPrev" aria-label="Anterior">&#8249;</button>
    <figure class="lightbox__figure"><img id="lbImg" src="" alt="" /><figcaption class="lightbox__cap" id="lbCap"></figcaption></figure>
    <button class="lightbox__nav lightbox__next" id="lbNext" aria-label="Seguinte">&#8250;</button>
  </div>

  <script src="../script.js"></script>
</body>
</html>
"""

for slug, num, name, tagline, desc, services, phone, email, hero, gallery in INSTS:
    svc_html = "\n        ".join(
        f'<div class="svc"><div class="svc__icon">{ICONS.get(s,"✦")}</div><h3>{s}</h3></div>'
        for s in services
    )
    gal_html = "\n        ".join(
        f'<button class="gallery__item{" is-tall" if g in PORTRAIT else ""}" data-inst="{name}">'
        f'<img src="{IMG}{sm(g)}.jpg" data-full="{IMG}{g}.jpg" alt="{name}" loading="lazy" /></button>'
        for g in gallery[1:]
    )
    page = (TEMPLATE
            .replace("{IMG}", IMG).replace("{name}", name).replace("{num}", num)
            .replace("{tagline}", tagline).replace("{desc}", desc)
            .replace("{services}", svc_html).replace("{gallery}", gal_html)
            .replace("{hero}", hero).replace("{gal0}", gallery[0])
            .replace("{address}", GROUP_ADDR)
            .replace("{phone_raw}", phone.replace(" ", "")).replace("{phone}", phone)
            .replace("{email}", email))
    with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)
    print("gerado:", slug + ".html")

print("\n6 páginas (design v2) criadas.")
