# -*- coding: utf-8 -*-
"""Secções partilhadas (Proposta A e B) e ícones SVG. Importado por build_sad.py."""
from urllib.parse import quote

P = {
    "cognitiva": '<path d="M9.5 3.5A3 3 0 0 0 6.6 6 3 3 0 0 0 4.5 9a3 3 0 0 0 .6 4.6A3 3 0 0 0 7.5 18a2.5 2.5 0 0 0 4.5 1.5V5a2.5 2.5 0 0 0-2.5-1.5z"/><path d="M14.5 3.5A3 3 0 0 1 17.4 6a3 3 0 0 1 2.1 3 3 3 0 0 1-.6 4.6A3 3 0 0 1 16.5 18a2.5 2.5 0 0 1-4.5 1.5"/>',
    "fisioterapia": '<circle cx="13" cy="4" r="2"/><path d="M7 21l3-7 3 2v5"/><path d="M6 11l3-3h4l3 4 3 1"/><path d="M10 14l1-6"/>',
    "medico": '<path d="M5 3v5a4 4 0 0 0 8 0V3"/><path d="M9 12v2a5 5 0 0 0 10 0v-2"/><circle cx="19" cy="10" r="2"/>',
    "nutricao": '<path d="M12 7c-2.5-1.8-8-1.5-8 4.5C4 16 7 21 10 21c1 0 1.4-.5 2-.5s1 .5 2 .5c3 0 6-5 6-9.5C20 5.5 14.5 5.2 12 7z"/><path d="M12 7c0-2 1-3.5 3-4"/>',
    "higiene": '<path d="M12 3s-6 6.5-6 11a6 6 0 0 0 12 0c0-4.5-6-11-6-11z"/><path d="M9 14a3 3 0 0 0 3 3"/>',
    "exterior": '<path d="M5 16h14v-4l-2-5H7l-2 5z"/><path d="M5 12h14"/><circle cx="8" cy="16.5" r="1.6"/><circle cx="16" cy="16.5" r="1.6"/>',
    "medicacao": '<rect x="3" y="9" width="18" height="7" rx="3.5" transform="rotate(-35 12 12.5)"/><path d="M9.5 8.5l5 7"/>',
    "companhia": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "team": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5a5 5 0 0 1 5 5"/>',
    "home": '<path d="M4 11l8-7 8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-5h4v5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "shield": '<path d="M12 3l7 3v5c0 5-3 8.5-7 10-4-1.5-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A16 16 0 0 1 4 5a1 1 0 0 1 1-1z"/>',
    "chat": '<path d="M4 5h16v11H8l-4 4z"/><path d="M8 9h8M8 12h5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
    "plan": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "paw": '<circle cx="5.5" cy="10" r="1.8"/><circle cx="9" cy="5.5" r="1.8"/><circle cx="15" cy="5.5" r="1.8"/><circle cx="18.5" cy="10" r="1.8"/><path d="M12 11c-3 0-6 4.5-6 7a2.5 2.5 0 0 0 3.5 2.2c1.6-.6 3.4-.6 5 0A2.5 2.5 0 0 0 18 18c0-2.5-3-7-6-7z"/>',
    "music": '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    "hand": '<path d="M7 11V6a1.5 1.5 0 0 1 3 0v4"/><path d="M10 10V4.5a1.5 1.5 0 0 1 3 0V10"/><path d="M13 10V5.5a1.5 1.5 0 0 1 3 0V11"/><path d="M16 11V8a1.5 1.5 0 0 1 3 0v6a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-2.7L3.5 14a1.5 1.5 0 0 1 2.5-1.7L7 14"/>',
    "quote": '<path d="M7 7h4v4c0 3-1.5 5-4 6"/><path d="M14 7h4v4c0 3-1.5 5-4 6"/>',
    "play": '<path d="M8 5l11 7-11 7z"/>',
    "car": '<path d="M5 16h14v-4l-2-5H7l-2 5z"/><path d="M5 12h14"/><circle cx="8" cy="16.5" r="1.6"/><circle cx="16" cy="16.5" r="1.6"/>',
}
SVC_ICON = {"estimulacao-cognitiva": "cognitiva", "fisioterapia": "fisioterapia", "medico-ao-domicilio": "medico",
            "nutricao": "nutricao", "higiene-e-conforto": "higiene", "acompanhamento-exterior": "exterior"}


def ico(name, cls="ico"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>')


STAR = '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3L2.8 9.5l6.4-.9z"/></svg>'


def testemunho_card(t, IMG=""):
    """t = (texto, nome, relação, foto opcional)."""
    texto, nome, rel, foto = (list(t) + [""])[:4]
    ini = "".join(w[0] for w in nome.replace("—", "").split()[:2]).upper()
    av = f'<img src="{IMG}{foto}-sm.jpg" alt="" loading="lazy" />' if foto else f"<span>{ini}</span>"
    return f"""
          <article class="svc-slide tcard">
            <span class="tcard__q">{ico('quote')}</span>
            <div class="tcard__stars" aria-label="5 estrelas">{STAR * 5}</div>
            <p class="tcard__txt">{texto}</p>
            <div class="tcard__by"><i class="tcard__av">{av}</i><b>{nome}<small>{rel}</small></b></div>
          </article>"""


def testemunhos(items, IMG="", alt="", link="testemunhos.html", title="O que dizem as famílias", lead="A confiança de quem nos conhece é o nosso maior orgulho."):
    cards = "".join(testemunho_card(t, IMG) for t in items)
    more = f'<p class="tnote"><a href="{link}" class="btn btn--outline-ink">Ver todos os testemunhos</a></p>' if link else ""
    return f"""
  <section class="section {alt}" id="testemunhos">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Testemunhos</p>
        <h2 class="section__title">{title}</h2>
        <p class="section__lead">{lead}</p>
      </div>
      <div class="svc-car tcar" data-svc-car data-autoplay="7000">
        <button class="svc-car__btn svc-car__side svc-car__side--prev" data-prev aria-label="Testemunho anterior">&#8249;</button>
        <div class="svc-car__track" aria-label="Testemunhos">{cards}
        </div>
        <button class="svc-car__btn svc-car__side svc-car__side--next" data-next aria-label="Testemunho seguinte">&#8250;</button>
        <div class="svc-car__nav">
          <div class="svc-car__dots"></div>
          <div class="svc-car__progress" aria-hidden="true"><i></i></div>
          <div class="svc-car__arrows"><button class="svc-car__btn" data-prev aria-label="Testemunho anterior">&#8249;</button><button class="svc-car__btn" data-next aria-label="Testemunho seguinte">&#8250;</button></div>
        </div>
      </div>
      <p class="tnote tnote--demo">Exemplos ilustrativos — a substituir por testemunhos reais e autorizados.</p>
      {more}
    </div>
  </section>"""


def testemunhos_page(items, IMG, form_endpoint, consent, honeypot, inst):
    cards = "".join(testemunho_card(t, IMG).replace('class="svc-slide tcard"', 'class="tcard"') for t in items)
    return f"""
  <section class="section">
    <div class="container">
      <div class="tgrid">{cards}
      </div>
      <p class="tnote tnote--demo">Exemplos ilustrativos — a substituir por testemunhos reais e autorizados.</p>
    </div>
  </section>
  <section class="section section--alt" id="deixar-testemunho">
    <div class="container contact">
      <div class="contact__info">
        <p class="eyebrow">Partilhe a sua experiência</p>
        <h2 class="section__title">Deixe o seu testemunho</h2>
        <p class="section__lead">A sua opinião ajuda outras famílias a decidir com confiança. Os testemunhos só são publicados depois de revistos e com a sua autorização.</p>
      </div>
      <form class="contact__form" data-sad-form data-endpoint="{form_endpoint}" novalidate
            data-ok-title="Obrigado pelo seu testemunho" data-ok-text="Recebemos a sua mensagem. Depois de revista, e com a sua autorização, poderá ser publicada no site.">
        <input type="hidden" name="_subject" value="Novo testemunho — {inst}" />
        <label>Nome *<input type="text" name="nome" required autocomplete="name" /></label>
        <label>Relação com a instituição *<select name="relacao" required><option value="">Selecione</option><option>Familiar de utente</option><option>Utente</option><option>Amigo / visita</option><option>Outro</option></select></label>
        <label>Email *<input type="email" name="email" required autocomplete="email" /></label>
        <label>O seu testemunho *<textarea name="testemunho" rows="5" required></textarea></label>
        {honeypot}
        <label class="consent"><input type="checkbox" name="publicacao" required /> <span>Autorizo a publicação deste testemunho no site, identificado pelo meu primeiro nome e relação com a instituição.</span></label>
        <label class="consent"><input type="checkbox" name="consentimento" required /> <span>{consent}</span></label>
        <button type="submit" class="btn btn--primary">Enviar testemunho</button>
      </form>
    </div>
  </section>"""


def make(C, SERVICOS, IMG):
    """Devolve as funções de secção já ligadas aos dados do site."""
    wa = lambda msg: f"https://wa.me/{C['whatsapp']}?text={quote(msg)}"
    S = {}

    def carousel(link_prefix="servicos.html#", variant=""):
        slides = "".join(f"""
          <article class="svc-slide">
            <div class="svc-slide__img"><span class="svc-slide__n">{n}</span><img src="{IMG}{img}-sm.jpg" alt="{t}" loading="lazy" style="object-position:{pos}" /></div>
            <div class="svc-slide__body"><span class="svc-slide__ico">{ico(SVC_ICON[sid])}</span><h3>{t}</h3><p>{short}</p><a class="svc-slide__link" href="{link_prefix}{sid}">Saber mais {ico('arrow','ico ico--sm')}</a></div>
          </article>""" for sid, n, t, short, img, pos, *_ in SERVICOS)
        return f"""
      <div class="svc-car {variant}" data-svc-car data-autoplay="6000">
        <button class="svc-car__btn svc-car__side svc-car__side--prev" data-prev aria-label="Serviço anterior">&#8249;</button>
        <div class="svc-car__track" aria-label="Serviços">{slides}
        </div>
        <button class="svc-car__btn svc-car__side svc-car__side--next" data-next aria-label="Serviço seguinte">&#8250;</button>
        <div class="svc-car__nav">
          <div class="svc-car__dots"></div>
          <div class="svc-car__progress" aria-hidden="true"><i></i></div>
          <div class="svc-car__arrows"><button class="svc-car__btn" data-prev aria-label="Serviço anterior">&#8249;</button><button class="svc-car__btn" data-next aria-label="Serviço seguinte">&#8250;</button></div>
        </div>
      </div>"""
    S["carousel"] = carousel

    def hero_card():
        return f"""
        <aside class="hero-card" aria-label="Contacto rápido">
          <p class="hero-card__t">Precisa de apoio para um familiar?</p>
          <p class="hero-card__s">Fale connosco — explicamos tudo, sem compromisso.</p>
          <a class="hero-card__row" href="tel:{C['tel2'][1]}"><span>{ico('phone')}</span><b>Ligar agora<small>{C['tel2'][0]}</small></b></a>
          <a class="hero-card__row" href="{wa(C['wa_msg'])}" target="_blank" rel="noopener"><span>{ico('chat')}</span><b>WhatsApp<small>Resposta por mensagem</small></b></a>
          <a class="hero-card__row" href="#plano"><span>{ico('plan')}</span><b>Montar o meu plano<small>Escolha o apoio de que precisa</small></b></a>
        </aside>"""
    S["hero_card"] = hero_card

    def trust():
        items = [("team", "Equipa qualificada", "Enfermagem, fisioterapia, nutrição e geriatria"),
                 ("plan", "Plano à medida", "Definido com a família, revisto sempre que preciso"),
                 ("car", "Viaturas próprias", "Chegamos a casa de cada utente"),
                 ("shield", "Experiência do grupo", "Mais de 12 anos a cuidar")]
        return '<section class="trust"><div class="container trust__grid">' + "".join(
            f'<div class="trust__item"><span>{ico(i)}</span><div><b>{t}</b><small>{d}</small></div></div>' for i, t, d in items) + "</div></section>"
    S["trust"] = trust

    def steps(alt=""):
        st = [("chat", "Contacto", "Ligue, envie mensagem ou monte o seu plano aqui no site."),
              ("home", "Avaliação em casa", "Visitamos o utente para conhecer a pessoa, a casa e as necessidades."),
              ("plan", "Plano à medida", "Definimos com a família os serviços, horários e frequência."),
              ("heart", "Acompanhamento", "Cuidamos todos os dias e mantemos a família sempre informada.")]
        P["heart"] = P["companhia"]
        items = "".join(f'<li class="step"><span class="step__ico">{ico(i)}</span><span class="step__n">0{k+1}</span><h3>{t}</h3><p>{d}</p></li>' for k, (i, t, d) in enumerate(st))
        return f"""
  <section class="section {alt}" id="como-funciona">
    <div class="container">
      <div class="section__head section__head--center">
        <p class="eyebrow">Como funciona</p>
        <h2 class="section__title">Começar é simples</h2>
        <p class="section__lead">Quatro passos para ter o apoio certo em casa, com tranquilidade.</p>
      </div>
      <ol class="steps" data-animate>{items}</ol>
    </div>
  </section>"""
    S["steps"] = steps

    def plano(alt="section--warm"):
        chips = [(s[2], SVC_ICON[s[0]]) for s in SERVICOS] + [("Administração de medicação", "medicacao"), ("Companhia e convívio", "companhia")]
        chip_html = "".join(f'<label class="pchip"><input type="checkbox" name="apoio" value="{t}" /><span>{ico(i)}{t}</span></label>' for t, i in chips)
        quem = "".join(f'<label class="ppill"><input type="radio" name="quem" value="{q}" /><span>{q}</span></label>' for q in ["Para mim", "Para o meu pai / mãe", "Para outro familiar"])
        freq = "".join(f'<label class="ppill"><input type="radio" name="freq" value="{q}" /><span>{q}</span></label>' for q in ["Algumas vezes por semana", "Todos os dias", "Várias vezes por dia", "Ainda não sei"])
        return f"""
  <section class="section {alt}" id="plano">
    <div class="container plan" data-plan data-wa="{C['whatsapp']}">
      <div class="plan__form">
        <p class="eyebrow">Plano de cuidados</p>
        <h2 class="section__title">Monte o plano de que precisa</h2>
        <p class="section__lead">Escolha as opções e envie-nos o pedido — preparamos uma proposta à medida, sem compromisso.</p>
        <fieldset><legend><i>1</i> Para quem é o apoio?</legend><div class="ppills">{quem}</div></fieldset>
        <fieldset><legend><i>2</i> De que apoio precisa? <small>(pode escolher vários)</small></legend><div class="pchips">{chip_html}</div></fieldset>
        <fieldset><legend><i>3</i> Com que frequência?</legend><div class="ppills">{freq}</div></fieldset>
      </div>
      <aside class="plan__sum" aria-live="polite">
        <div class="plan__sum-head">{ico('plan')}<div><b>O seu plano</b><small data-plan-step>0 de 3 passos</small></div></div>
        <div class="plan__meter"><i data-plan-meter></i></div>
        <p class="plan__who" data-plan-who>—</p>
        <ul class="plan__list" data-plan-list><li class="is-empty">Escolha pelo menos um apoio.</li></ul>
        <p class="plan__freq" data-plan-freq></p>
        <a class="btn btn--primary plan__go is-off" data-plan-go href="contactos.html">Pedir proposta {ico('arrow','ico ico--sm')}</a>
        <a class="btn btn--wa plan__go is-off" data-plan-wa href="#" target="_blank" rel="noopener">{ico('chat','ico ico--sm')} Enviar por WhatsApp</a>
      </aside>
    </div>
  </section>"""
    S["plano"] = plano

    def faq(alt=""):
        qs = [("Em que zonas prestam o serviço?", "Prestamos apoio domiciliário na região de Lisboa e Setúbal. Fale connosco para confirmar a sua zona."),
              ("Como é feita a avaliação inicial?", "Depois do primeiro contacto, um técnico visita o utente em casa para conhecer as suas necessidades, hábitos e rotinas. Com base nessa avaliação, propomos um plano de cuidados."),
              ("Quanto custa o serviço?", "O valor depende dos serviços escolhidos e da frequência. Após a avaliação, enviamos uma proposta clara e personalizada."),
              ("O serviço funciona aos fins de semana e feriados?", "Sim, o plano pode incluir fins de semana e feriados, de acordo com as necessidades do utente."),
              ("Posso alterar o plano mais tarde?", "Sempre. O plano é revisto com a família e ajustado sempre que as necessidades do utente mudam."),
              ("Os profissionais têm formação?", "Sim. A equipa é composta por profissionais qualificados — enfermeiros, fisioterapeutas, nutricionistas, técnicos de serviço social e ajudantes familiares com formação em geriatria.")]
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
    S["faq"] = faq

    def contact_cards():
        cards = [("phone", "Ligue-nos", f"{C['tel1'][0]} · {C['tel2'][0]}", f"tel:{C['tel2'][1]}", ""),
                 ("chat", "WhatsApp", "Envie-nos uma mensagem", wa(C['wa_msg']), ' target="_blank" rel="noopener"'),
                 ("mail", "Email", C['email'], f"mailto:{C['email']}", ""),
                 ("pin", "Morada", C['morada'].split('<br />')[0], f"https://www.google.com/maps?q={quote(C['mapa'])}", ' target="_blank" rel="noopener"')]
        return '<div class="ccards">' + "".join(f'<a class="ccard" href="{h}"{x}><span>{ico(i)}</span><b>{t}</b><small>{d}</small></a>' for i, t, d, h, x in cards) + "</div>"
    S["contact_cards"] = contact_cards
    return S


# ----- Fotos responsivas: o telemóvel descarrega a versão -sm (leve), o computador a grande -----
import re as _re
from pathlib import Path as _Path
_W = {}
def _w(name, root):
    if name not in _W:
        try:
            from PIL import Image
            _W[name] = (Image.open(root / f"{name}-sm.jpg").width, Image.open(root / f"{name}.jpg").width)
        except Exception:
            _W[name] = None
    return _W[name]


def responsive(html, img_prefix="../assets/img/real/"):
    root = _Path(__file__).resolve().parent.parent / "assets" / "img" / "real"
    def sub(m):
        name = m.group(1)
        if name.endswith("-sm") or "srcset" in m.group(0):
            return m.group(0)
        w = _w(name, root)
        if not w:
            return m.group(0)
        return (f'<img src="{img_prefix}{name}.jpg" srcset="{img_prefix}{name}-sm.jpg {w[0]}w, {img_prefix}{name}.jpg {w[1]}w" '
                f'sizes="(max-width: 760px) 300px, 100vw"')
    return _re.sub(r'<img src="' + _re.escape(img_prefix) + r'([\w-]+)\.jpg"', sub, html)
