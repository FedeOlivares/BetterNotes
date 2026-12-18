#!/usr/bin/env python3
"""Builds the static site: English at the root, Spanish in es/, Portuguese in pt/.
Run `python3 tools/build.py` from the repo root, then commit the generated HTML. All text lives in this file."""
import html, os

EMAIL = "ramblaapps@gmail.com"
DOWNLOAD_URL = "https://github.com/FedeOlivares/Betternotes-Site/releases"  # DOWNLOAD_URL: change here for the Play Store link
UPDATED = {"en": "18 December 2026", "es": "18 de diciembre de 2026", "pt": "18 de dezembro de 2026"}

L = {}
L["en"] = dict(
    code="en", name="English", prefix="",
    title="BetterNotes: notes and PDF annotation for your stylus",
    desc="BetterNotes is a stylus-first note-taking and PDF annotation app for Android tablets. Fully offline, no account.",
    nav=("Features", "Screens", "Privacy"),
    pills=("No account", "No ads", "No cloud"),
    h1="Notes and PDFs, made for the stylus.",
    lead="Write, draw, annotate PDFs, plan your year and keep your study material in notebooks. It all stays on your device, and handwriting search runs on it too.",
    download="Download", policy="Privacy policy",
    note="Needs Android 15 or newer. Built for tablets with a stylus and tested on multiple Android tablets. The app is in English and Spanish.",
    feat_h="What you can do",
    tabs=(
        ("Draw", "Write the way you think", ["Pen, pencil, highlighter and creative brushes such as oil, watercolor and comics", "Pressure sensitivity, stabilization and a stylus eraser end", "Shape recognition: hold the pen still and a rough shape turns clean", "Paint bucket, shapes, arrows and tape"]),
        ("Insert", "Put anything on the page", ["Text boxes, with handwriting that turns into typed text", "Tables, sticky notes and pictures from the camera, gallery or files", "Stickers, emoji and audio recordings", "Lasso selection, groups, layers, undo and redo"]),
        ("Aids", "Small helpers", ["A ruler over the canvas", "A loupe to write small in a magnified window", "A laser pointer and an audio recorder", "A color picker"]),
        ("Pages", "Notebooks that fit your work", ["About fifty covers and many templates: lined, dotted, grid, Cornell, music score and more", "A full planner with a year calendar and monthly, weekly and daily pages", "PDFs, an infinite canvas and split-screen editing", "Search that finds your handwriting and typed text, in English and Spanish"]),
    ),
    shots_h="A look inside",
    alts=("The library", "The new notebook sheet", "A planner page with the pen settings", "A selected shape with its menu"),
    tagline="Your notes stay on your device.", contact="Contact", rights="All rights reserved.",
    fonts="Font: Plus Jakarta Sans, SIL Open Font License.",
    langlabel="Language",
)
L["es"] = dict(
    code="es", name="Español", prefix="es/",
    title="BetterNotes: notas y anotación de PDF para tu lápiz",
    desc="BetterNotes es una app de notas y anotación de PDF pensada para el lápiz, para tablets Android. Sin conexión y sin cuenta.",
    nav=("Funciones", "Pantallas", "Privacidad"),
    pills=("Sin cuenta", "Sin anuncios", "Sin nube"),
    h1="Notas y PDF, hechos para el lápiz.",
    lead="Escribe, dibuja, anota PDF, planifica tu año y reúne tu material de estudio en cuadernos. Todo se queda en tu dispositivo, y la búsqueda de escritura a mano también funciona en él.",
    download="Descargar", policy="Política de privacidad",
    note="Requiere Android 15 o superior. Hecha para tablets con lápiz y probada en varias tablets Android. La app está en inglés y español.",
    feat_h="Qué puedes hacer",
    tabs=(
        ("Dibujar", "Escribe como piensas", ["Pluma, lápiz, resaltador y pinceles creativos como óleo, acuarela y cómic", "Sensibilidad a la presión, estabilización y el extremo borrador del lápiz", "Reconocimiento de formas: mantén quieto el lápiz y un trazo imperfecto se vuelve una forma limpia", "Bote de pintura, formas, flechas y cinta"]),
        ("Insertar", "Pon lo que quieras en la página", ["Cuadros de texto, con escritura a mano que se convierte en texto", "Tablas, notas adhesivas e imágenes desde la cámara, la galería o archivos", "Stickers, emoji y grabaciones de audio", "Selección con lazo, grupos, capas, deshacer y rehacer"]),
        ("Ayudas", "Pequeños ayudantes", ["Una regla sobre el lienzo", "Una lupa para escribir pequeño en una ventana ampliada", "Un puntero láser y una grabadora de audio", "Un selector de color"]),
        ("Páginas", "Cuadernos a la medida de tu trabajo", ["Unas cincuenta portadas y muchas plantillas: rayas, puntos, cuadrícula, Cornell, partitura y más", "Una agenda completa con calendario anual y páginas mensuales, semanales y diarias", "PDF, lienzo infinito y edición en pantalla dividida", "Una búsqueda que encuentra tu escritura a mano y el texto escrito, en inglés y español"]),
    ),
    shots_h="Un vistazo por dentro",
    alts=("La biblioteca", "La hoja de cuaderno nuevo", "Una página de agenda con los ajustes de la pluma", "Una forma seleccionada con su menú"),
    tagline="Tus notas se quedan en tu dispositivo.", contact="Contacto", rights="Todos los derechos reservados.",
    fonts="Tipografía: Plus Jakarta Sans, licencia SIL Open Font.",
    langlabel="Idioma",
)
L["pt"] = dict(
    code="pt", name="Português", prefix="pt/",
    title="BetterNotes: anotações e PDFs para a sua caneta",
    desc="BetterNotes é um app de anotações e de marcação de PDF pensado para a caneta, para tablets Android. Totalmente offline, sem conta.",
    nav=("Recursos", "Telas", "Privacidade"),
    pills=("Sem conta", "Sem anúncios", "Sem nuvem"),
    h1="Anotações e PDFs, feitos para a caneta.",
    lead="Escreva, desenhe, anote PDFs, planeje o seu ano e reúna o seu material de estudo em cadernos. Tudo fica no seu dispositivo, e a busca por escrita à mão também roda nele.",
    download="Baixar", policy="Política de privacidade",
    note="Requer Android 15 ou mais recente. Feito para tablets com caneta e testado em vários tablets Android. O app está em inglês e espanhol; esta página também está em português.",
    feat_h="O que você pode fazer",
    tabs=(
        ("Desenhar", "Escreva do jeito que você pensa", ["Caneta, lápis, marca-texto e pincéis criativos, como óleo, aquarela e quadrinhos", "Sensibilidade à pressão, estabilização e a ponta borracha da caneta", "Reconhecimento de formas: segure a caneta parada e um traço torto vira uma forma limpa", "Balde de tinta, formas, setas e fita"]),
        ("Inserir", "Coloque o que quiser na página", ["Caixas de texto, com escrita à mão que vira texto digitado", "Tabelas, post-its e imagens da câmera, da galeria ou de arquivos", "Stickers, emojis e gravações de áudio", "Seleção com laço, grupos, camadas, desfazer e refazer"]),
        ("Auxílios", "Pequenos ajudantes", ["Uma régua sobre a tela de desenho", "Uma lupa para escrever pequeno em uma janela ampliada", "Um ponteiro laser e um gravador de áudio", "Um seletor de cor"]),
        ("Páginas", "Cadernos sob medida para o seu trabalho", ["Cerca de cinquenta capas e muitos modelos: pautado, pontilhado, quadriculado, Cornell, partitura e mais", "Um planner completo com calendário anual e páginas mensais, semanais e diárias", "PDFs, tela infinita e edição em tela dividida", "Uma busca que encontra a sua escrita à mão e o texto digitado, em inglês e espanhol"]),
    ),
    shots_h="Uma olhada por dentro",
    alts=("A biblioteca", "A folha de novo caderno", "Uma página de planner com as configurações da caneta", "Uma forma selecionada com o seu menu"),
    tagline="Suas anotações ficam no seu dispositivo.", contact="Contato", rights="Todos os direitos reservados.",
    fonts="Fonte: Plus Jakarta Sans, licença SIL Open Font.",
    langlabel="Idioma",
)

P = {}
P["en"] = dict(
    title="Privacy policy: BetterNotes", h1="Privacy policy", home="Home",
    updated="Last updated: {d}. App: BetterNotes (Android package <code>app.betternotes.p</code>), version 0.1.2.",
    intro="BetterNotes works on your device. It has no account, no ads, no cloud storage and no sync, and the developer runs no server that the app talks to. This page says exactly what the app stores, what it can access and the one part that may contact Google.",
    h_stay="What stays on your device",
    stay="Your notebooks, PDFs, pictures, audio recordings, fonts, stickers and settings are stored in the app's private storage on your device. The app does not upload them and does not use Android cloud backup (backup is turned off in the app). The developer cannot see them. Uninstalling the app deletes them. Files you export, such as a PDF or a notebook file, are written where you choose with Android's file picker, and from then on they are yours to keep or share.",
    h_perm="Permissions, and what each is for", th=("Permission", "Used for"),
    perms=(
        ("Camera", "Only when you tap Take Photo, Scan or the camera button. The camera app saves the picture to the app's private cache, and it is added to your note."),
        ("Microphone", "Only when you record audio in a note. The recording is saved in your note."),
        ("Photos (read images)", "To show your recent pictures in the Image panel so you can add one. Choosing a picture with Android's photo picker works as well."),
        ("Notifications and exact alarm", "The Pomodoro timer's end-of-phase notice and alarm. They are scheduled on the device only."),
        ("Internet", "Added by Google's ML Kit library, see below. The app's own code makes no web requests."),
    ),
    perm_after="Everything you capture with these permissions stays in your notes on the device.",
    h_ml="Handwriting recognition and Google ML Kit",
    ml1="Handwriting search uses Google's ML Kit Digital Ink Recognition, which runs on the device. The English and Spanish recognition models are included in the app, so nothing needs to be downloaded. Your handwriting and notes are not sent for recognition.",
    ml2='ML Kit is a Google library with its own data practices. According to <a href="https://developers.google.com/ml-kit/android-data-disclosure">Google\'s ML Kit data disclosure</a>, it can collect diagnostics and usage analytics (for this feature, the configured languages) and general data such as device information, app information, device or other identifiers and performance metrics. Google states that it does not transfer this data to third parties and that it is encrypted in transit. The developer does not receive this data and does not control it. Google\'s terms and privacy policy apply to it.',
    ml3="Under Settings &gt; Handwriting there is a Download button that fetches the recognition models from Google if they are missing. This is the only action the app itself offers that uses the internet. None of your notes are sent.",
    h_not="What the app does not do",
    nots=("No account or sign-in.", "No advertising, and no advertising identifier.", "No analytics or crash-reporting service of the developer's own (Google's ML Kit library is covered above).", "No tracking, and no selling or sharing of personal data by the developer.", "No location access, no contacts, no calendar access."),
    h_kids="Children", kids="BetterNotes is not directed at children under 13 and the developer does not knowingly collect data from anyone.",
    h_choice="Your choices", choice="You can deny or withdraw any permission in Android settings. The app keeps working without the camera, microphone, photos and notifications; only the related features are unavailable. To remove all data held by the app, uninstall it or clear its storage in Android settings.",
    h_change="Changes to this policy", change="If the app changes in a way that affects this policy, this page is updated and the date above changes.",
    h_contact="Contact", contact="Privacy questions:",
)
P["es"] = dict(
    title="Política de privacidad: BetterNotes", h1="Política de privacidad", home="Inicio",
    updated="Última actualización: {d}. App: BetterNotes (paquete de Android <code>app.betternotes.p</code>), versión 0.1.2.",
    intro="BetterNotes funciona en tu dispositivo. No tiene cuenta, anuncios, almacenamiento en la nube ni sincronización, y el desarrollador no tiene ningún servidor con el que hable la app. Esta página explica exactamente qué guarda la app, a qué puede acceder y la única parte que puede contactar a Google.",
    h_stay="Lo que se queda en tu dispositivo",
    stay="Tus cuadernos, PDF, imágenes, grabaciones de audio, tipografías, stickers y ajustes se guardan en el almacenamiento privado de la app en tu dispositivo. La app no los sube y no usa la copia de seguridad en la nube de Android (la copia de seguridad está desactivada en la app). El desarrollador no puede verlos. Al desinstalar la app se borran. Los archivos que exportas, como un PDF o un archivo de cuaderno, se guardan donde tú eliges con el selector de archivos de Android, y desde ese momento son tuyos para conservar o compartir.",
    h_perm="Permisos y para qué sirve cada uno", th=("Permiso", "Para qué se usa"),
    perms=(
        ("Cámara", "Solo cuando tocas Tomar foto, Escanear o el botón de cámara. La app de cámara guarda la imagen en la caché privada de la app y se agrega a tu nota."),
        ("Micrófono", "Solo cuando grabas audio en una nota. La grabación se guarda en tu nota."),
        ("Fotos (leer imágenes)", "Para mostrar tus imágenes recientes en el panel de Imagen y que puedas agregar una. Elegir una imagen con el selector de fotos de Android también funciona."),
        ("Notificaciones y alarma exacta", "El aviso y la alarma de fin de fase del temporizador Pomodoro. Se programan solo en el dispositivo."),
        ("Internet", "La agrega la biblioteca ML Kit de Google, ver más abajo. El código propio de la app no hace solicitudes web."),
    ),
    perm_after="Todo lo que captures con estos permisos se queda en tus notas, en el dispositivo.",
    h_ml="Reconocimiento de escritura a mano y Google ML Kit",
    ml1="La búsqueda de escritura a mano usa el reconocimiento de tinta digital (Digital Ink Recognition) de ML Kit de Google, que funciona en el dispositivo. Los modelos de reconocimiento en inglés y español vienen incluidos en la app, así que no hay que descargar nada. Tu escritura a mano y tus notas no se envían para el reconocimiento.",
    ml2='ML Kit es una biblioteca de Google con sus propias prácticas de datos. Según la <a href="https://developers.google.com/ml-kit/android-data-disclosure">divulgación de datos de ML Kit de Google</a>, puede recopilar diagnósticos y analíticas de uso (en esta función, los idiomas configurados) y datos generales como información del dispositivo, información de la app, identificadores de dispositivo u otros y métricas de rendimiento. Google indica que no transfiere estos datos a terceros y que se cifran en tránsito. El desarrollador no recibe estos datos ni los controla. Se aplican los términos y la política de privacidad de Google.',
    ml3="En Ajustes &gt; Escritura a mano hay un botón Descargar que obtiene de Google los modelos de reconocimiento si faltan. Es la única acción que ofrece la propia app que usa internet. No se envía ninguna de tus notas.",
    h_not="Lo que la app no hace",
    nots=("Sin cuenta ni inicio de sesión.", "Sin publicidad y sin identificador de publicidad.", "Sin servicio propio de analíticas ni de informes de fallos del desarrollador (la biblioteca ML Kit de Google se explica arriba).", "Sin rastreo, y sin venta ni intercambio de datos personales por parte del desarrollador.", "Sin acceso a la ubicación, a los contactos ni al calendario."),
    h_kids="Menores", kids="BetterNotes no está dirigida a menores de 13 años y el desarrollador no recopila a sabiendas datos de nadie.",
    h_choice="Tus opciones", choice="Puedes denegar o retirar cualquier permiso en los ajustes de Android. La app sigue funcionando sin la cámara, el micrófono, las fotos y las notificaciones; solo dejan de estar disponibles las funciones relacionadas. Para borrar todos los datos que tiene la app, desinstálala o borra su almacenamiento en los ajustes de Android.",
    h_change="Cambios en esta política", change="Si la app cambia de una forma que afecte a esta política, esta página se actualiza y cambia la fecha de arriba.",
    h_contact="Contacto", contact="Preguntas sobre privacidad:",
)
P["pt"] = dict(
    title="Política de privacidade: BetterNotes", h1="Política de privacidade", home="Início",
    updated="Última atualização: {d}. App: BetterNotes (pacote Android <code>app.betternotes.p</code>), versão 0.1.2.",
    intro="O BetterNotes funciona no seu dispositivo. Não tem conta, anúncios, armazenamento na nuvem nem sincronização, e o desenvolvedor não mantém nenhum servidor com o qual o app se comunique. Esta página diz exatamente o que o app guarda, ao que ele pode ter acesso e a única parte que pode contatar o Google.",
    h_stay="O que fica no seu dispositivo",
    stay="Seus cadernos, PDFs, imagens, gravações de áudio, fontes, stickers e configurações ficam no armazenamento privado do app no seu dispositivo. O app não os envia e não usa o backup na nuvem do Android (o backup está desativado no app). O desenvolvedor não consegue vê-los. Desinstalar o app os apaga. Os arquivos que você exporta, como um PDF ou um arquivo de caderno, são gravados onde você escolher com o seletor de arquivos do Android e, a partir daí, são seus para guardar ou compartilhar.",
    h_perm="Permissões e para que serve cada uma", th=("Permissão", "Para que é usada"),
    perms=(
        ("Câmera", "Somente quando você toca em Tirar foto, Digitalizar ou no botão da câmera. O app da câmera salva a imagem no cache privado do app e ela é adicionada à sua anotação."),
        ("Microfone", "Somente quando você grava áudio em uma anotação. A gravação é salva na sua anotação."),
        ("Fotos (ler imagens)", "Para mostrar suas imagens recentes no painel de Imagem, para que você possa adicionar uma. Escolher uma imagem com o seletor de fotos do Android também funciona."),
        ("Notificações e alarme exato", "O aviso e o alarme de fim de fase do temporizador Pomodoro. Eles são agendados somente no dispositivo."),
        ("Internet", "Adicionada pela biblioteca ML Kit do Google, veja abaixo. O código do próprio app não faz requisições à web."),
    ),
    perm_after="Tudo o que você captura com essas permissões fica nas suas anotações, no dispositivo.",
    h_ml="Reconhecimento de escrita à mão e Google ML Kit",
    ml1="A busca por escrita à mão usa o Digital Ink Recognition do ML Kit do Google, que roda no dispositivo. Os modelos de reconhecimento em inglês e espanhol vêm incluídos no app, então nada precisa ser baixado. Sua escrita à mão e suas anotações não são enviadas para reconhecimento.",
    ml2='O ML Kit é uma biblioteca do Google com suas próprias práticas de dados. Segundo a <a href="https://developers.google.com/ml-kit/android-data-disclosure">divulgação de dados do ML Kit do Google</a>, ele pode coletar diagnósticos e análises de uso (neste recurso, os idiomas configurados) e dados gerais, como informações do dispositivo, informações do app, identificadores de dispositivo ou outros e métricas de desempenho. O Google afirma que não transfere esses dados a terceiros e que eles são criptografados em trânsito. O desenvolvedor não recebe esses dados nem os controla. Valem os termos e a política de privacidade do Google.',
    ml3="Em Configurações &gt; Escrita à mão há um botão Baixar que busca no Google os modelos de reconhecimento, se estiverem faltando. É a única ação oferecida pelo próprio app que usa a internet. Nenhuma das suas anotações é enviada.",
    h_not="O que o app não faz",
    nots=("Sem conta nem login.", "Sem publicidade e sem identificador de publicidade.", "Sem serviço próprio de análises ou de relatórios de falhas do desenvolvedor (a biblioteca ML Kit do Google é explicada acima).", "Sem rastreamento, e sem venda ou compartilhamento de dados pessoais pelo desenvolvedor.", "Sem acesso à localização, aos contatos nem à agenda."),
    h_kids="Crianças", kids="O BetterNotes não é voltado a menores de 13 anos e o desenvolvedor não coleta dados de ninguém de forma consciente.",
    h_choice="Suas escolhas", choice="Você pode negar ou retirar qualquer permissão nas configurações do Android. O app continua funcionando sem a câmera, o microfone, as fotos e as notificações; apenas os recursos relacionados ficam indisponíveis. Para remover todos os dados que o app guarda, desinstale-o ou limpe o armazenamento dele nas configurações do Android.",
    h_change="Mudanças nesta política", change="Se o app mudar de um modo que afete esta política, esta página é atualizada e a data acima muda.",
    h_contact="Contato", contact="Dúvidas sobre privacidade:",
)

TAB_COLORS = ("--draw", "--insert", "--aids", "--pages")
SHOTS = ("library", "new-notebook", "planner", "selection")
e = html.escape

def page_url(lang, other, name):
    """Relative link from page of `lang` to `name` page of `other`."""
    up = "" if lang["prefix"] == "" else "../"
    return f"{up}{other['prefix']}{name}"

def head(lang, title, desc):
    up = "" if lang["prefix"] == "" else "../"
    d = f'<meta name="description" content="{e(desc)}">\n' if desc else ""
    return f"""<!doctype html>
<html lang="{lang['code']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
{d}<meta name="theme-color" content="#0E1514">
<link rel="icon" href="{up}img/favicon.png">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
"""

def header(lang, page):
    up = "" if lang["prefix"] == "" else "../"
    sw = "".join(
        f'<a href="{page_url(lang, o, page)}"{" aria-current=\"true\" class=\"on\"" if o is lang else ""} hreflang="{o["code"]}" lang="{o["code"]}">{o["code"].upper()}</a>'
        for o in L.values())
    n = lang["nav"]
    return f"""<header><div class="wrap">
  <a class="brand" href="index.html"><img src="{up}img/icon.png" alt="" width="36" height="36">BetterNotes</a>
  <nav><a href="index.html#features">{n[0]}</a><a href="index.html#screens">{n[1]}</a><a href="privacy.html">{n[2]}</a>
  <span class="lang" role="group" aria-label="{e(lang['langlabel'])}">{sw}</span></nav>
</div></header>
"""

def footer(lang):
    up = "" if lang["prefix"] == "" else "../"
    return f"""<footer><div class="wrap">
  <span>© 2026 BetterNotes. {lang['rights']}</span>
  <span><a href="privacy.html">{lang['nav'][2]}</a> · <a href="mailto:{EMAIL}">{lang['contact']}: {EMAIL}</a></span>
  <span class="small">{lang['fonts']} <a href="{up}fonts/OFL.txt">OFL</a></span>
</div></footer>
</body>
</html>
"""

def index(lang):
    up = "" if lang["prefix"] == "" else "../"
    tabs_in = "".join(f'<input type="radio" name="tab" id="tab{i}" class="tabin"{" checked" if i == 0 else ""}>' for i in range(4))
    labels = "".join(f'<label for="tab{i}" class="tablabel" style="--c:var({TAB_COLORS[i]})">{e(t[0])}</label>' for i, t in enumerate(lang["tabs"]))
    panels = ""
    for i, (name, title, items) in enumerate(lang["tabs"]):
        lis = "".join(f"<li>{e(x)}</li>" for x in items)
        panels += f'<div class="panel" id="panel{i}" style="--c:var({TAB_COLORS[i]})"><h3>{e(title)}</h3><ul>{lis}</ul></div>'
    # one :checked rule per tab is in style.css (tab0..tab3)
    shots = "".join(f'<img src="{up}img/{s}.webp" alt="{e(a)}" loading="lazy" width="720" height="1080">' for s, a in zip(SHOTS, lang["alts"]))
    p = lang["pills"]
    return head(lang, lang["title"], lang["desc"]) + header(lang, "index.html") + f"""
<main class="wrap">
  <section class="hero">
    <div>
      <ul class="pills"><li>{p[0]}</li><li>{p[1]}</li><li>{p[2]}</li></ul>
      <h1>{e(lang['h1'])}</h1>
      <p class="lead">{e(lang['lead'])}</p>
      <a class="btn" href="{DOWNLOAD_URL}">{lang['download']}</a>
      <a class="btn ghost" href="privacy.html">{lang['policy']}</a>
      <p class="note">{e(lang['note'])}</p>
    </div>
    <img src="{up}img/library.webp" alt="{e(lang['alts'][0])}" width="720" height="1080">
  </section>

  <section id="features">
    <h2>{e(lang['feat_h'])}</h2>
    <div class="tabs">{tabs_in}
      <div class="tabbar" role="tablist">{labels}</div>
      <div class="panels">{panels}</div>
    </div>
  </section>

  <section id="screens">
    <h2>{e(lang['shots_h'])}</h2>
    <div class="shots">{shots}</div>
  </section>
</main>
""" + footer(lang)

def privacy(lang):
    t = P[lang["code"]]
    rows = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td></tr>" for a, b in t["perms"])
    nots = "".join(f"<li>{e(x)}</li>" for x in t["nots"])
    return head(lang, t["title"], "") + header(lang, "privacy.html") + f"""
<main class="wrap"><article>
<h1>{t['h1']}</h1>
<p class="updated">{t['updated'].format(d=UPDATED[lang['code']])}</p>
<p>{t['intro']}</p>
<h2>{t['h_stay']}</h2>
<p>{t['stay']}</p>
<h2>{t['h_perm']}</h2>
<table>
<tr><th>{t['th'][0]}</th><th>{t['th'][1]}</th></tr>
{rows}
</table>
<p>{t['perm_after']}</p>
<h2>{t['h_ml']}</h2>
<p>{t['ml1']}</p>
<p>{t['ml2']}</p>
<p>{t['ml3']}</p>
<h2>{t['h_not']}</h2>
<ul>{nots}</ul>
<h2>{t['h_kids']}</h2>
<p>{t['kids']}</p>
<h2>{t['h_choice']}</h2>
<p>{t['choice']}</p>
<h2>{t['h_change']}</h2>
<p>{t['change']}</p>
<h2>{t['h_contact']}</h2>
<p>{t['contact']} <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</article></main>
""" + footer(lang)

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for lang in L.values():
    d = os.path.join(root, lang["prefix"]); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(index(lang))
    open(os.path.join(d, "privacy.html"), "w", encoding="utf-8").write(privacy(lang))
print("built", ", ".join(L))
