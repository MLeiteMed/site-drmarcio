"""
Gera as páginas internas de exames e consultas do site drmarcioleite.com.br.

Cada página fica em <secao>/<slug>/index.html e usa o mesmo css/style.css e
js/main.js da página inicial. Para alterar um texto, edite o dicionário PAGINAS
abaixo e rode:  python gerar_paginas_servicos.py
"""

import json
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
# Conteúdo das páginas
# --------------------------------------------------------------------------

PAGINAS = {
    "tilt-teste": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "Tilt Teste",
        "resumo": "Investigação de desmaios (síncope) e tonturas ao ficar em pé.",
        "title": "Tilt Teste em Colatina-ES | Dr. Marcio Leite",
        "description": "Tilt teste (teste de inclinação) em Colatina-ES para investigar desmaios e tonturas, com médico presente. Veja preparo e agende pelo WhatsApp.",
        "h1": "Tilt teste em Colatina",
        "aka": ["Teste de inclinação", "Tilt table test"],
        "lead": "O tilt teste, ou teste de inclinação, está indicado na investigação de desmaios. O exame é realizado com monitorização contínua do ritmo cardíaco e da pressão arterial com médico presente durante todo o exame.",
        "o_que_e": [
            "Quando ficamos em pé, o organismo precisa ajustar rapidamente a pressão arterial e a frequência cardíaca. Em algumas pessoas esse ajuste falha, e surgem tontura, visão escurecida ou desmaio. O tilt teste reproduz essa mudança de posição de forma controlada para registrar o que acontece com o coração e a pressão no momento dos sintomas.",
            "Ele ajuda a diagnosticar a síncope vasovagal (o desmaio reflexo, o tipo mais comum), a hipotensão ortostática (queda da pressão ao levantar) e a síndrome postural ortostática taquicardizante (POTS).",
        ],
        "indicacoes": [
            "Desmaios sem causa definida, principalmente quando se repetem",
            "Tontura, visão escurecida ou mal-estar ao ficar em pé",
            "Suspeita de hipotensão postural ou de POTS",
            "Esclarecer episódios de perda de consciência, junto com a avaliação clínica",
        ],
        "como": [
            "Você fica deitado em uma maca motorizada, com faixas de segurança, eletrodos no peito e aparelho de pressão. Depois de um período de repouso, a maca é inclinada e deixa o corpo quase em pé.",
            "Pressão e eletrocardiograma são registrados o tempo todo. Se surgirem sintomas, a maca volta imediatamente à posição deitada.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Jejum de 4 a 6 horas.",
            "Vir com acompanhante maior de idade.",
            "Usar roupa confortável.",
            "Medicamentos: siga a orientação do médico que solicitou o exame e não suspenda nada por conta própria.",
        ],
        "nota_medico": [
            "Na consulta, a forma como o desmaio aconteceu (posição, gatilhos, o que você sentiu antes e depois) é o ponto de partida. O tilt teste entra quando essa história deixa dúvidas ou quando o resultado muda o tratamento.",
            "A decisão de quais exames fazer, e em que ordem, é sempre individual.",
        ],
        "faq": [
            ("Posso desmaiar durante o tilt teste?", "Pode acontecer, e isso ajuda no diagnóstico. O exame é feito em ambiente controlado, com monitorização contínua e médico presente, e a maca volta à posição deitada imediatamente."),
            ("Por que preciso ir com acompanhante?", "Depois do exame pode haver cansaço ou tontura passageira. Por segurança, o ideal é não voltar dirigindo sozinho."),
        ],
        "relacionados": ["holter", "mapa-24-horas", "ecocardiograma", "teste-ergometrico"],
        "imagem": {
            "src": "/images/tilt-teste-ilustrativo-960.webp",
            "alt": "Ilustração de paciente na maca inclinada durante o tilt teste, com monitorização da pressão e do ritmo cardíaco",
            "largura": 960,
            "altura": 536,
            "legenda": "Imagem ilustrativa gerada por inteligência artificial, para fins educativos. Não retrata o local de atendimento nem pacientes reais.",
        },
    },
    "teste-ergometrico": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "Teste Ergométrico",
        "resumo": "Teste de esforço na esteira com eletrocardiograma e pressão arterial.",
        "title": "Teste Ergométrico em Colatina-ES | Dr. Marcio Leite",
        "description": "Teste ergométrico (esteira) em Colatina-ES com cardiologista especialista em Ergometria (RQE 12690). Veja preparo e como funciona. Agende pelo WhatsApp.",
        "h1": "Teste ergométrico em Colatina",
        "aka": ["Teste de esforço", "Ergometria", "Teste da esteira"],
        "lead": "O teste ergométrico, também chamado de teste de esforço, avalia o coração durante o exercício na esteira, com registro contínuo do eletrocardiograma e medida da pressão arterial. Em Colatina-ES, o exame é realizado por mim, cardiologista com área de atuação em Ergometria (RQE 12690).",
        "o_que_e": [
            "Durante o esforço o coração precisa de mais oxigênio. O exame mostra se surgem alterações no eletrocardiograma, arritmias, sintomas ou resposta anormal da pressão arterial, que podem indicar doença das artérias do coração ou outros problemas.",
            "Além disso, mede a sua capacidade funcional, ou seja, quanto esforço o seu corpo consegue realizar, um dado importante para a saúde cardiovascular e para orientar o treino.",
        ],
        "indicacoes": [
            "Investigação de dor no peito e de doença das artérias do coração",
            "Check-up cardiológico e avaliação antes de iniciar atividade física",
            "Avaliação de arritmias e da pressão arterial durante o esforço",
            "Acompanhamento de quem já tem doença cardíaca",
            "Definição da frequência cardíaca de treino",
        ],
        "como": [
            "Eletrodos são colocados no peito e a pressão é medida antes, durante e depois do exercício. Você caminha na esteira com velocidade e inclinação que aumentam por etapas, sempre com acompanhamento médico, até atingir o esforço adequado para o seu caso.",
            "Em seguida há uma fase de recuperação, também monitorizada.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Evitar café, chá preto, refrigerante de cola e energético nas 12 horas anteriores.",
            "Fazer uma refeição leve até 2 horas antes. Não vir em jejum prolongado.",
            "Vir de tênis e roupa confortável para caminhar.",
            "Homens: se possível, vir com o tórax sem pelos ou aparado, para fixar os eletrodos.",
            "Medicamentos: siga a orientação do médico que solicitou o exame.",
        ],
        "nota_medico": [
            "Gosto de olhar o teste ergométrico além do \"positivo ou negativo\": a capacidade funcional, o comportamento da pressão e da frequência cardíaca e a recuperação após o esforço dizem muito sobre a saúde do coração.",
            "Quando a pergunta principal é falta de ar ou prescrição precisa de treino, a <a href=\"/exames/ergoespirometria\">ergoespirometria</a> pode ser mais indicada. Isso é definido caso a caso, na consulta.",
        ],
        "faq": [
            ("Teste ergométrico precisa de jejum?", "Não. O recomendado é fazer uma refeição leve até 2 horas antes e evitar cafeína."),
            ("Quem não pode fazer o teste ergométrico?", "Algumas condições cardíacas agudas contraindicam o exame. A indicação é feita pelo médico solicitante e confirmada pelo cardiologista antes do teste."),
            ("Qual a diferença para a ergoespirometria?", "Os dois são feitos na esteira com eletrocardiograma. A ergoespirometria acrescenta uma máscara que analisa o ar respirado e mede o consumo de oxigênio (VO₂ máximo) e os limiares de treino."),
            ("O resultado do teste ergométrico sai na hora?", "Sim. Como realizo e acompanho pessoalmente o teste ergométrico, o resultado já sai na hora, logo após o término do exame."),
        ],
        "relacionados": ["ergoespirometria", "cardiologia-do-exercicio", "ecocardiograma", "risco-cirurgico"],
    },
    "ergoespirometria": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "Ergoespirometria",
        "resumo": "Teste cardiopulmonar que mede VO₂ máximo e limiares de treino.",
        "title": "Ergoespirometria em Colatina-ES | Dr. Marcio Leite",
        "description": "Ergoespirometria (teste cardiopulmonar) em Colatina-ES: mede VO2 máximo e limiares de treino com cardiologista (RQE 12690). Agende pelo WhatsApp.",
        "h1": "Ergoespirometria em Colatina",
        "aka": ["Teste cardiopulmonar de exercício", "TCPE", "Teste de VO₂ máximo"],
        "lead": "A ergoespirometria, ou teste cardiopulmonar de exercício, é um teste de esforço na esteira com eletrocardiograma contínuo e análise dos gases da respiração. Em Colatina-ES, o exame é realizado por mim, cardiologista com área de atuação em Ergometria (RQE 12690).",
        "o_que_e": [
            "Além do que o teste ergométrico avalia (eletrocardiograma, pressão arterial e sintomas durante o esforço), a ergoespirometria mede o consumo de oxigênio (VO₂), a produção de gás carbônico e a ventilação.",
            "Com isso, determina o VO₂ máximo e os limiares ventilatórios, que são as referências mais precisas para prescrever a intensidade do treino e para entender a causa da falta de ar.",
        ],
        "indicacoes": [
            "Investigar a causa de falta de ar ou cansaço (coração, pulmão ou condicionamento)",
            "Avaliar insuficiência cardíaca e acompanhar a resposta ao tratamento",
            "Avaliação pré-operatória em casos selecionados",
            "Definir zonas de treino para corredores, ciclistas, atletas e praticantes de atividade física",
            "Definir a intensidade do exercício na reabilitação cardíaca e pulmonar",
        ],
        "como": [
            "Você caminha ou corre na esteira com velocidade e inclinação que aumentam aos poucos, usando uma máscara conectada ao analisador de gases e eletrodos no peito.",
            "O teste vai até o esforço máximo seguro para você e é acompanhado pelo médico do início ao fim, seguido de um período de recuperação monitorizado.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Não fumar e não tomar café, chá preto, refrigerante de cola ou energético no dia do exame.",
            "Evitar treino intenso nas 24 horas anteriores.",
            "Fazer uma refeição leve cerca de 2 horas antes.",
            "Vir de tênis e roupa leve para exercício.",
            "Medicamentos: siga a orientação do médico que solicitou o exame.",
        ],
        "nota_medico": [
            "Na <a href=\"/consultas/cardiologia-do-exercicio\">cardiologia do exercício</a>, a ergoespirometria é o exame que mais me ajuda a transformar números em um plano de treino: as zonas de frequência cardíaca saem do seu próprio exame, e não de fórmulas genéricas.",
            "Também é muito útil quando a falta de ar não tem causa clara, porque mostra se o limite está no coração, no pulmão ou no condicionamento.",
        ],
        "faq": [
            ("Qual a diferença entre ergoespirometria e teste ergométrico?", "Os dois são feitos na esteira com eletrocardiograma. A ergoespirometria acrescenta a máscara que analisa o ar respirado, medindo o consumo de oxigênio (VO₂ máximo) e os limiares de treino. Por isso é mais completa para avaliar falta de ar e para prescrever exercício."),
            ("A ergoespirometria serve para atletas?", "Sim. É o exame de referência para medir o VO₂ máximo e definir zonas de frequência cardíaca para corrida, ciclismo, triathlon e outros esportes."),
            ("A máscara atrapalha a respiração?", "Não. Ela apenas coleta o ar que você respira para análise. Nos primeiros minutos pode parecer estranha, mas a maioria das pessoas se adapta rapidamente."),
        ],
        "relacionados": ["teste-ergometrico", "cardiologia-do-exercicio", "reabilitacao-inpulse", "ecocardiograma"],
    },
    "mapa-24-horas": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "MAPA 24 horas",
        "resumo": "Monitorização da pressão arterial durante o dia e o sono.",
        "title": "MAPA 24 Horas em Colatina-ES | Dr. Marcio Leite",
        "description": "Exame MAPA 24 horas (Holter de pressão) em Colatina-ES: mede a pressão arterial no dia a dia e no sono, com laudo de cardiologista. Agende no WhatsApp.",
        "h1": "MAPA 24 horas em Colatina",
        "aka": ["Monitorização Ambulatorial da Pressão Arterial", "Holter de pressão"],
        "lead": "A MAPA (Monitorização Ambulatorial da Pressão Arterial) mede a pressão automaticamente várias vezes ao longo de 24 horas, inclusive durante o sono. Em Colatina-ES, o exame é feito no mesmo endereço do meu consultório, com laudo de cardiologista.",
        "o_que_e": [
            "Uma medida isolada no consultório pode enganar. A MAPA mostra o comportamento da pressão na sua rotina e à noite.",
            "Isso permite confirmar ou afastar a hipertensão, identificar a hipertensão do avental branco (pressão alta só no consultório) e a hipertensão mascarada (pressão normal no consultório, mas alta no dia a dia), e verificar se o tratamento está controlando a pressão nas 24 horas.",
        ],
        "indicacoes": [
            "Confirmar o diagnóstico de hipertensão arterial",
            "Suspeita de hipertensão do avental branco ou mascarada",
            "Avaliar se os remédios estão controlando a pressão ao longo do dia e da noite",
            "Pressão de difícil controle ou episódios de pressão baixa",
        ],
        "como": [
            "Um manguito é colocado no braço e ligado a um pequeno aparelho na cintura, que infla sozinho em intervalos programados.",
            "Você mantém a rotina, anota atividades, sintomas e horário de dormir, e volta no dia seguinte para retirar o aparelho.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Tomar banho antes: o aparelho não pode ser molhado.",
            "Vir com camisa de manga curta e folgada.",
            "Manter os medicamentos normalmente, salvo orientação médica.",
        ],
        "nota_medico": [
            "Uso a MAPA principalmente quando as medidas do consultório não contam a história toda, e para checar se o tratamento cobre as 24 horas, inclusive à noite, período em que a pressão costuma ser mais importante para o risco cardiovascular.",
            "O resultado é sempre interpretado junto com a sua história e as medidas feitas em casa.",
        ],
        "faq": [
            ("MAPA e Holter são o mesmo exame?", "Não. A MAPA mede a pressão arterial. O <a href=\"/exames/holter\">Holter</a> registra o ritmo do coração (eletrocardiograma). Por isso a MAPA às vezes é chamada de \"Holter de pressão\"."),
            ("Posso dormir com o aparelho da MAPA?", "Sim, e é necessário: as medidas durante o sono fazem parte da avaliação."),
            ("Posso trabalhar normalmente com a MAPA?", "Sim. A ideia é registrar um dia comum. No momento de cada medida, mantenha o braço parado e relaxado, ao lado do corpo."),
        ],
        "relacionados": ["holter", "ecocardiograma", "teste-ergometrico", "risco-cirurgico"],
    },
    "holter": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "Holter 24 horas e 7 dias",
        "resumo": "Registro contínuo do ritmo do coração para palpitações e arritmias.",
        "title": "Holter 24h e 7 Dias em Colatina-ES | Dr. Marcio Leite",
        "description": "Holter 24 horas e 7 dias em Colatina-ES: monitora batimentos para investigar palpitações, tonturas e arritmias. Veja o preparo e agende pelo WhatsApp.",
        "h1": "Holter 24 horas e Holter de 7 dias em Colatina",
        "aka": ["Holter", "Eletrocardiografia dinâmica", "Holter de longa duração"],
        "lead": "O Holter é um pequeno gravador ligado a eletrodos no peito que registra todos os batimentos do coração durante a sua rotina. Em Colatina-ES, o aparelho é instalado no mesmo endereço do meu consultório, nas versões de 24 horas e de 7 dias, com laudo de cardiologista.",
        "o_que_e": [
            "Muitas arritmias aparecem só em alguns momentos do dia. Ao gravar o ritmo de forma contínua, o Holter mostra a frequência cardíaca ao longo do dia e da noite, extrassístoles, taquicardias, pausas e bloqueios, e relaciona esses achados aos sintomas que você anotar.",
            "O Holter de 7 dias aumenta a chance de flagrar arritmias que acontecem de vez em quando, como episódios de fibrilação atrial, e por isso é útil quando os sintomas não aparecem todos os dias.",
        ],
        "indicacoes": [
            "Palpitações, batedeira ou coração acelerado",
            "Tonturas, mal-estar ou desmaios",
            "Investigação e controle de arritmias, como a fibrilação atrial, inclusive após AVC",
            "Holter de 24 horas normal com sintomas que continuam (indicação do Holter de 7 dias)",
            "Avaliação de marca-passo e do efeito de medicamentos",
        ],
        "como": [
            "Na clínica, os eletrodos são fixados no tórax e conectados ao gravador. Você segue a rotina normal e anota em um diário os horários de atividades e sintomas.",
            "No Holter de 24 horas, você volta no dia seguinte para retirar o aparelho. No de 7 dias, os cuidados durante a semana são explicados na colocação.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Tomar banho antes da instalação: o aparelho não pode ser molhado.",
            "Não usar cremes ou óleos na pele do tórax.",
            "Homens: se possível, vir com o tórax sem pelos ou aparado.",
            "Manter a rotina e os medicamentos normalmente, salvo orientação médica.",
        ],
        "nota_medico": [
            "A escolha entre 24 horas e 7 dias depende principalmente da frequência dos sintomas: se acontecem quase todo dia, 24 horas costumam bastar; se são esporádicos, um registro mais longo tem mais chance de responder à pergunta.",
            "Por isso o diário de sintomas é tão importante: é ele que permite ligar o que você sentiu ao que o coração fez naquele momento.",
        ],
        "faq": [
            ("Posso tomar banho com o Holter?", "Não. O gravador não pode ser molhado. Por isso, tome banho antes da instalação."),
            ("Qual a diferença entre Holter 24 horas e Holter de 7 dias?", "A duração. Se os sintomas são raros e não acontecem todo dia, o Holter de 7 dias aumenta a chance de registrar a arritmia."),
            ("Holter e MAPA são a mesma coisa?", "Não. O Holter registra o ritmo do coração. A <a href=\"/exames/mapa-24-horas\">MAPA</a> mede a pressão arterial."),
        ],
        "relacionados": ["mapa-24-horas", "tilt-teste", "ecocardiograma", "teste-ergometrico"],
    },
    "ecocardiograma": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "Ecocardiograma",
        "resumo": "Ultrassom do coração: cavidades, válvulas e força de contração.",
        "title": "Ecocardiograma em Colatina-ES | Dr. Marcio Leite",
        "description": "Ecocardiograma bidimensional transtorácico (Doppler) em Colatina-ES. Ultrassom do coração sem jejum, no Ed. WB Centro Médico. Agende pelo WhatsApp.",
        "h1": "Ecocardiograma em Colatina",
        "aka": ["Ecodopplercardiograma", "Ecocardiograma bidimensional transtorácico", "Eco do coração"],
        "lead": "O ecocardiograma (ecodopplercardiograma) é o ultrassom do coração. Avalia o tamanho das cavidades, a força de contração, as válvulas e o fluxo de sangue com Doppler colorido. Em Colatina-ES, é feito no mesmo endereço do meu consultório, sem dor, sem radiação e sem jejum.",
        "o_que_e": [
            "Com o transdutor de ultrassom apoiado no tórax, o médico vê o coração em movimento e mede a fração de ejeção (a força de bombeamento), a espessura das paredes, o funcionamento das válvulas e a pressão estimada no pulmão.",
        ],
        "indicacoes": [
            "Investigação de sopro, falta de ar, inchaço ou cansaço",
            "Avaliação de doenças das válvulas",
            "Hipertensão arterial (avaliação de hipertrofia do coração)",
            "Insuficiência cardíaca e acompanhamento após infarto",
            "Avaliação antes de cirurgias e para liberação de atividade física, quando indicado",
        ],
        "como": [
            "Você fica deitado, de lado, e o médico desliza o transdutor com gel sobre o tórax. Eletrodos registram o ritmo cardíaco durante o exame. Não há dor nem agulhas.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Não precisa de jejum.",
            "Prefira roupa de duas peças, para facilitar o acesso ao tórax.",
            "Traga exames cardiológicos anteriores, se tiver.",
        ],
        "nota_medico": [
            "O ecocardiograma é um dos exames que mais ajudam a entender a estrutura do coração. Ele é indicado a partir da consulta, quando há sintomas, sopro, pressão alta de longa data ou outra razão clínica, e não como exame de rotina para todos.",
        ],
        "faq": [
            ("Ecocardiograma e ecodopplercardiograma são o mesmo exame?", "Sim. O nome completo é ecodopplercardiograma, porque o exame usa o Doppler para avaliar o fluxo de sangue. No dia a dia ele é chamado de ecocardiograma ou simplesmente eco."),
            ("Precisa de jejum para o ecocardiograma?", "Não. O ecocardiograma transtorácico não precisa de nenhum preparo especial."),
            ("O ecocardiograma dói?", "Não. O exame usa apenas ultrassom e gel sobre a pele, sem agulhas e sem radiação."),
            ("Onde fazer ecocardiograma transtorácico em Colatina?", "Em Colatina-ES, o ecocardiograma bidimensional transtorácico é realizado no mesmo endereço do meu consultório, no Edifício WB Centro Médico (Rua Cassiano Castelo, 396, Centro), com agendamento pelo WhatsApp."),
        ],
        "relacionados": ["teste-ergometrico", "holter", "mapa-24-horas", "risco-cirurgico"],
    },
    "eletrocardiograma": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "Eletrocardiograma",
        "resumo": "Exame rápido e indolor da atividade elétrica do coração.",
        "title": "Eletrocardiograma (ECG) em Colatina-ES | Dr. Marcio Leite",
        "description": "Eletrocardiograma (ECG) em Colatina-ES: exame rápido e indolor do ritmo cardíaco para check-up e risco cirúrgico. Sem jejum. Agende pelo WhatsApp.",
        "h1": "Eletrocardiograma em Colatina",
        "aka": ["ECG", "Eletrocardiograma de repouso", "Eletro"],
        "lead": "O eletrocardiograma (ECG) registra a atividade elétrica do coração em repouso. É rápido, indolor e não precisa de jejum. No meu consultório, em Colatina-ES, o ECG é feito durante a própria consulta, e eu interpreto o traçado na hora, junto com a sua avaliação.",
        "o_que_e": [
            "Eletrodos colocados no peito, nos punhos e nos tornozelos captam os sinais elétricos do coração. O traçado mostra o ritmo, a frequência e possíveis sinais de sobrecarga das cavidades, de falta de oxigênio no músculo (isquemia) ou de um infarto antigo.",
            "Também identifica muitas arritmias, bloqueios na condução elétrica e alterações que podem estar ligadas a medicamentos ou a alterações de sais minerais no sangue.",
        ],
        "indicacoes": [
            "Check-up cardiológico",
            "Avaliação de risco cirúrgico",
            "Investigação de palpitações, dor no peito, falta de ar, tontura ou desmaio",
            "Avaliação antes de iniciar atividade física ou esporte",
            "Acompanhamento de hipertensão, doença cardíaca e do efeito de alguns medicamentos",
        ],
        "como": [
            "Você fica deitado por alguns minutos enquanto o aparelho registra o traçado. Não há dor nem choque: os eletrodos apenas captam os sinais que o próprio coração produz.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Não precisa de jejum.",
            "Evitar cremes ou óleos na pele do tórax no dia.",
            "Prefira roupa de duas peças, para facilitar a colocação dos eletrodos.",
            "Trazer eletrocardiogramas anteriores, se tiver, para comparação.",
        ],
        "nota_medico": [
            "O eletrocardiograma é simples, mas muito informativo quando é interpretado junto com a sua história. Comparar com traçados antigos ajuda bastante, por isso vale guardar e trazer os exames anteriores.",
            "Um ECG normal em repouso não afasta todas as doenças do coração. Quando os sintomas aparecem só em alguns momentos ou durante o esforço, podem ser indicados outros exames, como o <a href=\"/exames/holter\">Holter</a> ou o <a href=\"/exames/teste-ergometrico\">teste ergométrico</a>, sempre caso a caso.",
        ],
        "faq": [
            ("Eletrocardiograma precisa de jejum?", "Não. O ECG não precisa de nenhum preparo especial."),
            ("Quanto tempo demora o eletrocardiograma?", "O registro em si leva poucos minutos. O tempo maior é o da colocação e da retirada dos eletrodos."),
            ("Eletrocardiograma normal significa que o coração está bem?", "É um bom sinal, mas o ECG mostra o coração só naquele momento e em repouso. A avaliação completa considera também seus sintomas, fatores de risco e, quando indicado, outros exames."),
        ],
        "relacionados": ["holter", "teste-ergometrico", "ecocardiograma", "risco-cirurgico"],
    },
    "espirometria": {
        "secao": "exames",
        "tipo": "MedicalTest",
        "nome": "Espirometria",
        "resumo": "Prova de função pulmonar para falta de ar, asma e DPOC.",
        "title": "Espirometria em Colatina-ES | Dr. Marcio Leite",
        "description": "Espirometria (prova de função pulmonar) em Colatina-ES: avalia pulmões para falta de ar, asma e DPOC no Ed. WB Centro Médico. Agende pelo WhatsApp.",
        "h1": "Espirometria em Colatina",
        "aka": ["Prova de função pulmonar", "Exame do sopro"],
        "lead": "A espirometria mede quanto ar os pulmões conseguem soprar e com que velocidade, antes e depois de um broncodilatador. Em Colatina-ES, o exame é feito no mesmo endereço do meu consultório.",
        "o_que_e": [
            "É o principal exame para diagnosticar e acompanhar a asma e a DPOC (doença pulmonar obstrutiva crônica). Também ajuda a investigar tosse crônica e falta de ar e a avaliar o risco respiratório antes de cirurgias.",
            "Comparar o resultado antes e depois do broncodilatador mostra se a obstrução das vias aéreas melhora com o remédio, uma informação importante para o diagnóstico e o tratamento.",
        ],
        "indicacoes": [
            "Falta de ar ou cansaço sem causa definida",
            "Diagnóstico e acompanhamento de asma e DPOC",
            "Tosse crônica",
            "Avaliação pré-operatória, quando indicada",
            "Acompanhamento de fumantes e ex-fumantes",
        ],
        "como": [
            "Sentado, você enche o pulmão e sopra com força em um bocal ligado ao espirômetro, repetindo algumas vezes para garantir um resultado confiável.",
            "Depois, inala um broncodilatador e repete o teste após alguns minutos para comparar.",
        ],
        "preparo_titulo": "Preparo",
        "preparo": [
            "Evitar refeição pesada, café e cigarro nas horas anteriores.",
            "Bombinhas e medicações inalatórias: siga a orientação do médico que solicitou o exame sobre suspender ou não.",
            "Vir com roupa confortável, que não aperte o tórax e o abdome.",
        ],
        "nota_medico": [
            "Como cardiologista, peço a espirometria principalmente quando a falta de ar não se explica pelo coração. Coração e pulmão trabalham juntos, e muitas pessoas têm um pouco de cada causa.",
            "Quando é preciso entender o limite durante o esforço, a <a href=\"/exames/ergoespirometria\">ergoespirometria</a> complementa a espirometria, porque avalia coração e pulmões ao mesmo tempo, em movimento.",
        ],
        "faq": [
            ("Preciso parar a bombinha antes da espirometria?", "Depende do objetivo do exame. Siga a orientação do médico que pediu o exame e confirme com a equipe no agendamento."),
            ("A espirometria é cansativa?", "Exige sopros fortes e repetidos, o que pode causar um leve cansaço ou tontura passageira. Você pode descansar entre as tentativas."),
            ("Qual a diferença entre espirometria e ergoespirometria?", "A espirometria avalia os pulmões em repouso, com sopros em um bocal. A ergoespirometria é feita na esteira e avalia coração, pulmões e músculos juntos durante o esforço."),
        ],
        "relacionados": ["ergoespirometria", "ecocardiograma", "risco-cirurgico", "eletrocardiograma"],
    },
    "risco-cirurgico": {
        "secao": "consultas",
        "tipo": "MedicalProcedure",
        "nome": "Risco Cirúrgico",
        "resumo": "Avaliação cardiológica antes de cirurgias, com parecer para a equipe.",
        "title": "Risco Cirúrgico em Colatina-ES | Dr. Marcio Leite",
        "description": "Avaliação de risco cirúrgico (pré-operatório) em Colatina-ES com cardiologista (RQE 6134). Parecer completo e o que levar. Agende pelo WhatsApp.",
        "h1": "Avaliação de risco cirúrgico em Colatina",
        "aka": ["Avaliação pré-operatória", "Parecer cardiológico para cirurgia"],
        "lead": "A avaliação de risco cirúrgico é uma consulta cardiológica feita antes de uma cirurgia para estimar o risco de complicações do coração e preparar você da melhor forma para o procedimento. Ao final, entrego um parecer para o cirurgião e o anestesista.",
        "o_que_e": [
            "Toda cirurgia e toda anestesia exigem um esforço extra do coração. A avaliação pré-operatória considera o tipo e o porte da cirurgia, a sua saúde cardiovascular, os seus medicamentos e a sua capacidade física para estimar esse risco.",
            "Mais do que \"liberar\" a cirurgia, o objetivo é identificar o que pode ser ajustado antes, como pressão, ritmo cardíaco, açúcar no sangue e uso de medicamentos, para que o procedimento aconteça com mais segurança.",
        ],
        "indicacoes": [
            "Pedido do cirurgião ou do anestesista",
            "Cirurgias de médio e grande porte",
            "Quem tem doença cardíaca, hipertensão, diabetes ou já teve infarto ou AVC",
            "Uso de anticoagulantes, antiagregantes (como AAS e clopidogrel) ou vários medicamentos",
            "Sintomas como falta de ar, dor no peito, palpitações ou cansaço aos esforços",
        ],
        "como": [
            "A consulta inclui a sua história clínica, exame físico, revisão de todos os medicamentos e eletrocardiograma, quando indicado.",
            "Outros exames só são pedidos quando o resultado pode mudar a conduta. As diretrizes não recomendam exames de rotina para todos os pacientes, e a escolha é feita caso a caso. Ao final, você recebe um parecer por escrito com a estimativa de risco e as orientações para a equipe cirúrgica.",
        ],
        "preparo_titulo": "O que levar",
        "preparo": [
            "Pedido ou relatório do cirurgião, com o tipo de cirurgia e a data prevista, se já houver.",
            "Exames cardiológicos e laboratoriais recentes.",
            "Lista ou receitas de todos os medicamentos em uso, com as doses.",
            "Laudos de cirurgias, internações ou procedimentos anteriores.",
        ],
        "nota_medico": [
            "Recomendo agendar a avaliação com algumas semanas de antecedência. Assim há tempo para algum exame complementar ou ajuste de tratamento, se necessário, sem atrasar a cirurgia.",
            "Nunca suspenda medicamentos por conta própria antes da cirurgia, principalmente anticoagulantes e remédios do coração. Essa orientação é feita de forma individual, em conjunto com o cirurgião.",
        ],
        "faq": [
            ("Quanto tempo antes da cirurgia devo fazer o risco cirúrgico?", "O ideal é com algumas semanas de antecedência, para que haja tempo de realizar exames ou ajustes de tratamento, se forem necessários."),
            ("Preciso fazer muitos exames para o risco cirúrgico?", "Não necessariamente. Os exames são escolhidos conforme o seu caso e o tipo de cirurgia. Muitas pessoas precisam apenas da consulta e do eletrocardiograma."),
            ("Devo parar meus remédios antes da cirurgia?", "Não por conta própria. Alguns medicamentos devem ser mantidos e outros ajustados. A orientação é individual e feita em conjunto com o cirurgião."),
        ],
        "relacionados": ["ecocardiograma", "teste-ergometrico", "mapa-24-horas", "holter"],
    },
    "cardiologia-do-exercicio": {
        "secao": "consultas",
        "tipo": "MedicalProcedure",
        "nome": "Cardiologia do Exercício",
        "resumo": "Avaliação antes do esporte e prescrição segura de treino.",
        "title": "Cardiologia do Exercício em Colatina-ES | Dr. Marcio Leite",
        "description": "Cardiologia do exercício e esporte em Colatina-ES: avaliação antes de treinar, check-up para atletas e treino seguro. Agende pelo WhatsApp.",
        "h1": "Cardiologia do exercício em Colatina",
        "aka": ["Cardiologia do esporte", "Avaliação pré-participação esportiva", "Check-up para esporte"],
        "lead": "A cardiologia do exercício cuida de quem quer treinar com segurança: desde quem vai começar uma atividade física até corredores, ciclistas e atletas amadores, e também pessoas com doença cardíaca que precisam de um treino bem dosado. Em Colatina-ES, a avaliação é feita no meu consultório, com estrutura para exames de esforço no mesmo endereço.",
        "o_que_e": [
            "O exercício é um dos melhores tratamentos para o coração, mas a intensidade certa varia de pessoa para pessoa. A avaliação pré-participação procura doenças cardíacas silenciosas que podem se manifestar no esforço e define limites seguros para o seu treino.",
            "A partir dela, a prescrição de exercício pode ser feita com base nos seus próprios dados, como frequência cardíaca e limiares, e não em fórmulas genéricas.",
        ],
        "indicacoes": [
            "Quem vai começar academia, corrida, ciclismo ou outro esporte",
            "Corredores, ciclistas, triatletas e atletas amadores que querem treinar com segurança",
            "Quem tem histórico familiar de doença cardíaca ou de morte súbita",
            "Pessoas com hipertensão, diabetes, colesterol alto ou doença cardíaca que querem se exercitar",
            "Sintomas durante o esforço, como dor no peito, falta de ar desproporcional, palpitações ou tontura",
        ],
        "como": [
            "A consulta inclui história clínica e familiar, exame físico e eletrocardiograma. Conforme o seu caso e os seus objetivos, podem ser indicados exames como o <a href=\"/exames/teste-ergometrico\">teste ergométrico</a>, a <a href=\"/exames/ergoespirometria\">ergoespirometria</a> ou o <a href=\"/exames/ecocardiograma\">ecocardiograma</a>.",
            "Com os resultados, você recebe orientações práticas: tipo de exercício, intensidade, zonas de frequência cardíaca e sinais de alerta para interromper o treino.",
        ],
        "preparo_titulo": "O que levar",
        "preparo": [
            "Exames cardiológicos e laboratoriais recentes, se tiver.",
            "Lista de medicamentos e suplementos em uso.",
            "Informações sobre o seu treino atual e os seus objetivos (provas, metas, frequência semanal).",
            "Dados do relógio ou aplicativo de treino, se usar.",
        ],
        "nota_medico": [
            "Meu objetivo não é afastar ninguém do esporte, e sim permitir que você treine mais e melhor, com segurança. A maioria das pessoas sai da avaliação com mais liberdade para treinar, e não com menos.",
            "Para quem tem doença cardíaca, o exercício bem prescrito faz parte do tratamento. Quando há indicação de treino supervisionado, oriento a <a href=\"https://www.inpulsecolatina.com.br/programas/reabilitacao-cardiovascular/\" target=\"_blank\" rel=\"noopener\">reabilitação cardiovascular</a> na InPulse, no mesmo endereço.",
        ],
        "faq": [
            ("Preciso de avaliação cardiológica antes de começar a treinar?", "É recomendada principalmente para quem tem fatores de risco, histórico familiar de doença cardíaca, sintomas ou vai iniciar treinos intensos. Na consulta, definimos o que faz sentido para o seu caso."),
            ("Quem tem doença cardíaca pode fazer exercício?", "Na grande maioria dos casos, sim, e deve. O exercício precisa ser prescrito de forma individual, com intensidade adequada e, quando indicado, supervisionado."),
            ("Qual exame mostra as minhas zonas de treino?", "A ergoespirometria é o exame de referência, porque mede o VO₂ máximo e os limiares ventilatórios. Em alguns casos, o teste ergométrico já é suficiente."),
        ],
        "relacionados": ["ergoespirometria", "teste-ergometrico", "reabilitacao-inpulse", "ecocardiograma"],
    },
}

# Cartões de "Veja também" que levam para fora do site
LINKS_EXTERNOS = {
    "reabilitacao-inpulse": {
        "nome": "Reabilitação Cardíaca ↗",
        "resumo": "Exercício supervisionado após infarto, cirurgia e insuficiência cardíaca, na InPulse.",
        "url": "https://www.inpulsecolatina.com.br/programas/reabilitacao-cardiovascular/",
    },
}

# --------------------------------------------------------------------------
# Montagem do HTML
# --------------------------------------------------------------------------


def url_pagina(slug):
    return f"/{PAGINAS[slug]['secao']}/{slug}"


def wa_link(texto):
    return f"https://wa.me/{WA_NUM}?text={quote(texto)}"


def lista(itens, classe="check-list"):
    return f'<ul class="{classe}">' + "".join(f"<li>{i}</li>" for i in itens) + "</ul>"


def paragrafos(itens):
    return "".join(f"<p>{p}</p>" for p in itens)


def figura(img):
    if not img:
        return ""
    return f"""
              <figure class="content-figure">
                <img src="{img['src']}" alt="{img['alt']}" width="{img['largura']}" height="{img['altura']}" loading="lazy" decoding="async">
                <figcaption>{img['legenda']}</figcaption>
              </figure>"""


def texto_puro(html):
    import re
    return re.sub(r"<[^>]+>", "", html)


def schema(slug, p):
    url = SITE + url_pagina(slug)
    secao_nome = "Exames" if p["secao"] == "exames" else "Consultas"
    dados = [
        {
            "@context": "https://schema.org",
            "@type": "MedicalWebPage",
            "name": p["title"],
            "url": url,
            "description": p["description"],
            "inLanguage": "pt-BR",
            "lastReviewed": ATUALIZADO,
            "about": {"@type": p["tipo"], "name": p["nome"], "alternateName": p["aka"]},
            "reviewedBy": {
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
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": secao_nome, "item": SITE + ("/#diferencial" if p["secao"] == "exames" else "/#consultas")},
                {"@type": "ListItem", "position": 3, "name": p["nome"], "item": url},
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": texto_puro(a)}}
                for q, a in p["faq"]
            ],
        },
    ]
    return "\n".join(
        f'  <script type="application/ld+json">\n{json.dumps(d, ensure_ascii=False, indent=2)}\n  </script>' for d in dados
    )


def cartao_relacionado(chave):
    if chave in LINKS_EXTERNOS:
        d = LINKS_EXTERNOS[chave]
        href = f'href="{d['url']}" target="_blank" rel="noopener"'
    else:
        d = PAGINAS[chave]
        href = f'href="{url_pagina(chave)}"'
    return f"""
          <a class="related-card" {href}>
            <h3>{d['nome']}</h3>
            <p>{d['resumo']}</p>
          </a>"""


def pagina(slug, p):
    url = SITE + url_pagina(slug)
    secao_nome = "Exames" if p["secao"] == "exames" else "Consultas"
    secao_link = "/#diferencial" if p["secao"] == "exames" else "/#consultas"
    tag = "Exame em Colatina-ES" if p["secao"] == "exames" else "Consulta em Colatina-ES"
    wa_texto = f"Olá! Vim pela página de {p['nome']} do site e gostaria de agendar com o Dr. Marcio Leite Rodrigues."
    wa = wa_link(wa_texto)
    aka = " · ".join(p["aka"])

    faq_html = "".join(
        f"""
            <div class="faq-item">
              <button class="faq-question">
                <span>{q}</span>
                <span class="faq-icon">+</span>
              </button>
              <div class="faq-answer"><p>{a}</p></div>
            </div>"""
        for q, a in p["faq"]
    )

    relacionados = "".join(cartao_relacionado(r) for r in p["relacionados"])

    exames_footer = "".join(
        f'<li><a href="{url_pagina(s)}">{d["nome"]}</a></li>' for s, d in PAGINAS.items()
    )
    exames_footer += f'<li><a href="{LINKS_EXTERNOS["reabilitacao-inpulse"]["url"]}" target="_blank" rel="noopener">Reabilitação Cardíaca (InPulse) ↗</a></li>'

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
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

  <title>{p['title']}</title>
  <meta name="description" content="{p['description']}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <link rel="canonical" href="{url}">

  <meta property="og:locale" content="pt_BR">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{p['title']}">
  <meta property="og:description" content="{p['description']}">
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
  <link rel="stylesheet" href="/css/style.css">

{schema(slug, p)}
</head>
<body>

  <aside class="top-bar">
    <div class="container">
      <div class="top-bar-left">
        <span class="top-item">
          <svg fill="none" viewBox="0 0 24 24" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"/><path stroke-linecap="round" stroke-linejoin="round" d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"/></svg>
          Edifício WB Centro Médico, 2º Andar • Rua Cassiano Castelo, 396, Centro - Colatina/ES
        </span>
      </div>
      <div class="top-bar-right">
        <span class="top-item">
          WhatsApp Principal: <a href="{wa}" target="_blank" rel="noopener noreferrer" class="top-highlight" data-cta="{slug}-topbar">(27) 99831-0528</a>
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
          <li><a href="/#faq">Dúvidas</a></li>
          <li><a href="/#localizacao">Consultório</a></li>
        </ul>
      </nav>

      <div class="nav-cta-wrap">
        <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-sm" data-cta="{slug}-header">
          {WA_SVG}
          Agendar no WhatsApp
        </a>
        <button class="mobile-toggle" aria-label="Menu principal" aria-expanded="false">☰</button>
      </div>
    </div>
  </header>

  <main>
    <section class="hero page-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Você está em">
          <a href="/">Início</a> <span>›</span>
          <a href="{secao_link}">{secao_nome}</a> <span>›</span>
          <span aria-current="page">{p['nome']}</span>
        </nav>
        <div class="hero-content">
          <div class="hero-badge-crm">
            <span class="crm-pill">CRM-ES 7917 • RQE 6134</span>
            <span class="crm-text">{tag}</span>
          </div>
          <h1 class="hero-title">{p['h1']}</h1>
          <p class="page-aka">Também conhecido como: <strong>{aka}</strong></p>
          <p class="hero-description">{p['lead']}</p>
          <div class="hero-actions">
            <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" data-cta="{slug}-hero">
              {WA_SVG}
              Agendar pelo WhatsApp
            </a>
            <a href="tel:+5527998310528" class="btn btn-outline-white btn-lg" data-cta="{slug}-hero-tel">
              Ligar (27) 99831-0528
            </a>
          </div>
        </div>
      </div>
    </section>

    <section class="page-body section-spacing">
      <div class="container">
        <div class="page-layout">

          <article>
            <section class="content-section">
              <h2>O que é</h2>
              {paragrafos(p['o_que_e'])}
            </section>

            <section class="content-section">
              <h2>Para quem é indicado</h2>
              {lista(p['indicacoes'])}
            </section>

            <section class="content-section">
              <h2>Como é feito</h2>
              {paragrafos(p['como'])}{figura(p.get('imagem'))}
            </section>

            <section class="content-section">
              <h2>{p['preparo_titulo']}</h2>
              <div class="prep-box">
                {lista(p['preparo'])}
                <p class="prep-note">As orientações são confirmadas pela equipe no agendamento. Siga também as orientações do seu médico.</p>
              </div>
            </section>

            <section class="content-section">
              <h2>Como eu conduzo na prática</h2>
              <div class="doctor-note">
                {paragrafos(p['nota_medico'])}
              </div>
            </section>

            <section class="content-section page-faq">
              <h2>Dúvidas frequentes</h2>
              <div class="faq-container">{faq_html}
              </div>
            </section>

            <p class="page-footnote">
              Conteúdo escrito e revisado pelo Dr. Marcio Leite Rodrigues · Médico cardiologista · CRM-ES 7917 · RQE 6134 (Cardiologia) · RQE 12690 (Ergometria). Atualizado em {ATUALIZADO_BR}. As informações têm caráter educativo e não substituem a consulta médica.
            </p>
          </article>

          <aside class="page-aside">
            <div class="side-card">
              <h3>{'Agende o exame' if p['secao'] == 'exames' else 'Agende sua consulta'}</h3>
              <p>Fale com a equipe pelo WhatsApp. A mensagem já vai pronta.</p>
              <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp" data-cta="{slug}-aside">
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
                  <a href="tel:+5527998310528" data-cta="{slug}-aside-tel">(27) 99831-0528</a>
                </div>
                <a href="{MAPS_URL}" target="_blank" rel="noopener noreferrer">Como chegar no Google Maps →</a>
              </div>
            </div>

            <div class="side-card side-doctor">
              <img src="/images/dr-marcio-consultorio-480.webp" alt="Dr. Marcio Leite Rodrigues, médico cardiologista em Colatina" width="72" height="72" loading="lazy">
              <div>
                <h3>Dr. Marcio Leite Rodrigues</h3>
                <p>Cardiologista (RQE 6134) com área de atuação em Ergometria (RQE 12690) · CRM-ES 7917</p>
              </div>
            </div>
          </aside>

        </div>
      </div>
    </section>

    <section class="related section-spacing">
      <div class="container">
        <span class="section-tag">Veja também</span>
        <h2 class="section-title">Outros exames e consultas</h2>
        <div class="related-grid">{relacionados}
        </div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container">
        <div class="final-cta-content">
          <h2>Ficou com alguma dúvida?</h2>
          <p>Fale com a equipe do Dr. Marcio Leite Rodrigues pelo WhatsApp para saber horários, preparo e valores.</p>
          <div class="final-cta-buttons">
            <a href="{wa}" target="_blank" rel="noopener noreferrer" class="btn btn-whatsapp btn-lg" data-cta="{slug}-final">
              💬 Agendar pelo WhatsApp
            </a>
            <a href="tel:+5527998310528" class="btn btn-outline-white btn-lg" data-cta="{slug}-final-tel">
              📞 Ligar para (27) 99831-0528
            </a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <h3>Dr. Marcio Leite Rodrigues</h3>
          <p>Médico Cardiologista e Intensivista dedicado ao atendimento humanizado, diagnóstico clínico avançado e prevenção em Colatina e região Norte do Espírito Santo.</p>
          <span class="footer-crm-badge">CRM-ES 7917 • RQE 6134</span>
        </div>
        <div>
          <h4 class="footer-heading">Exames & Consultas</h4>
          <ul class="footer-links">
            {exames_footer}
          </ul>
        </div>
        <div>
          <h4 class="footer-heading">Canais de Atendimento</h4>
          <ul class="footer-links">
            <li><span>{ENDERECO_LINHA1}</span></li>
            <li><span>{ENDERECO_LINHA2}</span></li>
            <li><span>{ENDERECO_LINHA3}</span></li>
            <li><a href="https://wa.me/{WA_NUM}" target="_blank" rel="noopener noreferrer" data-cta="{slug}-footer-wa1">WhatsApp Principal: (27) 99831-0528</a></li>
            <li><a href="https://wa.me/5527992556722" target="_blank" rel="noopener noreferrer" data-cta="{slug}-footer-wa2">WhatsApp Alternativo: (27) 99255-6722</a></li>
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

  <a href="{wa}" class="float-wa-btn" target="_blank" rel="noopener noreferrer" title="Agendar via WhatsApp" aria-label="Agendar no WhatsApp" data-cta="{slug}-float">
    <div class="float-wa-status-dot"></div>
    <div class="float-wa-icon">{WA_SVG}</div>
    <div class="float-wa-text">
      <span class="float-wa-title">Dr. Marcio Leite</span>
      <span class="float-wa-action">Agendar</span>
    </div>
  </a>

  <script src="/js/main.js"></script>
</body>
</html>
"""


def sitemap():
    blog_atualizado = ATUALIZADO
    urls = []
    try:
        from gerar_artigos import ARTIGOS, ATUALIZADO as blog_atualizado
        urls.append((SITE + "/", "1.0", blog_atualizado))
        urls.extend((SITE + url_pagina(s), "0.8", ATUALIZADO) for s in PAGINAS)
        urls.append((SITE + "/blog", "0.7", blog_atualizado))
        urls.extend((f"{SITE}/blog/{s}", "0.7", a.get("publicado", blog_atualizado)) for s, a in ARTIGOS.items())
    except ImportError:
        urls = [(SITE + "/", "1.0", ATUALIZADO)] + [(SITE + url_pagina(s), "0.8", ATUALIZADO) for s in PAGINAS]
    itens = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{mod}</lastmod>\n    <priority>{pr}</priority>\n  </url>"
        for u, pr, mod in urls
    )
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{itens}\n</urlset>\n'


if __name__ == "__main__":
    for slug, dados in PAGINAS.items():
        destino = RAIZ / dados["secao"] / slug / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(pagina(slug, dados), encoding="utf-8")
        print("ok", destino.relative_to(RAIZ))
    (RAIZ / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print("ok sitemap.xml")
