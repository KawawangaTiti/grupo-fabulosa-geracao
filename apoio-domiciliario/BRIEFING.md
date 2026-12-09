# Website SAD — Serviço de Apoio Domiciliário (Santa Sofia)

Briefing recebido do cliente por WhatsApp em 09/12/2026 (texto do chefe + transcrição do áudio).

## Ideia-chave (áudio do chefe)
> "É para o apoio domiciliário. A ideia é fazer uma variante do site do Grupo Fabulosa Geração mas com as cores do apoio domiciliário. O layout e a experiência é género a outra. Não é para fazer um site completamente diferente, é para saber e perceber que estamos dentro do mesmo guarda-chuva."

- Mesma estrutura/layout/experiência do site GFG → só muda a paleta e o conteúdo.
- Referência visual/estética: website **Ofélia Residências Sénior** (menu dropdown, página de recrutamento).
- Design elegante, simples, intuitivo, centrado nas pessoas. Destaque: carrossel de serviços.

## 1. Conceito
Site institucional do SAD, estrutura muito semelhante ao GFG. Moderno, profissional, humanizado, transmitir confiança às famílias.

## 2. Header
Logótipo canto superior esquerdo · menu horizontal · fundo branco/claro · barra superior discreta com contactos e redes sociais.
Menu: **Home · Sobre Nós · Serviços · Galeria · Recrutamento · Contacte-nos**. Dropdown ao passar o rato (ref. Ofélia). Telemóvel: hambúrguer.

## 3. Home
Hero grande (foto/vídeo de apoio domiciliário, profissionais com idosos em casa), título, mensagem curta, botão "pedir informações".
Abaixo: apresentação do SAD · destaque dos serviços · equipa · ligação à galeria · CTA contacto.

## 4. Sobre Nós
Quem Somos · Missão · Visão · Valores · Apresentação do serviço · Fotos institucionais. Mesma estrutura da página Sobre Nós do GFG.

## 5. Serviços — CARROSSEL HORIZONTAL (secção principal)
Setas laterais + swipe no telemóvel, transições suaves, fotos com dimensões uniformes.
Cada serviço: foto, título, descrição curta, "saber mais".
- 01 Estimulação Cognitiva
- 02 Fisioterapia
- 03 Médico ao Domicílio
- 04 Nutrição
(Na carrinha também aparecem: apoio a acamados, higiene pessoal, acompanhamento exterior, administração de medicação, confeção de refeições, serviço médico e de enfermagem.)

## 6. Galeria
Grelha + lightbox + navegação. Conteúdo: serviços, profissionais em acompanhamento, atividades, proximidade/convívio, institucionais. Fotos reais com autorização de imagem.

## 7. Recrutamento ("Faça parte da nossa equipa")
Texto curto + formulário: nome, email, telefone, função, mensagem, upload CV (PDF/DOC/DOCX).
Envio para o email da organização. **Sem NIF**, sem dados desnecessários, consentimento RGPD, mensagem de confirmação.

## 8. Contacte-nos
Formulário: nome, email, telefone, assunto, mensagem, consentimento. Botão "Enviar pedido de informação".
Outras info: telefones, email, morada, mapa, redes sociais.

## 9. Botão WhatsApp flutuante
Canto inferior direito, todas as páginas. Mensagem: "Olá, gostaria de obter informações sobre o Serviço de Apoio Domiciliário."

## 10. Rodapé
Logótipo, contactos, ligações rápidas, Privacidade, Cookies, Livro de Reclamações, Canal de Denúncias, Programa de Cumprimento Normativo, identificação Segurança Social, nº licença (após confirmação).

## 11. Requisitos técnicos
Responsivo · painel de administração · gestão autónoma de fotos/textos/serviços · carrossel · formulários funcionais · upload CV validado · WhatsApp · SEO · velocidade · SSL · anti-spam · RGPD. Preparar integração futura com HubSpot CRM.

---

## Decisões tomadas (09/12/2026)
- Pasta `apoio-domiciliario/` dentro do mesmo repositório → https://kawawangatiti.github.io/grupo-fabulosa-geracao/apoio-domiciliario/
- Reaproveita `../styles.css` e `../script.js` do GFG; `sad.css` só troca a paleta e acrescenta carrossel/recrutamento.
- **Logótipo oficial recebido 09/12/2026 às ~17:56**: escudo "FG" do grupo em pêssego, dentro de círculo petróleo, texto "Grupo Fabulosa Geração / Apoio Domiciliário".
  → A marca do site é **"Grupo Fabulosa Geração — Apoio Domiciliário"** (não "Santa Sofia", que só aparece nas viaturas antigas).
  Ficheiros em `assets/`: `logo-sad-original.png` (o que o cliente enviou), `sad-logo-circulo.png` (rodapé), `sad-simbolo.png` (escudo pêssego, cabeçalho — recriado em alta resolução a partir do símbolo do grupo), `sad-simbolo-petroleo.png`, `favicon.png`.
- **Cores oficiais** (medidas no logótipo): petróleo `#005B6E` · verde-azulado do texto `#147080` · pêssego `#FBBDAE` · creme `#F1EDE4`.
- Páginas geradas por `build_sad.py` (editar CONFIG/SERVICOS e correr `python build_sad.py`). Páginas: index, sobre, servicos, galeria, recrutamento, contactos, privacidade, cookies, informacao-legal.

## Versão 2 (09/12/2026 à noite) — mais acabamento + Proposta B
- **Proposta A** (`index.html`): hero com cartão de contacto rápido, faixa de confiança, carrossel com autoplay/barra de progresso/ícones,
  "Como funciona" (4 passos animados), **"Monte o seu plano"** interativo (envia o pedido pré-preenchido para o formulário ou WhatsApp),
  FAQ, barra de leitura, ícones SVG próprios (sem emojis), banners interiores com migalhas e onda, atalhos fixos na página Serviços.
- **Proposta B** (`opcao-b.html`): visual claro e arejado ao estilo Ofélia (mais pêssego/creme), hero dividido com imagem orgânica,
  faixa de números, carrossel "em destaque" (slide central grande), "Porquê nós", galeria em faixa, banda de recrutamento, contactos em cartões.
  As páginas interiores são partilhadas pelas duas propostas.
- Textos das FAQ e dos passos são PROVISÓRIOS — validar com o cliente (ex.: fins de semana/feriados, zonas).

## Versão 3 (09/12/2026) — feedback: "está muito diferente do site do grupo"
- A e B passam a ser GÉMEAS das Propostas A e B do site do grupo (mesma estrutura, mesmas animações), só com cores/conteúdo do SAD.
- A: slideshow com legendas, 3 cartões, Quem Somos + Missão/Visão/Valores, carrossel de serviços, Como funciona + Monte o seu plano
  (o utilizador gostou), faixa de sorrisos em movimento, equipa, galeria com filtros, CTA, contactos com formulário e mapa.
- B: igual à B do grupo (hero com título por cima da foto, Porquê nós, CTA, galeria em MOVIMENTO, banda de recrutamento, contactos, rodapé com mini-galeria).
  Sem faixa "ver Proposta A". FAQ passou para Sobre Nós; plano também em Contacte-nos.
- Fotos: todas reais. "ad-*" = do Apoio Domiciliário; fisioterapia/refeições/estimulação/caminhada = fotos reais de OUTRAS casas do grupo
  → pedir ao cliente fotos destes serviços feitos em casa.

## Versão 4 — 3 propostas para o cliente
- A (index.html): gémea da A do grupo — tons escuros (petróleo), slideshow com legendas.
- B (opcao-b.html): estrutura da B do grupo mas identidade própria CLARA e QUENTE (creme/pêssego): cartões de serviço
  com texto sobre a foto, CTA escura, rodapé claro, galeria em movimento.
- C (opcao-c.html): cópia exata da versão A anterior (commit df1d393), de que o utilizador gostou.

## Versão 5 — Testemunhos (pedido no briefing da Santa Sofia)
- Novo item de menu "Testemunhos", página testemunhos.html (cartões + formulário "Deixe o seu testemunho") e carrossel na home A e B.
- Os testemunhos atuais são EXEMPLOS ILUSTRATIVOS (assinalados no site) — substituir por reais e autorizados (lista TESTEMUNHOS em build_sad.py).
- Componentes partilhados com o site da Santa Sofia (sad_sections.py: testemunhos, vídeo).

## PENDENTE — pedir ao cliente
1. ~~Logótipo e cores~~ — RECEBIDO 09/12. Pedir versão vetorial (SVG/PDF/AI) para máxima nitidez, se existir.
2. Link do site **Ofélia Residências Sénior** (referência).
3. Email que recebe candidaturas e pedidos de informação.
4. Telefones/email/morada próprios do SAD (provisório: 213 529 212 · 936 054 233 · 930 611 906; Rua Alves Torgo 14, Lisboa).
5. Redes sociais (links).
6. Textos finais: Quem Somos, Missão, Visão, Valores (provisórios escritos por nós).
7. Nº licença de funcionamento, identificação Segurança Social, links Livro de Reclamações / Canal de Denúncias / Cumprimento Normativo.
8. Fotos para Estimulação Cognitiva, Médico ao Domicílio e Nutrição (fotos de serviço reais).
9. Decidir alojamento final + domínio (SSL incluído no GitHub Pages).

## PENDENTE — técnico (fase 2)
- Formulários: o GitHub Pages é estático → ligar a um serviço de formulários (ex.: Formspree / Web3Forms) para enviar email + anexo do CV. Basta colar o endpoint em `data-endpoint` nos formulários. Até lá, o site mostra a confirmação mas não envia.
- Painel de administração (gestão de fotos/textos): exige CMS (ex.: Decap CMS no GitHub, ou migrar para WordPress). Orçamentar à parte.
- HubSpot CRM: os formulários HubSpot podem substituir o serviço de formulários mais tarde.
- Anti-spam: campo "honeypot" já incluído; reCAPTCHA/Turnstile quando houver serviço de formulários.
