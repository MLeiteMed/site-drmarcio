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
ATUALIZADO = "2026-12-08"
ATUALIZADO_BR = "08/12/2026"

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
    "apneia-do-sono-e-coracao": {
        "categoria": "Sono e Coração",
        "publicado": "2026-12-02",
        "publicado_br": "02/12/2026",
        "fonte": "Yeghiazarians Y et al. Obstructive Sleep Apnea and Cardiovascular Disease: A Scientific Statement From the American Heart Association. Circulation. 2021;144:e56–e67",
        "nome": "Ronco alto e apneia do sono",
        "resumo": "Entenda como a apneia do sono sobrecarrega o coração, sua relação com pressão difícil de controlar e arritmias, e quando investigar.",
        "title": "Apneia do sono, ronco e coração | Dr. Marcio Leite",
        "description": "Ronco alto com pausas pode ser apneia do sono e sobrecarregar o coração e a pressão. Entenda os sinais em Colatina-ES e agende no WhatsApp.",
        "h1": "Ronco alto e apneia do sono: quando o coração entra em alerta",
        "lead": "Ronco alto com pausas na respiração que outra pessoa percebe não é apenas um incômodo para quem dorme ao lado. Pode ser apneia obstrutiva do sono — uma condição muito comum que mantém a pressão alta e sobrecarrega o coração durante a noite.",
        "secoes": [
            {
                "titulo": "O que acontece no coração durante a apneia do sono",
                "paragrafos": [
                    "Na apneia obstrutiva do sono, a via aérea se fecha de forma repetida enquanto você dorme. A respiração faz pausas, o oxigênio cai de maneira intermitente, o sono se fragmenta e o coração passa a noite trabalhando sob estresse.",
                    "Pelos dados reunidos pela American Heart Association (AHA), cerca de <strong>1 em cada 3 homens</strong> de meia-idade (34%) e cerca de <strong>1 em cada 6 mulheres</strong> (17%) preenchem critério para apneia do sono. O maior desafio é que quase ninguém sabe: cerca de <strong>9 em cada 10 pessoas</strong> (86% a 95% em levantamentos populacionais) com apneia clinicamente importante nunca receberam o diagnóstico.",
                ],
            },
            {
                "titulo": "Pressão alta difícil de controlar e arritmias",
                "paragrafos": [
                    "No consultório em Colatina-ES, a relação entre sono e saúde cardiovascular aparece com frequência. Segundo a revisão da AHA, a apneia do sono é especialmente comum em quem convive com doenças do coração:",
                ],
                "lista": [
                    "<strong>Pressão difícil de controlar:</strong> entre 30% e 50% das pessoas com hipertensão têm apneia do sono — e, quando a pressão não baixa mesmo com medicação (hipertensão resistente), esse número chega a até <strong>8 em cada 10</strong> (até 80%).",
                    "<strong>Arritmias e insuficiência cardíaca:</strong> a apneia também está presente em 40% a 80% dos pacientes com fibrilação atrial, insuficiência cardíaca, doença das artérias do coração ou histórico de AVC.",
                    "<strong>Sinais de suspeita no dia a dia:</strong> ronco alto com pausas observadas por outra pessoa, engasgos noturnos, sono que não descansa e sonolência durante o dia, às vezes até ao dirigir.",
                ],
            },
            {
                "titulo": "Como investigo no consultório e o papel dos exames",
                "paragrafos": [
                    "Quando avalio um paciente de Colatina ou da região Noroeste do ES com suspeita de apneia, o ponto de partida é sempre a <strong>consulta médica detalhada</strong> — muitas vezes ouvindo também quem dorme ao lado — acompanhada do <a href=\"/exames/eletrocardiograma\">eletrocardiograma (ECG)</a>.",
                    "A escolha dos exames complementares é feita <strong>caso a caso</strong>, conforme os sintomas, a pressão e o risco cardiovascular de cada pessoa. Além da investigação específica do sono, exames cardiológicos ajudam a avaliar as repercussões no coração:",
                ],
                "lista": [
                    "<strong><a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a>:</strong> mede a pressão arterial ao longo do dia e do sono, ajudando a identificar se a pressão continua elevada durante a madrugada ou se há hipertensão difícil de controlar.",
                    "<strong><a href=\"/exames/holter\">Holter 24 horas e 7 dias</a>:</strong> registra continuamente o ritmo cardíaco para investigar palpitações e arritmias associadas, como a fibrilação atrial.",
                    "<strong><a href=\"/exames/ecocardiograma\">Ecocardiograma</a>:</strong> ultrassom do coração que avalia estrutura, válvulas e força de bombeamento.",
                ],
            },
        ],
        "nota_medico": [
            "A boa notícia é que a apneia do sono tem tratamento. Tudo começa por uma avaliação individualizada, que pode envolver mudança de hábitos, perda de peso quando indicada e outras opções terapêuticas conforme a gravidade de cada caso.",
            "Se você ronca alto com pausas na respiração, acorda cansado ou tem <a href=\"/blog/pressao-14-por-9-e-alta\">pressão difícil de controlar</a>, vale conversar com um <a href=\"/\">cardiologista em Colatina</a>. No meu consultório, realizamos a consulta e exames como <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a>, <a href=\"/exames/holter\">Holter</a> e <a href=\"/exames/ecocardiograma\">ecocardiograma</a> no mesmo endereço.",
        ],
        "faq": [
            ("Todo ronco significa apneia do sono?", "Não. O ronco simples pode ocorrer sem interrupções da respiração. A suspeita de apneia do sono aumenta quando há ronco alto com pausas presenciadas por outra pessoa, engasgos noturnos, sonolência diurna ou pressão alta difícil de controlar."),
            ("Por que a apneia do sono atrapalha o controle da pressão arterial?", "As pausas repetidas na respiração provocam quedas intermitentes de oxigênio e fragmentam o sono, ativando respostas de estresse sobre os vasos e o coração durante a madrugada. Por isso, até 80% das pessoas com hipertensão resistente têm apneia do sono."),
            ("Como o cardiologista avalia quem tem suspeita de apneia?", "O ponto de partida é a consulta clínica e o eletrocardiograma. Exames complementares são indicados caso a caso: além do exame específico do sono, o MAPA 24 horas, o Holter e o ecocardiograma podem ajudar a avaliar pressão, ritmo e estrutura do coração."),
        ],
        "relacionados": [
            ("MAPA 24 horas", "Monitorização da pressão arterial durante o dia e o sono em Colatina-ES.", "/exames/mapa-24-horas"),
            ("Holter 24 horas e 7 dias", "Registro contínuo do ritmo cardíaco para investigar arritmias.", "/exames/holter"),
            ("Ecocardiograma", "Ultrassom do coração para avaliar estrutura, válvulas e função cardíaca.", "/exames/ecocardiograma"),
            ("Pressão 14 por 9 é alta?", "Veja a classificação da Diretriz Brasileira de Hipertensão de 2025.", "/blog/pressao-14-por-9-e-alta"),
        ],
    },
    "relogio-inteligente-e-coracao": {
        "categoria": "Arritmias e Tecnologia",
        "publicado": "2026-12-02",
        "publicado_br": "02/12/2026",
        "fonte": "Perez MV et al. N Engl J Med. 2019;381:1909–1917; estudo de validação de notificação de hipertensão (FDA, 2025); Lee HS et al. WATCH-LV, AHA Scientific Sessions 2026 (resumo preliminar); Rosman L et al. JAHA. 2024;13:e033750",
        "nome": "O que o relógio sabe sobre o coração",
        "resumo": "Entenda onde o smartwatch ajuda no ritmo cardíaco, por que ele não substitui aparelho de pressão nem ECG completo e o que fazer se apitar.",
        "title": "Relógio inteligente e coração | Dr. Marcio Leite",
        "description": "O smartwatch detecta arritmias, mas tem limites na pressão e no infarto. Saiba quando procurar cardiologista em Colatina-ES. Agende pelo WhatsApp.",
        "h1": "O que o relógio inteligente sabe sobre o seu coração — e o que ele não sabe",
        "lead": "Cada vez mais pessoas trazem o smartwatch para a consulta em Colatina-ES mostrando alertas de batimento ou traçados feitos no pulso. O relógio ajuda, sim — principalmente para perceber alterações do ritmo —, mas tem limites importantes que você precisa conhecer.",
        "secoes": [
            {
                "titulo": "Onde o smartwatch ajuda: ritmo e fibrilação atrial",
                "paragrafos": [
                    "O ponto forte do relógio inteligente é acompanhar a frequência e o ritmo dos batimentos. Ele pode avisar sobre possíveis arritmias antes mesmo de surgir algum sintoma — principalmente a <strong>fibrilação atrial</strong>.",
                    "Em um grande estudo publicado no <em>New England Journal of Medicine</em> (Perez MV et al., 2019), o monitoramento por relógio ajudou a sinalizar suspeitas de fibrilação atrial em pessoas que ainda não tinham diagnóstico. Quando uma palpitação vem e passa rápido, o registro do momento ajuda muito na conversa no consultório.",
                ],
            },
            {
                "titulo": "Os limites do relógio: pressão alta, infarto e força do coração",
                "paragrafos": [
                    "Apesar da utilidade no ritmo, o relógio no pulso não substitui aparelhos médicos validados nem o exame cardiológico completo. Três limitações merecem atenção:",
                ],
                "lista": [
                    "<strong>Ele não mede a pressão de verdade:</strong> recursos de notificação de hipertensão no relógio apenas estimam um padrão no pulso. Em um estudo de validação avaliado pelo FDA em 2025, o alerta de pressão alta deixou passar cerca de <strong>6 em cada 10</strong> pessoas com hipertensão. Pressão se mede com aparelho de braço validado e, quando indicado, com o <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a>.",
                    "<strong>O eletro do relógio é apenas uma foto:</strong> o traçado de pulso usa uma só derivação — ajuda a observar o ritmo naquele instante, mas <strong>não descarta um infarto</strong>. Na consulta, o <a href=\"/exames/eletrocardiograma\">eletrocardiograma (ECG)</a> padrão analisa 12 derivações ao mesmo tempo.",
                    "<strong>“Coração fraco” ainda é estudo inicial:</strong> no congresso americano de cardiologia de 2026 (AHA Scientific Sessions, estudo WATCH-LV), um resumo preliminar sugeriu que a análise por inteligência artificial do ECG do relógio pode ajudar a identificar redução da força de bombeamento do coração. É um achado ainda inicial, que precisa de mais estudos e não substitui o <a href=\"/exames/ecocardiograma\">ecocardiograma</a>.",
                ],
            },
            {
                "titulo": "O relógio apitou. E agora?",
                "paragrafos": [
                    "Os avisos no pulso também podem gerar medo sem necessidade. Em um estudo com pacientes com fibrilação atrial (Rosman L et al., JAHA, 2024), <strong>1 em cada 5</strong> relatou medo intenso ligado aos alertas do relógio.",
                    "Por isso, quando o dispositivo emitir um aviso, a conduta mais segura é <strong>nem pânico, nem ignorar</strong>:",
                ],
                "lista": [
                    "<strong>Guarde o registro:</strong> salve o PDF ou o histórico do episódio no celular e anote o horário e o que você sentiu.",
                    "<strong>Traga para a consulta:</strong> o ponto de partida é a avaliação clínica com <a href=\"/exames/eletrocardiograma\">eletrocardiograma (ECG)</a>. Na consulta, eu junto o que o relógio registrou com a sua história e o exame físico.",
                    "<strong>Exames complementares caso a caso:</strong> se for preciso confirmar uma arritmia que vai e volta, avaliar a pressão nas 24 horas ou checar a função cardíaca, exames como <a href=\"/exames/holter\">Holter 24 horas e 7 dias</a>, <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a> ou <a href=\"/exames/ecocardiograma\">ecocardiograma</a> são indicados de forma individualizada.",
                ],
            },
            {
                "titulo": "Não espere o relógio nos sinais de emergência",
                "paragrafos": [
                    "<strong>Atenção:</strong> dor no peito, desmaio ou falta de ar forte exigem avaliação imediata no pronto-socorro ou pelo <strong>192 (SAMU)</strong> — <strong>mesmo que o relógio diga que está tudo bem</strong>.",
                ],
            },
        ],
        "nota_medico": [
            "Quando o paciente traz o relógio na consulta, eu valorizo o registro como uma pista inicial, mas nunca como diagnóstico isolado. Avaliar o histórico completo é o que evita tanto o susto desnecessário quanto deixar passar um problema real.",
            "Se o seu smartwatch emitiu alertas ou você tem sentido o coração acelerar ou falhar, agende uma avaliação com <a href=\"/\">cardiologista em Colatina</a>. Atendo Colatina e toda a região Noroeste do ES, com estrutura para <a href=\"/exames/eletrocardiograma\">ECG</a>, <a href=\"/exames/holter\">Holter</a> e <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a> no mesmo endereço.",
        ],
        "faq": [
            ("O eletrocardiograma do relógio inteligente substitui o ECG do consultório?", "Não. O relógio registra apenas uma derivação e serve como apoio inicial para observar o ritmo. Ele não descarta infarto e não substitui o eletrocardiograma completo de 12 derivações avaliado pelo cardiologista."),
            ("Posso confiar no alerta de pressão alta do smartwatch?", "Não para confirmar ou descartar hipertensão. Em um estudo de validação avaliado pelo FDA em 2025, o alerta deixou passar cerca de 6 em cada 10 pessoas com pressão alta. A medida confiável usa aparelho de braço e, quando indicado, o MAPA 24 horas."),
            ("O que fazer se o relógio avisar possível fibrilação atrial?", "Não entre em pânico e nem ignore o aviso: salve o registro do aplicativo e leve à consulta cardiológica. A partir da avaliação clínica e do ECG, definimos caso a caso a necessidade de exames como o Holter. Se houver dor no peito, desmaio ou falta de ar forte, procure o pronto-socorro na hora."),
        ],
        "relacionados": [
            ("Eletrocardiograma (ECG)", "Exame rápido de 12 derivações realizado na própria consulta em Colatina-ES.", "/exames/eletrocardiograma"),
            ("Holter 24 horas e 7 dias", "Registro contínuo do ritmo cardíaco para investigar arritmias e palpitações.", "/exames/holter"),
            ("MAPA 24 horas", "Medição confiável da pressão arterial durante o dia e o sono.", "/exames/mapa-24-horas"),
            ("Desmaiou? 5 sinais de alerta", "Saiba quando o desmaio merece investigação cardiológica.", "/blog/desmaio-quando-investigar"),
        ],
    },
    "diabetes-e-infarto-silencioso": {
        "categoria": "Prevenção Cardiovascular",
        "publicado": "2026-12-08",
        "publicado_br": "08/12/2026",
        "fonte": "Gupta N, Elnour AA, Sadeq A, Gupta R. Diabetes and the heart: coronary artery disease. ESC e-Journal of Cardiology Practice, vol. 22, 2022",
        "nome": "Diabetes e infarto silencioso",
        "resumo": "Entenda por que quem tem diabetes pode infartar sem dor no peito, quais sinais atípicos merecem atenção e por que avaliar o coração antes do sintoma.",
        "title": "Diabetes e infarto silencioso: sinais | Dr. Marcio Leite",
        "description": "Quem tem diabetes pode infartar sem dor no peito. Conheça os sinais de alerta e como avaliamos o coração em Colatina-ES. Agende pelo WhatsApp.",
        "h1": "Tem diabetes? O infarto nem sempre dá dor no peito",
        "lead": "Muita gente ainda imagina que o infarto sempre vem com uma dor forte apertando o peito. Em quem tem diabetes, isso nem sempre acontece: a sensibilidade dos nervos pode mudar e o aviso do coração pode ser discreto — ou até passar despercebido.",
        "secoes": [
            {
                "titulo": "Por que o infarto pode ser silencioso no diabetes",
                "paragrafos": [
                    "Com o tempo, o diabetes pode afetar os nervos responsáveis por levar a sensação de dor (neuropatia autonômica diabética) e alterar o limiar de dor do organismo. Por isso, a falta de circulação nas artérias do coração pode acontecer sem o desconforto clássico no peito.",
                    "Em um estudo citado em revisão da Sociedade Europeia de Cardiologia (Gupta N et al., 2022), <strong>quase 3 em cada 10 pessoas com diabetes</strong> (28,5%) apresentavam sinais de um infarto que ocorreu sem ser percebido.",
                ],
            },
            {
                "titulo": "Outros sinais de aviso que merecem atenção",
                "paragrafos": [
                    "Em vez da dor típica no peito, o coração pode dar sinais diferentes — que muitas vezes são confundidos com cansaço ou problema no estômago:",
                ],
                "lista": [
                    "<strong>Sensação de “má digestão” ou queimação</strong> na boca do estômago, sem explicação clara.",
                    "<strong>Falta de ar</strong> nova ou fora do habitual, mesmo em esforços leves.",
                    "<strong>Tontura, mal-estar ou suor frio</strong> fora do comum.",
                    "<strong>Dor ou desconforto</strong> no pescoço, na mandíbula, nos ombros ou nas costas.",
                ],
            },
            {
                "titulo": "Por que não esperar a dor para cuidar do coração",
                "paragrafos": [
                    "No consultório em Colatina-ES, quando acompanho pacientes com diabetes, eu não espero surgir dor no peito para olhar o coração. Proteger as artérias exige uma visão ampla — muito além do exame de glicose:",
                ],
                "lista": [
                    "<strong>Controle multifatorial:</strong> avaliamos em conjunto pressão arterial, colesterol, tabagismo, peso e rotina de atividade física.",
                    "<strong>Consulta e <a href=\"/exames/eletrocardiograma\">eletrocardiograma (ECG)</a>:</strong> são o ponto de partida para conhecer o seu risco cardiovascular e traçar a prevenção.",
                    "<strong>Exames complementares caso a caso:</strong> quando indicados conforme idade, tempo de diabetes, sintomas e fatores de risco, exames como <a href=\"/exames/teste-ergometrico\">teste ergométrico</a>, <a href=\"/exames/ecocardiograma\">ecocardiograma</a> ou <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a> ajudam a aprofundar a avaliação.",
                ],
            },
            {
                "titulo": "Quando procurar o pronto-socorro na hora",
                "paragrafos": [
                    "<strong>Atenção:</strong> sintoma forte, novo ou que não passa — seja falta de ar intensa, suor frio, tontura importante ou desconforto no peito, pescoço, mandíbula ou estômago — é <strong>emergência médica</strong>. Procure imediatamente o pronto-socorro ou ligue <strong>192 (SAMU)</strong>.",
                ],
            },
        ],
        "nota_medico": [
            "Depois de mais de 20 anos cuidando de pacientes graves em UTI, vejo de perto como o diabetes aumenta o risco cardiovascular de forma silenciosa. Quando acompanhamos pressão, colesterol, hábitos e coração de perto antes dos sintomas, ganhamos tempo e segurança.",
            "Se você tem diabetes em Colatina ou na região Noroeste do ES e faz tempo que não avalia o coração, agende uma consulta com <a href=\"/\">cardiologista em Colatina</a>. Realizamos consulta e exames como <a href=\"/exames/eletrocardiograma\">ECG</a>, <a href=\"/exames/teste-ergometrico\">teste ergométrico</a> e <a href=\"/exames/ecocardiograma\">ecocardiograma</a> no mesmo endereço.",
        ],
        "faq": [
            ("Quem tem diabetes pode ter infarto sem sentir dor no peito?", "Sim. O diabetes pode reduzir a sensibilidade dos nervos e alterar a percepção da dor. Em um estudo citado pela Sociedade Europeia de Cardiologia, quase 3 em cada 10 diabéticos tinham sinais de um infarto silencioso."),
            ("Quais sintomas podem substituir a dor no peito no diabético?", "Sensação de má digestão ou queimação, falta de ar fora do habitual, tontura, suor frio sem motivo claro e dor no pescoço, mandíbula, ombros ou costas. Diante de sintoma forte, novo ou persistente, procure o pronto-socorro ou ligue 192."),
            ("Todo paciente com diabetes precisa fazer vários exames cardíacos?", "Não existe um pacote fixo igual para todos. O ponto de partida é a consulta cardiológica com avaliação do risco global e eletrocardiograma; exames complementares como teste ergométrico, ecocardiograma ou MAPA 24 horas são indicados caso a caso."),
        ],
        "relacionados": [
            ("Eletrocardiograma (ECG)", "Registro rápido da atividade elétrica do coração feito na própria consulta.", "/exames/eletrocardiograma"),
            ("Teste Ergométrico", "Avaliação do coração e da pressão arterial durante o esforço na esteira.", "/exames/teste-ergometrico"),
            ("Ecocardiograma", "Ultrassom do coração para avaliar estrutura, válvulas e força de bombeamento.", "/exames/ecocardiograma"),
            ("Pressão 14 por 9 é alta?", "Entenda a classificação da Diretriz Brasileira de Hipertensão de 2025.", "/blog/pressao-14-por-9-e-alta"),
        ],
    },
    "pre-treino-energetico-e-coracao": {
        "categoria": "Cardiologia e Exercício",
        "publicado": "2026-12-08",
        "publicado_br": "08/12/2026",
        "fonte": "Marcus GM et al. Caffeine and Cardiovascular Disease: A Scientific Statement From the American Heart Association. Circulation. 2026;154:e345–e355",
        "nome": "Pré-treino, energético e o coração",
        "resumo": "Entenda por que a cafeína concentrada de pré-treinos e energéticos não é igual ao café do dia a dia e o que observar antes de treinar.",
        "title": "Pré-treino, energético e coração | Dr. Marcio Leite",
        "description": "Pré-treino e energético somam cafeína ao café do dia e podem elevar a pressão no treino. Veja cuidados em Colatina-ES e agende pelo WhatsApp.",
        "h1": "Pré-treino não é um cafezinho a mais: o que diz a cardiologia",
        "lead": "Muita gente recorre ao pré-treino ou ao energético para ganhar disposição na academia depois de um dia cansativo, sem perceber quanta cafeína está somando. Para o coração, o que pesa não é uma dose isolada — é a soma do seu dia e o seu perfil de risco.",
        "secoes": [
            {
                "titulo": "O limite seguro do café não vale automaticamente para suplementos",
                "paragrafos": [
                    "Em 2026, a American Heart Association (AHA) publicou uma declaração científica revisando cafeína e saúde cardiovascular (Marcus GM et al., <em>Circulation</em>, 2026). Para a maioria dos adultos saudáveis, consumir até <strong>400 mg de cafeína por dia</strong> — o equivalente a cerca de 3 a 5 xícaras de café (240 ml) — é considerado seguro.",
                    "O ponto que muita gente desconhece é que esses dados vêm principalmente do <strong>café natural</strong>. A própria AHA ressalta que os benefícios vistos com o café não devem ser extrapolados automaticamente para produtos sintéticos ou cafeína concentrada em alta dose.",
                    "No caso de <strong>energéticos</strong>, os estudos ainda são limitados, mas em geral sugerem elevação da pressão arterial (sistólica e diastólica), inclusive durante o exercício — o que pede atenção redobrada em quem já tem pressão alta.",
                ],
            },
            {
                "titulo": "O que eu pergunto na consulta quando alguém toma pré-treino",
                "paragrafos": [
                    "No meu consultório em Colatina-ES, não proíbo nem libero nada no automático. Quando um paciente me conta que usa pré-treino ou energético para treinar, avalio quatro pontos:",
                ],
                "lista": [
                    "<strong>Quanto e quantas vezes:</strong> a dose usada e a frequência semanal, lembrando que a quantidade de cafeína varia bastante de um produto para outro.",
                    "<strong>A soma do dia inteiro:</strong> quantas xícaras de café, chás ou refrigerantes com cafeína a pessoa já tomou antes do treino.",
                    "<strong>Pressão arterial e sintomas:</strong> se há histórico de <a href=\"/blog/pressao-14-por-9-e-alta\">pressão alta</a> ou episódios de palpitação.",
                    "<strong>Histórico familiar:</strong> se existem casos de doença cardíaca precoce ou morte súbita na família.",
                ],
            },
            {
                "titulo": "Quando parar o treino e procurar atendimento",
                "paragrafos": [
                    "Durante o exercício, o coração acelera naturalmente, mas alguns sinais não devem ser ignorados. <strong>Interrompa o treino e procure atendimento médico</strong> se o coração disparar fora do normal ou vier acompanhado de:",
                ],
                "lista": [
                    "<strong>Tontura</strong> ou sensação de quase desmaio.",
                    "<strong>Falta de ar forte</strong> e desproporcional ao esforço.",
                    "<strong>Dor ou aperto no peito.</strong>",
                ],
            },
            {
                "titulo": "Avaliação cardiológica e treino supervisionado em Colatina",
                "paragrafos": [
                    "Se você treina com regularidade — ou quer começar com segurança —, a consulta de <a href=\"/consultas/cardiologia-do-exercicio\">cardiologia do exercício</a> com <a href=\"/exames/eletrocardiograma\">eletrocardiograma (ECG)</a> é o ponto de partida para orientar a intensidade ideal. Exames complementares como o <a href=\"/exames/teste-ergometrico\">teste ergométrico</a> ou o <a href=\"/exames/mapa-24-horas\">MAPA 24 horas</a> são definidos caso a caso.",
                    "Prefere treinar com supervisão? Na <a href=\"https://www.inpulsecolatina.com.br/programas/reabilitacao-cardiovascular/\" target=\"_blank\" rel=\"noopener\">InPulse — Clínica de Exercício e Reabilitação Cardiopulmonar</a> (no 2º andar do Edifício WB Centro Médico, no mesmo endereço do consultório), o treino é acompanhado e ajustado à sua avaliação cardiológica.",
                ],
            },
        ],
        "nota_medico": [
            "O problema raramente é uma xícara de café isolada, e sim somar café ao longo do dia com doses concentradas de cafeína no pré-treino — muitas vezes sem saber como está a pressão ou o ritmo do coração.",
            "Se você usa pré-treino ou energético e quer confirmar se isso combina com o seu coração, agende uma avaliação com <a href=\"/\">cardiologista em Colatina</a>. Atendo pacientes de Colatina e da região Noroeste do ES, com consulta e exames no mesmo endereço.",
        ],
        "faq": [
            ("Quanta cafeína por dia é considerada segura para o coração?", "Segundo declaração científica da American Heart Association (2026), até 400 mg de cafeína por dia (cerca de 3 a 5 xícaras de café de 240 ml) é considerado seguro para a maioria dos adultos saudáveis. Porém, esse dado vem principalmente do café, não de suplementos concentrados."),
            ("Quem tem pressão alta pode tomar pré-treino ou energético?", "Merece cautela e avaliação individualizada. Estudos com energéticos sugerem aumento da pressão arterial, inclusive durante o esforço físico, o que pode trazer risco maior em pessoas com hipertensão."),
            ("Sentir o coração disparar depois do pré-treino é normal?", "A cafeína em alta dose pode provocar palpitações e desconforto. Se durante o treino o coração disparar fora do normal ou vier com tontura, falta de ar forte ou dor no peito, pare imediatamente o exercício e procure atendimento médico."),
        ],
        "relacionados": [
            ("Cardiologia do Exercício", "Avaliação antes de treinar e prescrição segura de exercício em Colatina-ES.", "/consultas/cardiologia-do-exercicio"),
            ("Teste Ergométrico", "Avaliação do coração e da pressão arterial durante o esforço na esteira.", "/exames/teste-ergometrico"),
            ("MAPA 24 horas", "Monitorização da pressão arterial durante o dia e o sono.", "/exames/mapa-24-horas"),
            ("Quem tem pressão alta pode fazer musculação?", "Entenda como o treino de força ajuda a baixar a pressão por horas.", "/blog/pressao-alta-pode-fazer-musculacao"),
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
          <picture>
            <source srcset="/images/simbolo-96.webp" type="image/webp">
            <img src="/images/simbolo-96.png" alt="Dr. Marcio Leite Rodrigues" width="42" height="42">
          </picture>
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
