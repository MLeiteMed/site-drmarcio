"""
Gera a seção de artigos educativos (/blog/) do site drmarcioleite.com.br.

Cada artigo fica em blog/<slug>/index.html, e a página índice fica em
blog/index.html. Usa o mesmo css/style.css e js/main.js do site.
Para adicionar ou editar um artigo, edite o dicionário ARTIGOS abaixo e rode:
    python gerar_artigos.py
"""

import json
import re
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).parent
SITE = "https://www.drmarcioleite.com.br"
WA_NUM = "5527998310528"
ATUALIZADO = "2026-11-27"
ATUALIZADO_BR = "27/11/2026"

ENDERECO_LINHA1 = "Edifício WB Centro Médico – 2º Andar"
ENDERECO_LINHA2 = "Rua Cassiano Castelo, 396, Centro"
ENDERECO_LINHA3 = "Colatina - ES, CEP 29700-070"
MAPS_URL = "https://www.google.com/maps/dir/?api=1&destination=Rua+Cassiano+Castelo+396+Colatina+ES"

WA_SVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766 0-3.18-2.587-5.771-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.299.045-.677.063-1.092-.069-.252-.08-.575-.187-.988-.365-1.739-.751-2.874-2.502-2.961-2.617-.087-.116-.708-.94-.708-1.793s.448-1.273.607-1.446c.159-.173.346-.217.462-.217l.332.006c.106.005.249-.04.39.298.144.347.491 1.2.534 1.287.043.087.072.188.014.304-.058.116-.087.188-.173.289l-.26.304c-.087.086-.177.18-.076.354.101.174.449.741.964 1.201.662.591 1.221.774 1.394.86.174.086.275.072.376-.043.101-.116.433-.506.549-.68.116-.173.231-.145.39-.087s1.011.477 1.184.564.289.13.332.202c.045.072.045.419-.099.824zm-3.392-12.416c-5.523 0-10 4.477-10 10 0 1.77.46 3.433 1.264 4.887l-1.34 4.9 5.018-1.316c1.403.766 3.007 1.209 4.718 1.209 5.523 0 10-4.477 10-10 0-5.522-4.477-10-10-10z"/></svg>'

# --------------------------------------------------------------------------
# Artigos educativos (baseados nos roteiros aprovados do Dr. Marcio Leite)
# --------------------------------------------------------------------------

ARTIGOS = {
    "pressao-14-por-9-e-alta": {
        "categoria": "Pressão Arterial",
        "publicado": "2026-11-27",
        "publicado_br": "27/11/2026",
        "fonte": "Diretriz Brasileira de Hipertensão Arterial 2025 (SBC/SBH/SBN)",
        "nome": "Pressão 14 por 9 é alta?",
        "resumo": "Entenda o que significa 140 x 90 mmHg pela Diretriz Brasileira de Hipertensão de 2025 e como o diagnóstico é confirmado.",
        "title": "Pressão 14 por 9 é alta? Diretriz 2025 | Dr. Marcio Leite",
        "description": "Pressão 14 por 9 (140x90 mmHg) já é hipertensão estágio 1 pela Diretriz 2025. Entenda quando confirma diagnóstico e o papel do MAPA 24h em Colatina-ES.",
        "h1": "Pressão 14 por 9 é alta? Entenda o que diz a Diretriz de 2025",
        "lead": "Essa é uma das perguntas que mais ouço no meu consultório em Colatina-ES. A resposta curta é sim: pela Diretriz Brasileira de Hipertensão Arterial de 2025, 140 x 90 mmHg já é hipertensão estágio 1 — mas uma medida isolada não fecha o diagnóstico.",
        "secoes": [
            {
                "titulo": "O que significam os dois números (14 por 9)",
                "paragrafos": [
                    "“14 por 9” é a forma popular de dizer <strong>140 x 90 mmHg</strong>. Os dois números mostram momentos diferentes do trabalho do coração:",
                ],
                "lista": [
                    "<strong>O número de cima (140 mmHg — sistólica):</strong> é a pressão nas artérias no momento em que o coração contrai e bombeia o sangue.",
                    "<strong>O número de baixo (90 mmHg — diastólica):</strong> é a pressão nas artérias quando o coração relaxa, entre um batimento e outro.",
                ],
            },
            {
                "titulo": "Classificação da pressão arterial pela Diretriz 2025",
                "paragrafos": [
                    "Um ponto que surpreende muita gente é que o famoso “12 por 8” não é mais considerado a faixa normal. Pela Diretriz Brasileira de Hipertensão Arterial de 2025 (SBC/SBH/SBN), a classificação da pressão medida no consultório é:",
                ],
                "lista": [
                    "<strong>Normal:</strong> abaixo de 12 por 8 (menor que 120 x 80 mmHg).",
                    "<strong>Pré-hipertensão:</strong> de 12 a 13,9 e/ou de 8 a 8,9 (120–139 x 80–89 mmHg) — fase em que mudar hábitos já faz muita diferença.",
                    "<strong>Hipertensão estágio 1:</strong> de 14 a 15,9 e/ou de 9 a 9,9 (140–159 x 90–99 mmHg).",
                    "<strong>Hipertensão estágios 2 e 3:</strong> 16 por 10 (160 x 100 mmHg) ou mais.",
                ],
            },
            {
                "titulo": "Uma medida isolada não fecha diagnóstico",
                "paragrafos": [
                    "Ver 14 por 9 uma única vez no aparelho não significa automaticamente que você precisa iniciar medicação no mesmo dia. Nervosismo, café, dor, bexiga cheia ou pressa podem elevar a pressão naquele momento.",
                    "Antes de confirmar ou descartar a hipertensão, avalio três pilares em consulta:",
                ],
                "lista": [
                    "<strong>Medidas repetidas:</strong> em dias diferentes, em repouso e sem café ou cigarro nos 30 minutos anteriores.",
                    "<strong><a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a>:</strong> mede a pressão durante o dia e durante o sono, revelando a hipertensão do avental branco (alta só no consultório) e a hipertensão mascarada (normal no consultório, mas alta na rotina).",
                    "<strong>Risco cardiovascular global:</strong> avaliamos coração, rins, vasos e histórico pessoal para definir se o tratamento começa com mudanças de hábito ou também com medicação.",
                ],
            },
        ],
        "nota_medico": [
            "A pressão alta quase nunca dá sintomas. Ela trabalha em silêncio por anos e, muitas vezes, o primeiro aviso é um infarto ou um AVC. Por isso, não espere sentir dor de cabeça ou mal-estar para conferir.",
            "Se a sua pressão anda acima de 12 por 8, vale agendar uma avaliação com um <a href=\"/\">cardiologista em Colatina</a>. No meu consultório, realizamos a consulta e o <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a> no mesmo endereço.",
        ],
        "faq": [
            ("Pressão 12 por 8 ainda é considerada normal?", "Pela Diretriz Brasileira de Hipertensão de 2025, o valor normal é abaixo de 12 por 8. Entre 12x8 e 13,9x8,9 já é classificado como pré-hipertensão."),
            ("Se minha pressão deu 14 por 9 uma vez, já sou hipertenso?", "Não necessariamente. Uma medida isolada pode subir por estresse, dor ou pressa. O diagnóstico é confirmado com medidas repetidas em dias diferentes ou com exames como o MAPA 24 horas."),
            ("Pressão alta sempre dá dor na nuca ou tontura?", "Não. Na maioria das vezes a hipertensão é silenciosa e não causa nenhum sintoma até provocar complicações."),
        ],
        "relacionados": [
            ("MAPA 24 horas", "Monitorização da pressão arterial durante o dia e o sono em Colatina-ES.", "/exames/mapa-24-horas"),
            ("Ecocardiograma", "Ultrassom do coração para avaliar estrutura, válvulas e hipertrofia.", "/exames/ecocardiograma"),
            ("Eletrocardiograma (ECG)", "Exame rápido e indolor do ritmo cardíaco, feito na própria consulta.", "/exames/eletrocardiograma"),
            ("Desmaiou? Quando investigar", "Conheça os 5 sinais de alerta que indicam possível causa cardíaca.", "/blog/desmaio-quando-investigar"),
        ],
    },
    "desmaio-quando-investigar": {
        "categoria": "Desmaio e Síncope",
        "publicado": "2026-11-27",
        "publicado_br": "27/11/2026",
        "fonte": "Diretriz ESC 2018 de Síncope e Diretrizes SBC/SOBRAC",
        "nome": "Desmaiou? 5 sinais de alerta",
        "resumo": "Saiba quando o desmaio é uma queda de pressão benigna (vasovagal) e quais 5 sinais exigem investigação com o cardiologista.",
        "title": "Desmaio: 5 sinais de alerta cardíaco | Dr. Marcio Leite",
        "description": "Desmaiou e ouviu que foi só queda de pressão? Conheça 5 sinais de alerta cardíaco na síncope e quando procurar cardiologista em Colatina-ES.",
        "h1": "Desmaiou? 5 sinais de que pode não ser só queda de pressão",
        "lead": "Na maioria das vezes, o desmaio é mesmo o vasovagal — a famosa “queda de pressão”, que costuma ser benigna. Mas alguns episódios são o primeiro aviso de uma arritmia ou de outra doença do coração.",
        "secoes": [
            {
                "titulo": "O que é um desmaio (síncope)?",
                "paragrafos": [
                    "Na medicina, chamamos o desmaio de <strong>síncope</strong>: uma perda rápida e passageira da consciência causada pela queda momentânea do fluxo de sangue no cérebro, com recuperação espontânea.",
                    "A causa mais frequente é o <strong>desmaio vasovagal</strong>, geralmente desencadeado por calor, muito tempo em pé, lugares cheios, dor ou ao ver sangue. Quase sempre ele dá sinais de aviso antes de apagar: suor frio, enjoo, palidez e visão escurecendo.",
                ],
            },
            {
                "titulo": "5 sinais de alerta: quando procurar o cardiologista",
                "paragrafos": [
                    "Pela Diretriz Europeia de Síncope (ESC) e pelas diretrizes brasileiras (SBC/SOBRAC), alguns detalhes da história acendem o alerta para uma possível causa cardíaca. Procure avaliação cardiológica se o desmaio:",
                ],
                "lista": [
                    "<strong>Aconteceu durante esforço físico</strong> — na academia, correndo, caminhando rápido ou trabalhando.",
                    "<strong>Veio após palpitação</strong> — sensação de coração disparado ou batendo irregular logo antes.",
                    "<strong>Aconteceu deitado ou sentado</strong> — sem relação com ficar muito tempo em pé.",
                    "<strong>Veio sem nenhum aviso</strong> — apagou de repente, sem tempo de se proteger, com queda ou machucado.",
                    "<strong>Aconteceu em quem tem histórico</strong> — doença cardíaca conhecida ou casos de morte súbita na família.",
                ],
            },
            {
                "titulo": "Como investigamos a causa do desmaio",
                "paragrafos": [
                    "O ponto de partida é sempre uma <strong>consulta detalhada</strong> acompanhada de um <a href=\"/exames/eletrocardiograma\">eletrocardiograma (ECG)</a>. A forma exata como o episódio aconteceu — posição, gatilhos, o que você sentiu antes e como acordou — já revela muito sobre a origem do problema.",
                    "A necessidade de exames complementares é definida <strong>caso a caso</strong>, conforme a sua história e o exame clínico. Nem todo paciente precisa fazer vários exames, e não existe uma sequência fixa igual para todos. Quando indicados, exames como o <a href=\"/exames/tilt-teste\">tilt teste</a> ou o <a href=\"/exames/holter\">Holter</a> ajudam a esclarecer o diagnóstico.",
                ],
            },
            {
                "titulo": "Quando é emergência médica",
                "paragrafos": [
                    "<strong>Atenção:</strong> desmaio acompanhado de dor no peito, falta de ar intensa, fraqueza de um lado do corpo ou sem recuperação rápida da consciência é <strong>emergência</strong>. Procure imediatamente o pronto-socorro ou ligue <strong>192 (SAMU)</strong>.",
                ],
            },
        ],
        "nota_medico": [
            "Mesmo o desmaio considerado “benigno”, quando passa a se repetir, merece atenção: ele derruba a qualidade de vida, gera insegurança no dia a dia e pode provocar quedas graves.",
            "Se você já desmaiou ou tem episódios frequentes de tontura, podemos avaliar o seu caso em consulta no consultório de <a href=\"/\">cardiologia em Colatina</a>, com estrutura para investigação completa no mesmo endereço.",
        ],
        "faq": [
            ("Todo desmaio precisa de tilt teste?", "Não. O ponto de partida é sempre a consulta médica detalhada e o eletrocardiograma. O tilt teste e outros exames complementares são indicados caso a caso, quando a história clínica deixa dúvidas ou quando o resultado muda a conduta."),
            ("Qual a diferença entre desmaio vasovagal e desmaio cardíaco?", "O vasovagal costuma ter gatilhos claros (calor, ficar em pé, dor) e avisos como suor frio e visão escurecendo. O desmaio cardíaco pode acontecer subitamente, sem aviso, durante esforço físico ou precedido por palpitações."),
            ("Se eu desmaiar apenas uma vez, devo ir ao cardiologista?", "Sim, vale passar por avaliação médica, especialmente se houve algum dos 5 sinais de alerta, se você se machucou na queda ou se tem fatores de risco cardiovasculares."),
        ],
        "relacionados": [
            ("Tilt Teste", "Investigação de desmaios e tonturas ao ficar em pé, com médico presente.", "/exames/tilt-teste"),
            ("Holter 24 horas e 7 dias", "Registro contínuo do ritmo cardíaco para investigar palpitações e arritmias.", "/exames/holter"),
            ("Eletrocardiograma (ECG)", "Registro rápido da atividade elétrica do coração feito na consulta.", "/exames/eletrocardiograma"),
            ("Pressão 14 por 9 é alta?", "Veja a classificação da Diretriz Brasileira de Hipertensão de 2025.", "/blog/pressao-14-por-9-e-alta"),
        ],
    },
    "pressao-alta-pode-fazer-musculacao": {
        "categoria": "Cardiologia e Exercício",
        "publicado": "2026-11-27",
        "publicado_br": "27/11/2026",
        "fonte": "Barone Gibbs B et al. (AHA, 2021) e Ruivo JA & Alcântara P (2012)",
        "nome": "Quem tem pressão alta pode fazer musculação?",
        "resumo": "Entenda como o treino de força ajuda a baixar a pressão por horas, como combinar aeróbico e musculação e quando avaliar antes de treinar.",
        "title": "Pressão alta: pode fazer musculação? | Dr. Marcio Leite",
        "description": "Quem tem pressão alta pode fazer musculação? Sim. Veja como o treino ajuda a baixar a pressão, cuidados e avaliação em Colatina-ES.",
        "h1": "Quem tem pressão alta pode fazer musculação?",
        "lead": "Essa é uma das perguntas que mais ouço no meu consultório em Colatina-ES. E a resposta surpreende muita gente: pode, e deve — desde que a pressão esteja avaliada e o treino seja bem orientado.",
        "secoes": [
            {
                "titulo": "Por que o treino de força ajuda quem tem hipertensão",
                "paragrafos": [
                    "Durante anos, muita gente ouviu que quem tem pressão alta só poderia caminhar. Hoje sabemos que o <strong>treino de força (musculação)</strong> também ajuda a controlar a pressão arterial e traz um benefício que pouca gente conhece: <strong>depois do exercício, a pressão costuma ficar mais baixa por horas</strong>.",
                    "O melhor resultado vem da <strong>combinação</strong> de exercício aeróbico com musculação:",
                ],
                "lista": [
                    "<strong>Exercício aeróbico:</strong> caminhada, bicicleta ou natação — a recomendação geral para adultos é de pelo menos <strong>150 minutos de atividade moderada por semana</strong>.",
                    "<strong>Treino de força (musculação):</strong> pelo menos <strong>2 vezes por semana</strong>, complementando o aeróbico.",
                    "<strong>Na prática do treino de força:</strong> costumo orientar <strong>cargas moderadas, com mais repetições</strong>, evitando prender a respiração durante o esforço.",
                ],
            },
            {
                "titulo": "Quando eu peço para esperar e avaliar primeiro",
                "paragrafos": [
                    "Embora o exercício seja um dos melhores aliados no controle da hipertensão, há momentos em que é mais seguro passar por avaliação cardiológica antes de começar ou retomar os treinos:",
                ],
                "lista": [
                    "<strong>Pressão muito alta e ainda sem controle</strong> — primeiro ajustamos o controle pressórico, inclusive avaliando com <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a> quando indicado.",
                    "<strong>Sintomas durante o esforço</strong> — dor no peito, falta de ar desproporcional ou tontura ao treinar.",
                ],
            },
            {
                "titulo": "Treino com supervisão em Colatina",
                "paragrafos": [
                    "Cada caso é avaliado de forma individualizada, conforme a sua pressão, a sua idade e os outros fatores de risco. Na consulta de <a href=\"/consultas/cardiologia-do-exercicio\">cardiologia do exercício</a>, definimos juntos a liberação e a intensidade segura — com exames complementares, como o <a href=\"/exames/teste-ergometrico\">teste ergométrico</a>, indicados caso a caso.",
                    "Prefere treinar com supervisão? Na <a href=\"https://www.inpulsecolatina.com.br/programas/reabilitacao-cardiovascular/\" target=\"_blank\" rel=\"noopener\">InPulse — Clínica de Exercício e Reabilitação Cardiopulmonar</a> (no 2º andar do Edifício WB Centro Médico, no mesmo endereço do consultório), o treino é orientado conforme a sua avaliação cardiológica.",
                ],
            },
        ],
        "nota_medico": [
            "Meu objetivo na consulta não é afastar ninguém da academia, e sim permitir que você treine com segurança e regularidade. A maioria das pessoas com hipertensão sai da avaliação com mais liberdade para se exercitar.",
            "Se você tem pressão alta e quer começar ou ajustar seu treino com segurança, agende uma avaliação com <a href=\"/\">cardiologista em Colatina</a>.",
        ],
        "faq": [
            ("Quem tem pressão alta pode fazer musculação todos os dias?", "A recomendação geral é combinar exercício aeróbico (pelo menos 150 minutos moderados por semana) com treino de força pelo menos 2 vezes por semana. A frequência ideal depende da sua pressão, do condicionamento e da avaliação médica."),
            ("A musculação faz a pressão subir demais?", "Durante o esforço a pressão sobe momentaneamente, o que é esperado, mas após o treino ela tende a ficar mais baixa por horas. Usar cargas moderadas, mais repetições e manter a pressão controlada reduz riscos."),
            ("Preciso de avaliação médica antes de entrar na academia com hipertensão?", "Sim, especialmente se a pressão ainda não está controlada, se você é sedentário há muito tempo ou se sente dor no peito, falta de ar ou tontura aos esforços."),
        ],
        "relacionados": [
            ("Cardiologia do Exercício", "Avaliação antes de treinar e prescrição segura de exercício em Colatina-ES.", "/consultas/cardiologia-do-exercicio"),
            ("MAPA 24 horas", "Monitorização da pressão arterial durante o dia e o sono.", "/exames/mapa-24-horas"),
            ("Teste Ergométrico", "Avaliação do coração e da pressão arterial durante o esforço na esteira.", "/exames/teste-ergometrico"),
            ("Pressão 14 por 9 é alta?", "Veja a classificação da Diretriz Brasileira de Hipertensão de 2025.", "/blog/pressao-14-por-9-e-alta"),
        ],
    },
}


def wa_link(texto):
    return f"https://wa.me/{WA_NUM}?text={quote(texto)}"


def texto_puro(html):
    return re.sub(r"<[^>]+>", "", html)


def lista(itens, classe="check-list"):
    return f'<ul class="{classe}">' + "".join(f"<li>{i}</li>" for i in itens) + "</ul>"


def paragrafos(itens):
    return "".join(f"<p>{p}</p>" for p in itens)


def head_comum(title, description, url, og_type="article"):
    return f"""  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <!-- Google tag (gtag.js) - Google Ads & GA4 -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-663683174"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());

    gtag('config', 'AW-663683174');
    gtag('config', 'G-F474VTKF3L');
  </script>

  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{url}">

  <meta property="og:locale" content="pt_BR">
  <meta property="og:type" content="{og_type}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Dr. Marcio Leite Rodrigues - Cardiologia">
  <meta property="og:image" content="{SITE}/images/og-dr-marcio.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">

  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="/css/style.css">"""


def header_comum(wa, cta_prefix):
    return f"""  <aside class="top-bar">
    <div class="container">
      <div class="top-bar-left">
        <span class="top-item">
          <svg fill="none" viewBox="0 0 24 24" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"/><path stroke-linecap="round" stroke-linejoin="round" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"/></svg>
          Edifício WB Centro Médico, 2º Andar • Rua Cassiano Castelo, 396, Centro - Colatina/ES
        </span>
      </div>
      <div class="top-bar-right">
        <span class="top-item">
          WhatsApp Principal: <a href="{wa}" target="_blank" rel="noopener noreferrer" class="top-highlight" data-cta="{cta_prefix}-topbar">(27) 99831-0528</a>
        </span>
      </div>
    </div>
  </aside>

  <header class="navbar">
    <div class="container">
      <a href="/" class="brand" title="Dr. Marcio Leite Rodrigues - Cardiologia">
        <div class="brand-symbol">
          <img src="/images/simbolo-oficial-dr-marcio.jpg" alt="Dr. Marcio Leite Rodrigues" width="42" height="42">
        </div>
        <div class="brand-text">
          <span class="brand-name">Dr. Marcio Leite Rodrigues</span>
          <span class="brand-title">Médico Cardiologista • CRM-ES 7917 • RQE 6134</span>
        </div>
      </a>

      <nav>
        <ul class="nav-links">
          <li><a href="/">Início</a></li>
          <li><a href="/#sobre">O Médico</a></li>
          <li><a href="/#consultas">Consultas</a></li>
          <li><a href="/#diferencial">Exames</a></li>
          <li><a href="/blog">Artigos</a></li>
          <li><a href="/#localizacao">Consultório</a></li>
        </ul>
      </nav>

      <div class="nav-cta-wrap">
        <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-sm" data-cta="{cta_prefix}-header">
          {WA_SVG}
          Agendar no WhatsApp
        </a>
        <button class="mobile-toggle" aria-label="Menu principal" aria-expanded="false">☰</button>
      </div>
    </div>
  </header>"""


def footer_comum(wa, cta_prefix):
    return f"""  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <h3>Dr. Marcio Leite Rodrigues</h3>
          <p>Médico Cardiologista e Intensivista dedicado ao atendimento humanizado, diagnóstico clínico avançado e prevenção em Colatina e região Norte do Espírito Santo.</p>
          <span class="footer-crm-badge">CRM-ES 7917 • RQE 6134</span>
        </div>
        <div>
          <h4 class="footer-heading">Exames, Consultas & Artigos</h4>
          <ul class="footer-links">
            <li><a href="/exames/tilt-teste">Tilt Teste</a></li>
            <li><a href="/exames/teste-ergometrico">Teste Ergométrico</a></li>
            <li><a href="/exames/ergoespirometria">Ergoespirometria</a></li>
            <li><a href="/exames/mapa-24-horas">MAPA 24 horas</a></li>
            <li><a href="/exames/holter">Holter 24 horas e 7 dias</a></li>
            <li><a href="/exames/ecocardiograma">Ecocardiograma</a></li>
            <li><a href="/exames/eletrocardiograma">Eletrocardiograma</a></li>
            <li><a href="/exames/espirometria">Espirometria</a></li>
            <li><a href="/consultas/risco-cirurgico">Risco Cirúrgico</a></li>
            <li><a href="/consultas/cardiologia-do-exercicio">Cardiologia do Exercício</a></li>
            <li><a href="/blog">Artigos sobre Saúde do Coração</a></li>
          </ul>
        </div>
        <div>
          <h4 class="footer-heading">Canais de Atendimento</h4>
          <ul class="footer-links">
            <li><span>{ENDERECO_LINHA1}</span></li>
            <li><span>{ENDERECO_LINHA2}</span></li>
            <li><span>{ENDERECO_LINHA3}</span></li>
            <li><a href="https://wa.me/{WA_NUM}" target="_blank" rel="noopener noreferrer" data-cta="{cta_prefix}-footer-wa1">WhatsApp Principal: (27) 99831-0528</a></li>
            <li><a href="https://wa.me/5527992556722" target="_blank" rel="noopener noreferrer" data-cta="{cta_prefix}-footer-wa2">WhatsApp Alternativo: (27) 99255-6722</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <div class="cfm-disclaimer">
          <strong>Aviso Ético (CFM):</strong> As informações contidas neste site possuem caráter estritamente educativo e informativo, não substituindo a consulta médica presencial. Dr. Marcio Leite Rodrigues • CRM-ES 7917 • RQE 6134 (Cardiologia).
        </div>
        <div>
          © <span id="current-year">2026</span> Dr. Marcio Leite Rodrigues. Todos os direitos reservados.
        </div>
      </div>
    </div>
  </footer>

  <a href="{wa}" class="float-wa-btn" target="_blank" rel="noopener noreferrer" title="Agendar via WhatsApp" aria-label="Agendar no WhatsApp" data-cta="{cta_prefix}-float">
    <div class="float-wa-status-dot"></div>
    <div class="float-wa-icon">{WA_SVG}</div>
    <div class="float-wa-text">
      <span class="float-wa-title">Dr. Marcio Leite</span>
      <span class="float-wa-action">Agendar</span>
    </div>
  </a>

  <script src="/js/main.js"></script>"""


def schema_artigo(slug, a):
    url = f"{SITE}/blog/{slug}"
    dados = [
        {
            "@context": "https://schema.org",
            "@type": "MedicalWebPage",
            "name": a["title"],
            "headline": a["h1"],
            "url": url,
            "description": a["description"],
            "inLanguage": "pt-BR",
            "datePublished": a["publicado"],
            "dateModified": ATUALIZADO,
            "lastReviewed": ATUALIZADO,
            "author": {
                "@type": "Physician",
                "name": "Dr. Marcio Leite Rodrigues",
                "url": SITE + "/",
                "medicalSpecialty": "Cardiovascular",
                "telephone": "+55-27-99831-0528",
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "Rua Cassiano Castelo, 396, 2º Andar, Edifício WB Centro Médico",
                    "addressLocality": "Colatina",
                    "addressRegion": "ES",
                    "postalCode": "29700-070",
                    "addressCountry": "BR",
                },
            },
            "reviewedBy": {
                "@type": "Physician",
                "name": "Dr. Marcio Leite Rodrigues",
                "url": SITE + "/",
                "medicalSpecialty": "Cardiovascular",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Artigos", "item": SITE + "/blog"},
                {"@type": "ListItem", "position": 3, "name": a["nome"], "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": texto_puro(r)}}
                for q, r in a["faq"]
            ],
        },
    ]
    return "\n".join(
        f'  <script type="application/ld+json">\n{json.dumps(d, ensure_ascii=False, indent=2)}\n  </script>' for d in dados
    )


def render_artigo(slug, a):
    url = f"{SITE}/blog/{slug}"
    wa = wa_link(f"Olá! Li o artigo '{a['nome']}' no site e gostaria de agendar uma consulta com o Dr. Marcio Leite Rodrigues.")

    secoes_html = ""
    for sec in a["secoes"]:
        bloco_lista = lista(sec["lista"]) if sec.get("lista") else ""
        secoes_html += f"""
            <section class="content-section">
              <h2>{sec['titulo']}</h2>
              {paragrafos(sec['paragrafos'])}
              {bloco_lista}
            </section>"""

    faq_html = "".join(
        f"""
            <div class="faq-item">
              <button class="faq-question">
                <span>{q}</span>
                <span class="faq-icon">+</span>
              </button>
              <div class="faq-answer"><p>{r}</p></div>
            </div>"""
        for q, r in a["faq"]
    )

    relacionados_html = "".join(
        f"""
          <a class="related-card" href="{href}">
            <h3>{nome}</h3>
            <p>{resumo}</p>
          </a>"""
        for nome, resumo, href in a["relacionados"]
    )

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
{head_comum(a['title'], a['description'], url, og_type="article")}

{schema_artigo(slug, a)}
</head>
<body>

{header_comum(wa, f"blog-{slug}")}

  <main>
    <section class="hero page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Você está em">
          <a href="/">Início</a> <span>›</span>
          <a href="/blog">Artigos</a> <span>›</span>
          <span aria-current="page">{a['nome']}</span>
        </nav>
        <div class="hero-content">
          <div class="hero-badge-crm">
            <span class="crm-pill">{a['categoria']}</span>
            <span class="crm-text">Dr. Marcio Leite • CRM-ES 7917 • RQE 6134</span>
          </div>
          <h1 class="hero-title">{a['h1']}</h1>
          <p class="hero-description">{a['lead']}</p>
          <div class="hero-actions">
            <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" data-cta="blog-{slug}-hero">
              {WA_SVG}
              Agendar Consulta no WhatsApp
            </a>
            <a href="tel:+5527998310528" class="btn btn-outline-white btn-lg" data-cta="blog-{slug}-hero-tel">
              Ligar (27) 99831-0528
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="page-body section-spacing">
      <div class="container">
        <div class="page-layout">

          <article>{secoes_html}

            <section class="content-section">
              <h2>Na prática do consultório</h2>
              <div class="doctor-note">
                {paragrafos(a['nota_medico'])}
              </div>
            </section>

            <section class="content-section page-faq">
              <h2>Dúvidas frequentes</h2>
              <div class="faq-container">{faq_html}
              </div>
            </section>

            <p class="page-footnote">
              Fonte técnica: {a['fonte']}. Conteúdo escrito e revisado pelo Dr. Marcio Leite Rodrigues · Médico cardiologista · CRM-ES 7917 · RQE 6134 (Cardiologia). Publicado em {a['publicado_br']}. As informações têm caráter educativo e não substituem a consulta médica.
            </p>
          </article>

          <aside class="page-aside">
            <div class="side-card">
              <h3>Agende sua avaliação</h3>
              <p>Consultas particulares em Colatina-ES. Exames por convênio e particular no mesmo endereço.</p>
              <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp" data-cta="blog-{slug}-aside">
                {WA_SVG}
                Agendar pelo WhatsApp
              </a>
              <div class="side-info">
                <div>
                  <strong>Endereço</strong>
                  {ENDERECO_LINHA1}<br>{ENDERECO_LINHA2}<br>{ENDERECO_LINHA3}
                </div>
                <div>
                  <strong>Telefone e WhatsApp</strong>
                  <a href="tel:+5527998310528" data-cta="blog-{slug}-aside-tel">(27) 99831-0528</a>
                </div>
                <a href="{MAPS_URL}" target="_blank" rel="noopener noreferrer">Como chegar no Google Maps →</a>
              </div>
            </div>

            <div class="side-card side-doctor">
              <img src="/images/dr-marcio-consultorio-480.webp" alt="Dr. Marcio Leite Rodrigues, médico cardiologista em Colatina" width="72" height="72" loading="lazy">
              <div>
                <h3>Dr. Marcio Leite Rodrigues</h3>
                <p>Cardiologista em Colatina-ES (RQE 6134) com mais de 20 anos de atuação em UTI (RQE 12691) · CRM-ES 7917</p>
              </div>
            </div>
          </aside>

        </div>
      </div>
    </section>

    <section class="related section-spacing">
      <div class="container">
        <span class="section-tag">Continue lendo</span>
        <h2 class="section-title">Exames e artigos relacionados</h2>
        <div class="related-grid">{relacionados_html}
        </div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container">
        <div class="final-cta-content">
          <h2>Ficou com alguma dúvida sobre a saúde do seu coração?</h2>
          <p>Fale com a equipe do Dr. Marcio Leite Rodrigues pelo WhatsApp para agendar sua consulta em Colatina-ES.</p>
          <div class="final-cta-buttons">
            <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" data-cta="blog-{slug}-final">
              💬 Agendar pelo WhatsApp
            </a>
            <a href="tel:+5527998310528" class="btn btn-outline-white btn-lg" data-cta="blog-{slug}-final-tel">
              📞 Ligar para (27) 99831-0528
            </a>
          </div>
        </div>
      </div>
    </section>
  </main>

{footer_comum(wa, f"blog-{slug}")}
</body>
</html>
"""


def render_indice():
    url = f"{SITE}/blog"
    title = "Artigos de Cardiologia | Dr. Marcio Leite em Colatina-ES"
    description = "Artigos educativos sobre pressão alta, desmaios, exames e saúde do coração escritos pelo Dr. Marcio Leite, cardiologista em Colatina-ES (RQE 6134)."
    wa = wa_link("Olá! Vim pela página de Artigos do site e gostaria de agendar uma consulta com o Dr. Marcio Leite Rodrigues.")

    cards = "".join(
        f"""
          <a class="related-card" href="/blog/{slug}">
            <span class="section-tag">{a['categoria']}</span>
            <h3>{a['nome']}</h3>
            <p>{a['resumo']}</p>
          </a>"""
        for slug, a in ARTIGOS.items()
    )

    schema_idx = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": title,
            "url": url,
            "description": description,
            "inLanguage": "pt-BR",
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Artigos", "item": url},
            ],
        },
    ]
    ld_html = "\n".join(
        f'  <script type="application/ld+json">\n{json.dumps(d, ensure_ascii=False, indent=2)}\n  </script>' for d in schema_idx
    )

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
{head_comum(title, description, url, og_type="website")}

{ld_html}
</head>
<body>

{header_comum(wa, "blog-index")}

  <main>
    <section class="hero page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Você está em">
          <a href="/">Início</a> <span>›</span>
          <span aria-current="page">Artigos</span>
        </nav>
        <div class="hero-content">
          <div class="hero-badge-crm">
            <span class="crm-pill">Conteúdo Educativo</span>
            <span class="crm-text">Dr. Marcio Leite • CRM-ES 7917 • RQE 6134</span>
          </div>
          <h1 class="hero-title">Artigos sobre saúde do coração</h1>
          <p class="hero-description">Orientações diretas, baseadas em diretrizes médicas atualizadas, para ajudar você a entender sintomas, exames e prevenção cardiovascular.</p>
        </div>
      </div>
    </section>

    <section class="related section-spacing">
      <div class="container">
        <div class="related-grid">{cards}
        </div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container">
        <div class="final-cta-content">
          <h2>Quer avaliar o seu coração com segurança?</h2>
          <p>Agende sua consulta cardiológica em Colatina-ES com o Dr. Marcio Leite Rodrigues pelo WhatsApp.</p>
          <div class="final-cta-buttons">
            <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" data-cta="blog-index-final">
              💬 Agendar pelo WhatsApp
            </a>
            <a href="/" class="btn btn-outline-white btn-lg">
              Voltar para a Página Inicial
            </a>
          </div>
        </div>
      </div>
    </section>
  </main>

{footer_comum(wa, "blog-index")}
</body>
</html>
"""


def atualizar_home():
    home = RAIZ / "index.html"
    if not home.exists():
        return
    html = home.read_text(encoding="utf-8")
    marcador = re.compile(r"<!-- ARTIGOS-HOME:START -->.*?<!-- ARTIGOS-HOME:END -->", re.S)
    if not marcador.search(html):
        return
    recentes = list(ARTIGOS.items())[-3:][::-1]
    cards = "".join(
        f"""
          <a class="related-card" href="/blog/{slug}">
            <span class="section-tag">{a['categoria']}</span>
            <h3>{a['nome']}</h3>
            <p>{a['resumo']}</p>
          </a>"""
        for slug, a in recentes
    )
    bloco = f'<!-- ARTIGOS-HOME:START -->\n        <div class="related-grid">{cards}\n        </div>\n        <!-- ARTIGOS-HOME:END -->'
    home.write_text(marcador.sub(bloco, html), encoding="utf-8")
    print("ok index.html (artigos recentes)")


def main():
    indice = RAIZ / "blog" / "index.html"
    indice.parent.mkdir(parents=True, exist_ok=True)
    indice.write_text(render_indice(), encoding="utf-8")
    print("ok", indice.relative_to(RAIZ))

    for slug, dados in ARTIGOS.items():
        destino = RAIZ / "blog" / slug / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(render_artigo(slug, dados), encoding="utf-8")
        print("ok", destino.relative_to(RAIZ))

    atualizar_home()


if __name__ == "__main__":
    main()
