"""Fuente de data/lecciones.json (English Trainer). Edita aquí y ejecuta:

    python scripts/lecciones_en.py          # escribe data/lecciones.json y valida el grafo y las líneas

Cada lección es una estación del plano: "x"/"y" en la cuadrícula del plano, "etiqueta" (n, s, e, o, ne, no, se,
so) dónde va su nombre, "linea" la línea principal y "lineas" todas las que pasan por ella (más de una =
estación de correspondencia). Cada requisito es un tramo de vía, y origen y destino tienen que compartir una
línea (es el color del tramo). Formato de los ejercicios en assets/leccion.js.
"""
import json
from pathlib import Path

LINEAS = {
    'G': {'nombre': 'Línea 1 · Gramática', 'color': '#d7262b'},
    'V': {'nombre': 'Línea 2 · Vocabulario', 'color': '#1366c2'},
    'C': {'nombre': 'Línea 3 · Conversación', 'color': '#16934a'},
}
L = []

L.append(dict(
    id='hello', lugar='Hello Square', x=1, y=3, etiqueta='s', linea='G', lineas=['G', 'V'], requiere=[],
    titulo='Hello! Saludar y presentarte',
    resumen='La estación de salida: saluda, preséntate y despídete. Desde aquí salen la línea de Gramática y la de Vocabulario.',
    objetivos=['Saludar según la hora y el contexto.', 'Decir tu nombre y de dónde eres.', 'Despedirte.'],
    vocabulario=[
        dict(t='Hello / Hi', es='Hola', nota='«Hi» es más informal.'), dict(t='Good morning', es='Buenos días'), dict(t='Good afternoon', es='Buenas tardes'),
        dict(t='Good evening', es='Buenas tardes / noches (al llegar)'), dict(t='Good night', es='Buenas noches (al irse o a dormir)'),
        dict(t='Goodbye / Bye', es='Adiós'), dict(t='See you later', es='Hasta luego'), dict(t='Nice to meet you', es='Encantado de conocerte'),
        dict(t='Thank you / Thanks', es='Gracias'), dict(t="You're welcome", es='De nada'), dict(t='Please', es='Por favor'), dict(t='Sorry / Excuse me', es='Perdón / Disculpe'),
    ],
    explicacion=[
        dict(titulo='Presentarse', html='<p><strong lang="en">My name is Ana</strong> o <strong lang="en">I\'m Ana</strong>. Para preguntar: <span lang="en">What\'s your name?</span> El origen: <span lang="en">I\'m from Spain</span>, <span lang="en">Where are you from?</span></p>'),
        dict(titulo='Good night no es un saludo', html='<p>Al llegar por la noche se dice <span lang="en">Good evening</span>. <span lang="en">Good night</span> es para despedirse o irse a dormir.</p>'),
        dict(titulo='Sorry o Excuse me', html='<p><span lang="en">Excuse me</span> sirve para llamar la atención o pasar («disculpe»); <span lang="en">Sorry</span> para pedir perdón por algo que ya ha pasado.</p>'),
    ],
    frases=[dict(t='Hi, my name is Laura. What\'s your name?', es='Hola, me llamo Laura. ¿Cómo te llamas?'), dict(t="I'm from Mexico. And you?", es='Soy de México. ¿Y tú?'),
            dict(t='Nice to meet you!', es='¡Encantado de conocerte!'), dict(t='See you tomorrow!', es='¡Hasta mañana!')],
    cultura=dict(titulo='En el andén', html='<p>En Reino Unido oirás mucho <span lang="en">«Cheers!»</span> como «gracias» informal, y <span lang="en">«You all right?»</span> como saludo, que no espera una respuesta larga: basta con <span lang="en">«Yeah, you?»</span>.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='Llegas a una cena a las 9 de la noche. ¿Qué dices?', opciones=['Good night!', 'Good evening!', 'Good morning!', 'Goodbye!'], correcta=1, explicacion='Al llegar: good evening. Good night es para despedirse.'),
        dict(tipo='escribe', pregunta='Escribe en inglés: «Me llamo Pablo».', respuestas=['My name is Pablo', "I'm Pablo", 'I am Pablo'], explicacion='My name is… o I\'m…'),
        dict(tipo='elige', pregunta='Te dan las gracias. Respondes…', opciones=['Please.', "You're welcome.", 'Sorry.', 'Excuse me.'], correcta=1),
        dict(tipo='escucha', texto='Nice to meet you.', opciones=['Encantado de conocerte.', 'Hasta luego.', 'Me alegro de verte otra vez.', 'Buenas noches.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «¿De dónde eres?»', palabras=['Where', 'are', 'you', 'from?'], explicacion='La preposición «from» va al final.'),
        dict(tipo='elige', pregunta='Quieres pasar entre la gente en el metro. Dices…', opciones=['Sorry!', 'Excuse me.', 'Thank you.', 'Hello.'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe «Soy de España».', respuestas=["I'm from Spain", 'I am from Spain'], explicacion='be + from + país.'),
        dict(tipo='elige', pregunta='¿Cuál es más informal?', opciones=['Good afternoon', 'Hi', 'Good evening', 'How do you do?'], correcta=1),
    ],
))

L.append(dict(
    id='to-be', lugar='Be Street', x=3, y=1, etiqueta='n', linea='G', lineas=['G'], requiere=['hello'],
    titulo='El verbo to be: ser y estar',
    resumen='Primera parada de la línea de Gramática: am, is, are, en afirmativa, negativa y pregunta.',
    objetivos=['Conjugar to be en presente.', 'Usar las contracciones.', 'Hacer preguntas y negar.'],
    vocabulario=[
        dict(t='I am', es='yo soy / estoy', nota='Contracción: I\'m.'), dict(t='you are', es='tú eres / usted es / vosotros sois', nota="you're"),
        dict(t='he is / she is / it is', es='él / ella / ello es', nota="he's, she's, it's"), dict(t='we are', es='nosotros somos', nota="we're"),
        dict(t='they are', es='ellos son', nota="they're"), dict(t='tired', es='cansado'), dict(t='happy', es='contento'), dict(t='busy', es='ocupado'),
        dict(t='married', es='casado'), dict(t='hungry', es='con hambre', nota='En inglés el hambre «se es»: I\'m hungry.'),
    ],
    explicacion=[
        dict(titulo='Un verbo para ser y estar', html='<p><span lang="en">I\'m Spanish</span> (soy español), <span lang="en">I\'m tired</span> (estoy cansado). Y cosas que en español se «tienen» van con <em>be</em>: <span lang="en">I\'m 30</span> (tengo 30 años), <span lang="en">I\'m hungry / cold</span> (tengo hambre / frío).</p>'),
        dict(titulo='Negar y preguntar', html='<p>Negativa con <strong>not</strong>: <span lang="en">I\'m not tired, she isn\'t here, they aren\'t ready</span>. Pregunta invirtiendo: <span lang="en">Are you OK? Is he your brother?</span> Respuestas cortas: <span lang="en">Yes, I am. / No, he isn\'t.</span></p>'),
        dict(titulo='El sujeto siempre se dice', html='<p>En inglés no se puede omitir el sujeto: «es tarde» es <span lang="en">It\'s late</span>, nunca «is late».</p>'),
    ],
    frases=[dict(t="I'm 25 years old.", es='Tengo 25 años.'), dict(t="It's cold today.", es='Hoy hace frío.'), dict(t='Are you ready?', es='¿Estás listo?')],
    ejercicios=[
        dict(tipo='elige', pregunta='They ___ my friends.', opciones=['is', 'am', 'are', 'be'], correcta=2),
        dict(tipo='elige', pregunta='«Tengo 30 años» en inglés:', opciones=['I have 30 years.', "I'm 30.", 'I have 30.', 'I am 30 years.'], correcta=1, explicacion='La edad va con be: I\'m 30 (years old).'),
        dict(tipo='escribe', pregunta='Escribe en inglés: «Hace frío».', respuestas=["It's cold", 'It is cold'], explicacion='Siempre con sujeto: It is cold.'),
        dict(tipo='elige', pregunta='She ___ at home. (negativa)', opciones=["isn't", "aren't", "don't", "not is"], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «¿Es tu hermano?»', palabras=['Is', 'he', 'your', 'brother?'], explicacion='Pregunta: verbo delante del sujeto.'),
        dict(tipo='escucha', texto="I'm not hungry, thanks.", opciones=['No tengo hambre, gracias.', 'No estoy cansado, gracias.', 'Tengo mucha hambre.', 'No estoy enfadado.'], correcta=0),
        dict(tipo='escribe', pregunta='Respuesta corta: «Are you tired?» — «Sí» (lo estoy).', respuestas=['Yes, I am', 'Yes I am'], explicacion="La respuesta corta afirmativa no se contrae: Yes, I am."),
        dict(tipo='elige', pregunta='___ we late?', opciones=['Is', 'Am', 'Are', 'Be'], correcta=2),
    ],
))

L.append(dict(
    id='numbers', lugar='Number Lane', x=3, y=5, etiqueta='s', linea='V', lineas=['V'], requiere=['hello'],
    titulo='Números, fechas y la hora',
    resumen='Primera parada de la línea de Vocabulario: cuenta, di la hora y la fecha.',
    objetivos=['Contar hasta 100 y más.', 'Decir la hora.', 'Decir fechas y días de la semana.'],
    vocabulario=[
        dict(t='thirteen / thirty', es='trece / treinta', nota='-teen se acentúa al final; -ty, al principio.'), dict(t='a hundred', es='cien'),
        dict(t='What time is it?', es='¿Qué hora es?'), dict(t="It's half past seven.", es='Son las siete y media.'), dict(t="It's quarter to nine.", es='Son las nueve menos cuarto.'),
        dict(t='Monday, Tuesday, Wednesday', es='lunes, martes, miércoles', nota='Los días van con mayúscula.'), dict(t='Thursday, Friday', es='jueves, viernes'),
        dict(t='Saturday, Sunday', es='sábado, domingo'), dict(t='the first of May', es='el uno de mayo'), dict(t='today, tomorrow, yesterday', es='hoy, mañana, ayer'),
    ],
    explicacion=[
        dict(titulo='La hora', html='<p><span lang="en">It\'s five o\'clock</span> (en punto), <span lang="en">ten past five</span> (y diez), <span lang="en">half past five</span> (y media), <span lang="en">quarter to six</span> (menos cuarto). También se dice tal cual: <span lang="en">five thirty</span>.</p>'),
        dict(titulo='Preposiciones de tiempo', html='<p><strong>at</strong> + hora (<span lang="en">at 8</span>), <strong>on</strong> + día o fecha (<span lang="en">on Monday, on 1 May</span>), <strong>in</strong> + mes, año o parte del día (<span lang="en">in July, in 2027, in the morning</span>).</p>'),
    ],
    frases=[dict(t='The train leaves at ten fifteen.', es='El tren sale a las diez y cuarto.'), dict(t='My birthday is on the third of June.', es='Mi cumpleaños es el tres de junio.'),
            dict(t='See you on Friday!', es='¡Nos vemos el viernes!')],
    ejercicios=[
        dict(tipo='escucha', texto='It is half past seven.', opciones=['Son las siete y media.', 'Son las seis y media.', 'Son las siete y cuarto.', 'Son las ocho menos cuarto.'], correcta=0),
        dict(tipo='elige', pregunta='Nos vemos ___ Monday.', opciones=['in', 'at', 'on', 'by'], correcta=2, explicacion='on + día.'),
        dict(tipo='elige', pregunta='The film starts ___ 9 pm.', opciones=['on', 'at', 'in', 'to'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe en letras: 40.', respuestas=['forty'], explicacion='Ojo: forty, sin u (aunque four lleva u).'),
        dict(tipo='elige', pregunta='¿Cuál es «miércoles»?', opciones=['Thursday', 'Wednesday', 'Tuesday', 'Weekend'], correcta=1),
        dict(tipo='escucha', texto='thirteen', opciones=['13', '30', '3', '33'], correcta=0, explicacion='thirTEEN, con acento al final.'),
        dict(tipo='ordena', pregunta='Ordena: «¿Qué hora es?»', palabras=['What', 'time', 'is', 'it?']),
        dict(tipo='elige', pregunta='___ July', opciones=['on', 'at', 'in', 'by'], correcta=2, explicacion='in + mes.'),
    ],
))

L.append(dict(
    id='present-simple', lugar='Simple Park', x=5, y=1, etiqueta='n', linea='G', lineas=['G', 'C'], requiere=['to-be'],
    titulo='Present simple: rutinas y hechos',
    resumen='Correspondencia con la línea de Conversación: el presente para lo habitual, con su famosa -s.',
    objetivos=['Formar el present simple.', 'Añadir -s en tercera persona.', 'Negar y preguntar con do / does.'],
    vocabulario=[
        dict(t='work', es='trabajar'), dict(t='live', es='vivir'), dict(t='get up', es='levantarse'), dict(t='go', es='ir', nota='he goes'),
        dict(t='have', es='tener / tomar', nota='he has'), dict(t='watch', es='ver (la tele, una serie)', nota='she watches'), dict(t='always', es='siempre'),
        dict(t='usually', es='normalmente'), dict(t='sometimes', es='a veces'), dict(t='never', es='nunca'),
    ],
    explicacion=[
        dict(titulo='La -s de la tercera persona', html='<p><span lang="en">I work, you work, <strong>he works</strong>, she work<strong>s</strong>, we work, they work</span>. Terminaciones: -es tras s, sh, ch, x, o (<span lang="en">goes, watches</span>); consonante + y → -ies (<span lang="en">studies</span>). Irregular: <span lang="en">have → has</span>.</p>'),
        dict(titulo='Do y does', html='<p>Negativa: <span lang="en">I don\'t like coffee, she doesn\'t work here</span> (con <em>does</em> el verbo pierde la -s). Pregunta: <span lang="en">Do you live here? Does he speak Spanish?</span></p>'),
        dict(titulo='Adverbios de frecuencia', html='<p>Van delante del verbo principal pero detrás de <em>be</em>: <span lang="en">I usually walk</span>, <span lang="en">She is always late</span>.</p>'),
    ],
    frases=[dict(t='I get up at seven every day.', es='Me levanto a las siete todos los días.'), dict(t="She doesn't eat meat.", es='Ella no come carne.'),
            dict(t='Where do you work?', es='¿Dónde trabajas?')],
    ejercicios=[
        dict(tipo='elige', pregunta='My brother ___ in London.', opciones=['live', 'lives', 'living', 'is live'], correcta=1),
        dict(tipo='elige', pregunta='___ she speak French?', opciones=['Do', 'Does', 'Is', 'Are'], correcta=1),
        dict(tipo='escribe', pregunta='Tercera persona de «watch»: «He ___ TV».', respuestas=['watches'], explicacion='ch → -es: watches.'),
        dict(tipo='elige', pregunta='She ___ coffee. (negativa)', opciones=["don't like", "doesn't like", "doesn't likes", 'not like'], correcta=1, explicacion='Con does, el verbo sin -s.'),
        dict(tipo='ordena', pregunta='Ordena: «Normalmente voy en bici al trabajo».', palabras=['I', 'usually', 'go', 'to', 'work', 'by', 'bike.']),
        dict(tipo='escucha', texto='Where do you work?', opciones=['¿Dónde trabajas?', '¿Dónde vives?', '¿Cuándo trabajas?', '¿Trabajas aquí?'], correcta=0),
        dict(tipo='escribe', pregunta='Escribe «Ella siempre llega tarde» (be late).', respuestas=['She is always late', "She's always late"], explicacion='El adverbio va detrás de be.'),
        dict(tipo='elige', pregunta='He ___ two children.', opciones=['have', 'has', 'haves', 'is having'], correcta=1),
    ],
))

L.append(dict(
    id='family', lugar='Family Road', x=5, y=5, etiqueta='s', linea='V', lineas=['V'], requiere=['numbers'],
    titulo='La familia y los posesivos',
    resumen='Habla de tu familia con my, your, his, her… y el genitivo sajón.',
    objetivos=['Nombrar a la familia.', 'Usar los adjetivos posesivos.', "Usar 's para indicar posesión."],
    vocabulario=[
        dict(t='mother / father', es='madre / padre'), dict(t='parents', es='padres', nota='No confundir con «relatives», parientes.'),
        dict(t='brother / sister', es='hermano / hermana'), dict(t='son / daughter', es='hijo / hija'), dict(t='husband / wife', es='marido / mujer'),
        dict(t='grandparents', es='abuelos'), dict(t='uncle / aunt', es='tío / tía'), dict(t='cousin', es='primo / prima'), dict(t='children', es='hijos / niños', nota='Plural irregular de child.'),
    ],
    explicacion=[
        dict(titulo='Posesivos', html='<p><span lang="en">my, your, his (de él), her (de ella), its, our, their</span>. No cambian con el plural: <span lang="en">my brothers</span>. Ojo: «su» se traduce según quién posee: <span lang="en">his car</span> (el coche de él), <span lang="en">her car</span> (el de ella).</p>'),
        dict(titulo="El genitivo 's", html='<p><span lang="en">Ana\'s brother</span> = el hermano de Ana. En plural acabado en -s, solo apóstrofo: <span lang="en">my parents\' house</span>.</p>'),
    ],
    frases=[dict(t='This is my sister, Emma.', es='Esta es mi hermana, Emma.'), dict(t="My parents' house is in Toledo.", es='La casa de mis padres está en Toledo.'),
            dict(t='Have you got any brothers or sisters?', es='¿Tienes hermanos?')],
    ejercicios=[
        dict(tipo='elige', pregunta='Laura loves ___ dog. (de ella)', opciones=['his', 'her', 'their', 'its'], correcta=1),
        dict(tipo='elige', pregunta='«Mis padres» es…', opciones=['my relatives', 'my parents', 'my fathers', 'my parent'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe «el coche de Pedro».', respuestas=["Pedro's car"], explicacion="Genitivo sajón: Pedro's car."),
        dict(tipo='elige', pregunta='El plural de «child» es…', opciones=['childs', 'children', 'childrens', 'childes'], correcta=1),
        dict(tipo='escucha', texto='This is my cousin, Tom.', opciones=['Este es mi primo, Tom.', 'Este es mi tío, Tom.', 'Este es mi hijo, Tom.', 'Este es mi amigo Tom.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Su marido es médico» (de ella).', palabras=['Her', 'husband', 'is', 'a', 'doctor.'], explicacion='Profesiones con a/an.'),
        dict(tipo='elige', pregunta='Mark and Sue live with ___ grandparents.', opciones=['his', 'her', 'their', 'our'], correcta=2),
        dict(tipo='escribe', pregunta='Escribe «hija» en inglés.', respuestas=['daughter'], explicacion='daughter, con «gh» muda.'),
    ],
))

L.append(dict(
    id='small-talk', lugar='Small Talk Corner', x=6, y=3, etiqueta='so', linea='C', lineas=['C'], requiere=['present-simple'],
    titulo='Small talk: hablar de ti',
    resumen='Primera parada de la línea de Conversación: conversaciones cortas sobre trabajo, aficiones y el tiempo.',
    objetivos=['Mantener una conversación corta.', 'Hablar de gustos con like + -ing.', 'Hablar del tiempo.'],
    vocabulario=[
        dict(t='What do you do?', es='¿A qué te dedicas?', nota='No pregunta qué estás haciendo.'), dict(t="I'm a teacher.", es='Soy profesor.'),
        dict(t='I like reading.', es='Me gusta leer.'), dict(t='free time', es='tiempo libre'), dict(t="It's sunny / rainy.", es='Hace sol / llueve.'),
        dict(t='Really?', es='¿De verdad?'), dict(t='Me too.', es='Yo también.'), dict(t='Me neither.', es='Yo tampoco.'), dict(t='How about you?', es='¿Y tú?'),
    ],
    explicacion=[
        dict(titulo='Like + -ing', html='<p>Para gustos generales: <span lang="en">I like swimming, she loves cooking, I don\'t mind waiting, I hate getting up early</span>.</p>'),
        dict(titulo='Mantener la conversación', html='<p>En inglés se espera que devuelvas la pregunta: <span lang="en">How about you?</span> / <span lang="en">And you?</span> Y que reacciones: <span lang="en">Really? That\'s interesting! Me too!</span></p>'),
    ],
    frases=[dict(t='What do you do in your free time?', es='¿Qué haces en tu tiempo libre?'), dict(t='Lovely weather today, isn\'t it?', es='Hace muy buen día, ¿verdad?'),
            dict(t="I don't like football. — Me neither.", es='No me gusta el fútbol. — A mí tampoco.')],
    cultura=dict(titulo='El tiempo, tema estrella', html='<p>En Reino Unido hablar del tiempo es la forma más habitual de romper el hielo: en la parada del autobús o en la cola, un <span lang="en">«Cold today, isn\'t it?»</span> abre cualquier conversación.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='Te preguntan «What do you do?». ¿Qué responden normalmente?', opciones=["I'm reading a book.", "I'm a nurse.", 'I do nothing now.', "I'm fine, thanks."], correcta=1, explicacion='Pregunta por tu profesión.'),
        dict(tipo='elige', pregunta='«I love music» — «A mí también»:', opciones=['Me neither.', 'Me too.', 'Me also.', 'I too.'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe «Me gusta cocinar».', respuestas=['I like cooking', 'I like to cook'], explicacion='like + -ing (o like to + verbo).'),
        dict(tipo='escucha', texto="It's raining again!", opciones=['¡Está lloviendo otra vez!', '¡Vuelve a hacer sol!', '¡Otra vez tarde!', '¡Hace viento otra vez!'], correcta=0),
        dict(tipo='elige', pregunta='«I don\'t eat meat» — «Yo tampoco»:', opciones=['Me too.', 'Me neither.', 'Me either not.', 'Also me.'], correcta=1),
        dict(tipo='ordena', pregunta='Ordena: «¿Qué haces en tu tiempo libre?»', palabras=['What', 'do', 'you', 'do', 'in', 'your', 'free', 'time?']),
        dict(tipo='escribe', pregunta='Devuelve la pregunta: «¿Y tú?» (dos palabras: How…)', respuestas=['How about you?', 'How about you', 'What about you?', 'What about you'], explicacion='How about you? / What about you?'),
        dict(tipo='elige', pregunta='«It\'s sunny» significa…', opciones=['Hace sol', 'Hace frío', 'Está nublado', 'Es domingo'], correcta=0),
    ],
))

L.append(dict(
    id='food', lugar='Food Market', x=7, y=5, etiqueta='s', linea='V', lineas=['V', 'C'], requiere=['family'],
    titulo='Comida y bebida',
    resumen='Correspondencia con la línea de Conversación: el vocabulario de la comida y los contables e incontables.',
    objetivos=['Nombrar comida y bebida.', 'Distinguir contables e incontables.', 'Usar some, any y how much / how many.'],
    vocabulario=[
        dict(t='bread', es='pan', nota='Incontable: some bread, no «a bread».'), dict(t='water', es='agua'), dict(t='an apple', es='una manzana'),
        dict(t='chicken', es='pollo'), dict(t='fish', es='pescado / pez'), dict(t='vegetables', es='verduras'), dict(t='cheese', es='queso'),
        dict(t='a bottle of wine', es='una botella de vino'), dict(t='breakfast / lunch / dinner', es='desayuno / comida / cena'), dict(t='sugar', es='azúcar'),
    ],
    explicacion=[
        dict(titulo='Contables e incontables', html='<p>Contables: <span lang="en">an apple, two apples</span>. Incontables (sin plural ni <em>a</em>): <span lang="en">bread, water, rice, money, information</span>. Para contarlos: <span lang="en">a loaf of bread, a glass of water</span>.</p>'),
        dict(titulo='Some, any, how much, how many', html='<p><span lang="en">some</span> en afirmativas, <span lang="en">any</span> en negativas y preguntas: <span lang="en">There\'s some milk. Is there any sugar? We haven\'t got any eggs.</span> <span lang="en">How many apples?</span> (contables) / <span lang="en">How much water?</span> (incontables).</p>'),
    ],
    frases=[dict(t='Is there any milk in the fridge?', es='¿Hay leche en la nevera?'), dict(t='How much is it?', es='¿Cuánto es?'),
            dict(t="I'd like a glass of water, please.", es='Querría un vaso de agua, por favor.')],
    ejercicios=[
        dict(tipo='elige', pregunta='Is there ___ sugar?', opciones=['some', 'any', 'a', 'many'], correcta=1, explicacion='Preguntas con any.'),
        dict(tipo='elige', pregunta='How ___ apples do you want?', opciones=['much', 'many', 'any', 'lot'], correcta=1),
        dict(tipo='elige', pregunta='¿Qué frase es correcta?', opciones=['I want a bread.', 'I want some bread.', 'I want breads.', 'I want any bread.'], correcta=1, explicacion='bread es incontable.'),
        dict(tipo='escribe', pregunta='Escribe «una botella de agua».', respuestas=['a bottle of water'], explicacion='a bottle of + incontable.'),
        dict(tipo='escucha', texto='We need some vegetables and cheese.', opciones=['Necesitamos verduras y queso.', 'Necesitamos fruta y pan.', 'No tenemos verduras ni queso.', 'Queremos pescado y queso.'], correcta=0),
        dict(tipo='elige', pregunta='«La cena» es…', opciones=['lunch', 'dinner', 'breakfast', 'snack'], correcta=1),
        dict(tipo='ordena', pregunta='Ordena: «No tenemos huevos».', palabras=['We', "haven't", 'got', 'any', 'eggs.']),
        dict(tipo='elige', pregunta='How ___ money have you got?', opciones=['many', 'much', 'some', 'lots'], correcta=1, explicacion='money es incontable.'),
    ],
))

L.append(dict(
    id='present-continuous', lugar='Continuous Bridge', x=7, y=1, etiqueta='n', linea='G', lineas=['G'], requiere=['present-simple'],
    titulo='Present continuous: lo que pasa ahora',
    resumen='Be + -ing para lo que está pasando ahora y los planes cercanos, frente al present simple.',
    objetivos=['Formar el present continuous.', 'Elegir entre simple y continuous.', 'Hablar de planes con el continuous.'],
    vocabulario=[
        dict(t="I'm working", es='estoy trabajando'), dict(t="She's cooking", es='está cocinando'), dict(t="They're waiting", es='están esperando'),
        dict(t='right now', es='ahora mismo'), dict(t='at the moment', es='en este momento'), dict(t='this week', es='esta semana'),
        dict(t='running', es='corriendo', nota='Se dobla la consonante: run → running.'), dict(t='making', es='haciendo', nota='Se pierde la -e: make → making.'),
    ],
    explicacion=[
        dict(titulo='Forma', html='<p><em>be</em> + verbo-<em>ing</em>: <span lang="en">I\'m reading, he isn\'t listening, are you coming?</span></p>'),
        dict(titulo='¿Simple o continuous?', html='<p>Simple para lo habitual (<span lang="en">I work in a bank</span>); continuous para lo que pasa ahora o es temporal (<span lang="en">I\'m working from home this week</span>). Verbos de estado (like, know, want, need) casi nunca van en continuous: <span lang="en">I want a coffee</span>, no «I\'m wanting».</p>'),
        dict(titulo='Planes', html='<p>Con fecha u hora acordada: <span lang="en">I\'m meeting Ana tomorrow</span> (he quedado con Ana mañana).</p>'),
    ],
    frases=[dict(t="What are you doing?", es='¿Qué estás haciendo?'), dict(t="I'm waiting for the bus.", es='Estoy esperando el autobús.'),
            dict(t="We're having dinner with my parents on Sunday.", es='Cenamos con mis padres el domingo.')],
    ejercicios=[
        dict(tipo='elige', pregunta='Listen! The baby ___.', opciones=['cries', 'is crying', 'cry', 'crying'], correcta=1),
        dict(tipo='elige', pregunta='I ___ in a bank. (trabajo habitual)', opciones=["'m working", 'work', 'working', 'am work'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe la forma -ing de «swim».', respuestas=['swimming'], explicacion='Consonante doblada: swimming.'),
        dict(tipo='elige', pregunta='¿Cuál es correcta?', opciones=["I'm knowing the answer.", 'I know the answer.', 'I knowing the answer.', 'I am know the answer.'], correcta=1, explicacion='know es un verbo de estado.'),
        dict(tipo='escucha', texto="I'm meeting my friends tomorrow.", opciones=['He quedado con mis amigos mañana.', 'Conocí a mis amigos ayer.', 'Veo a mis amigos todos los días.', 'Estoy con mis amigos ahora.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «¿Qué estás haciendo?»', palabras=['What', 'are', 'you', 'doing?']),
        dict(tipo='escribe', pregunta='Escribe «Estoy esperando el autobús».', respuestas=["I'm waiting for the bus", 'I am waiting for the bus'], explicacion='wait for: esperar a / esperar algo.'),
        dict(tipo='elige', pregunta='She ___ TV at the moment.', opciones=["isn't watching", "doesn't watch", "not watching", "isn't watch"], correcta=0),
    ],
))

L.append(dict(
    id='restaurant', lugar='Restaurant Row', x=8, y=3, etiqueta='ne', linea='C', lineas=['C'], requiere=['small-talk', 'food'],
    titulo='En el restaurante',
    resumen='Junta la conversación y la comida: reserva, pide y paga con cortesía.',
    objetivos=['Pedir con «I\'d like» y «Can I have…?».', 'Entender al camarero.', 'Pedir la cuenta.'],
    vocabulario=[
        dict(t='a table for two', es='una mesa para dos'), dict(t='the menu', es='la carta'), dict(t='Are you ready to order?', es='¿Listos para pedir?'),
        dict(t="I'd like…", es='Querría…'), dict(t='Can I have…?', es='¿Me pone…?'), dict(t='starter / main course / dessert', es='entrante / principal / postre'),
        dict(t='the bill', es='la cuenta', nota='En EE. UU.: the check.'), dict(t='tip', es='propina'), dict(t='still / sparkling water', es='agua sin / con gas'),
    ],
    explicacion=[
        dict(titulo='Pedir con cortesía', html='<p>En inglés «quiero» suena brusco. Usa <span lang="en">I\'d like the soup, please</span> o <span lang="en">Can I have the soup, please?</span> Y nunca olvides el <span lang="en">please</span>.</p>'),
        dict(titulo='Preguntas del camarero', html='<p><span lang="en">Anything to drink? — How would you like your steak? (rare, medium, well done) — Is everything OK? — Anything else?</span></p>'),
    ],
    frases=[dict(t="Could we have the bill, please?", es='¿Nos trae la cuenta, por favor?'), dict(t="I'll have the fish, please.", es='Tomaré el pescado, por favor.'),
            dict(t="We've got a reservation for eight o'clock.", es='Tenemos una reserva a las ocho.')],
    cultura=dict(titulo='La propina', html='<p>En Estados Unidos la propina es casi obligatoria (entre el 15 y el 20 %). En Reino Unido a veces viene incluida como <span lang="en">«service charge»</span>: mira la cuenta antes de dejar más.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='¿Cuál es la forma más educada de pedir?', opciones=['I want chicken.', "I'd like the chicken, please.", 'Give me chicken.', 'Chicken!'], correcta=1),
        dict(tipo='escucha', texto='Are you ready to order?', opciones=['¿Están listos para pedir?', '¿Quieren postre?', '¿Tienen reserva?', '¿Les traigo la cuenta?'], correcta=0),
        dict(tipo='escribe', pregunta='Pide la cuenta: «La cuenta, por favor».', respuestas=['The bill, please', 'The bill please', 'The check, please', 'Could we have the bill, please?', 'Can we have the bill, please?'], explicacion='the bill (UK) / the check (US).'),
        dict(tipo='elige', pregunta='«Sparkling water» es…', opciones=['agua del grifo', 'agua con gas', 'agua sin gas', 'agua fría'], correcta=1),
        dict(tipo='ordena', pregunta='Ordena: «Una mesa para dos, por favor».', palabras=['A', 'table', 'for', 'two,', 'please.']),
        dict(tipo='elige', pregunta='El camarero pregunta «Anything else?». Significa…', opciones=['¿Algo más?', '¿Está todo bien?', '¿Otra cosa diferente?', '¿Algo para beber?'], correcta=0),
        dict(tipo='elige', pregunta='«Main course» es…', opciones=['el entrante', 'el plato principal', 'el postre', 'el curso de cocina'], correcta=1),
        dict(tipo='escribe', pregunta='Escribe «Tomaré el pescado» (I\'ll…).', respuestas=["I'll have the fish", 'I will have the fish'], explicacion="I'll have… es muy habitual al pedir."),
    ],
))

L.append(dict(
    id='past-simple', lugar='Past Hill', x=9, y=1, etiqueta='n', linea='G', lineas=['G'], requiere=['present-continuous'],
    titulo='Past simple: contar el pasado',
    resumen='Verbos regulares con -ed, los irregulares más usados y did para negar y preguntar.',
    objetivos=['Formar el past simple regular e irregular.', 'Negar y preguntar con did.', 'Usar was / were.'],
    vocabulario=[
        dict(t='worked', es='trabajé, trabajó…'), dict(t='went', es='fui, fue… (go)'), dict(t='had', es='tuve, tomé… (have)'), dict(t='saw', es='vi (see)'),
        dict(t='made', es='hice (make)'), dict(t='bought', es='compré (buy)'), dict(t='was / were', es='era, estaba / eran, estaban'),
        dict(t='last night', es='anoche'), dict(t='yesterday', es='ayer'), dict(t='two days ago', es='hace dos días'),
    ],
    explicacion=[
        dict(titulo='Regulares e irregulares', html='<p>Regulares: <span lang="en">-ed</span> (<span lang="en">played, lived, studied, stopped</span>). Los irregulares hay que aprenderlos: <span lang="en">go → went, see → saw, eat → ate, take → took</span>. La misma forma vale para todas las personas.</p>'),
        dict(titulo='Did', html='<p>Negativa y pregunta con <em>did</em> + verbo en infinitivo: <span lang="en">I didn\'t go, Did you see it?</span> (nunca «did you saw»). <em>Be</em> va sin did: <span lang="en">Was it good? We weren\'t there.</span></p>'),
        dict(titulo='«Hace»', html='<p>«Hace dos años» = <span lang="en">two years ago</span>, al final.</p>'),
    ],
    frases=[dict(t='I went to London last summer.', es='Fui a Londres el verano pasado.'), dict(t='Did you have a good weekend?', es='¿Pasaste un buen fin de semana?'),
            dict(t="We didn't see the film.", es='No vimos la película.')],
    ejercicios=[
        dict(tipo='elige', pregunta='Yesterday I ___ to the beach.', opciones=['go', 'went', 'goed', 'gone'], correcta=1),
        dict(tipo='elige', pregunta='___ you see the match?', opciones=['Do', 'Did', 'Were', 'Was'], correcta=1),
        dict(tipo='elige', pregunta='¿Cuál es correcta?', opciones=['Did you saw it?', 'Did you see it?', 'Did you seen it?', 'You did see it?'], correcta=1, explicacion='did + infinitivo.'),
        dict(tipo='escribe', pregunta='Pasado de «buy»:', respuestas=['bought'], explicacion='buy → bought.'),
        dict(tipo='escucha', texto='We were at home last night.', opciones=['Anoche estábamos en casa.', 'Esta noche estaremos en casa.', 'Anoche salimos de casa.', 'Ayer fuimos a casa de unos amigos.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «No fui a trabajar ayer».', palabras=['I', "didn't", 'go', 'to', 'work', 'yesterday.']),
        dict(tipo='escribe', pregunta='Escribe «hace tres días».', respuestas=['three days ago'], explicacion='ago va al final.'),
        dict(tipo='elige', pregunta='The film ___ very good.', opciones=['were', 'was', 'did', 'is been'], correcta=1),
    ],
))

L.append(dict(
    id='travel', lugar='Travel Terminal', x=9, y=5, etiqueta='s', linea='V', lineas=['V'], requiere=['food'],
    titulo='Viajes y transporte',
    resumen='Billetes, andenes, equipaje y hoteles: el vocabulario para moverte por un país angloparlante.',
    objetivos=['Comprar billetes.', 'Entender anuncios de estaciones y aeropuertos.', 'Hacer el check-in en un hotel.'],
    vocabulario=[
        dict(t='a single / return ticket', es='un billete de ida / de ida y vuelta', nota='En EE. UU.: one-way / round-trip.'), dict(t='platform', es='andén'),
        dict(t='delayed', es='retrasado'), dict(t='cancelled', es='cancelado'), dict(t='luggage', es='equipaje', nota='Incontable.'), dict(t='boarding pass', es='tarjeta de embarque'),
        dict(t='gate', es='puerta de embarque'), dict(t='to check in', es='registrarse, facturar'), dict(t='the underground / the tube', es='el metro (Londres)', nota='En EE. UU.: the subway.'),
    ],
    explicacion=[
        dict(titulo='Por, en y a', html='<p>Medio de transporte con <strong>by</strong>: <span lang="en">by train, by bus, by plane</span> (pero <span lang="en">on foot</span>). Llegar <strong>to</strong> un lugar pero <strong>arrive at / in</strong>: <span lang="en">We arrived in London at 6</span>.</p>'),
    ],
    frases=[dict(t='A return ticket to Oxford, please.', es='Un billete de ida y vuelta a Oxford, por favor.'), dict(t='Which platform does the train leave from?', es='¿De qué andén sale el tren?'),
            dict(t='The flight is delayed by an hour.', es='El vuelo lleva una hora de retraso.')],
    cultura=dict(titulo='Mind the gap', html='<p>El famoso aviso del metro de Londres, <span lang="en">«Mind the gap»</span>, pide cuidado con el hueco entre el tren y el andén. Lleva sonando desde finales de los años sesenta.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='«Andén» en inglés:', opciones=['gate', 'platform', 'track', 'station'], correcta=1),
        dict(tipo='escucha', texto='The train to Bristol is delayed.', opciones=['El tren a Bristol va con retraso.', 'El tren a Bristol está cancelado.', 'El tren a Bristol sale ahora.', 'El tren a Bristol ha llegado.'], correcta=0),
        dict(tipo='escribe', pregunta='Pide «un billete de ida y vuelta a Bath».', respuestas=['A return ticket to Bath', 'A return ticket to Bath, please', 'A round-trip ticket to Bath'], explicacion='return (UK) / round-trip (US).'),
        dict(tipo='elige', pregunta='I go to work ___ bus.', opciones=['in', 'by', 'with', 'on the'], correcta=1),
        dict(tipo='elige', pregunta='¿Qué frase es correcta?', opciones=['I have two luggages.', 'I have two pieces of luggage.', 'I have two luggage.', 'I have a luggages.'], correcta=1, explicacion='luggage es incontable.'),
        dict(tipo='ordena', pregunta='Ordena: «¿De qué andén sale el tren?»', palabras=['Which', 'platform', 'does', 'the', 'train', 'leave', 'from?']),
        dict(tipo='elige', pregunta='«Boarding pass» es…', opciones=['el pasaporte', 'la tarjeta de embarque', 'el control de seguridad', 'la maleta de mano'], correcta=1),
        dict(tipo='escribe', pregunta='¿Cómo se llama el metro de Londres? (the…)', respuestas=['the underground', 'the tube', 'underground', 'tube'], explicacion='the Underground o, coloquial, the Tube.'),
    ],
))

L.append(dict(
    id='directions', lugar='Directions Cross', x=10, y=3, etiqueta='ne', linea='C', lineas=['C', 'V'], requiere=['restaurant', 'travel'],
    titulo='Pedir y dar indicaciones',
    resumen='Correspondencia de Vocabulario y Conversación: pregunta cómo llegar y entiende la respuesta.',
    objetivos=['Preguntar cómo llegar a un sitio.', 'Entender indicaciones.', 'Usar preposiciones de lugar.'],
    vocabulario=[
        dict(t='turn left / right', es='gira a la izquierda / derecha'), dict(t='go straight on', es='sigue recto'), dict(t='opposite', es='enfrente de'),
        dict(t='next to', es='al lado de'), dict(t='between', es='entre'), dict(t='on the corner', es='en la esquina'), dict(t='traffic lights', es='semáforo'),
        dict(t='crossroads', es='cruce'), dict(t='How do I get to…?', es='¿Cómo llego a…?'), dict(t='Is it far?', es='¿Está lejos?'),
    ],
    explicacion=[
        dict(titulo='Preguntar', html='<p><span lang="en">Excuse me, how do I get to the station?</span> — <span lang="en">Is there a pharmacy near here?</span> — <span lang="en">Where is the nearest cash machine?</span></p>'),
        dict(titulo='Indicar', html='<p>Se usa el imperativo, que es el infinitivo sin <em>to</em>: <span lang="en">Go straight on, take the second left, cross the road. It\'s on your right, opposite the bank.</span></p>'),
    ],
    frases=[dict(t='Excuse me, how do I get to the museum?', es='Perdone, ¿cómo llego al museo?'), dict(t="It's about five minutes' walk.", es='Está a unos cinco minutos andando.'),
            dict(t='Take the second street on the left.', es='Coja la segunda calle a la izquierda.')],
    ejercicios=[
        dict(tipo='escucha', texto='Go straight on and turn left at the traffic lights.', opciones=['Siga recto y gire a la izquierda en el semáforo.', 'Gire a la derecha en el cruce.', 'Siga recto hasta la rotonda.', 'Gire a la izquierda en la esquina.'], correcta=0),
        dict(tipo='elige', pregunta='«Enfrente del banco»:', opciones=['next to the bank', 'opposite the bank', 'behind the bank', 'in front the bank'], correcta=1),
        dict(tipo='escribe', pregunta='Pregunta «¿Cómo llego a la estación?»', respuestas=['How do I get to the station?', 'How do I get to the station', 'How can I get to the station?'], explicacion='How do I get to…?'),
        dict(tipo='elige', pregunta='The café is ___ the bank and the school.', opciones=['next', 'between', 'opposite to', 'among'], correcta=1),
        dict(tipo='ordena', pregunta='Ordena: «Está en la esquina».', palabras=["It's", 'on', 'the', 'corner.']),
        dict(tipo='elige', pregunta='«Traffic lights» son…', opciones=['farolas', 'semáforos', 'señales de tráfico', 'atascos'], correcta=1),
        dict(tipo='escribe', pregunta='Di «gira a la derecha».', respuestas=['turn right', 'Turn right'], explicacion='Imperativo: turn right.'),
        dict(tipo='elige', pregunta='¿Cómo preguntas si está lejos?', opciones=['Is it long?', 'Is it far?', 'Is it big?', 'Is it late?'], correcta=1),
    ],
))

L.append(dict(
    id='future', lugar='Future Heights', x=11, y=1, etiqueta='n', linea='G', lineas=['G'], requiere=['past-simple'],
    titulo='El futuro: will y going to',
    resumen='Decisiones al momento, predicciones y planes: cuándo usar will, going to o el continuous.',
    objetivos=['Usar will para decisiones y predicciones.', 'Usar going to para planes.', 'Elegir la forma adecuada.'],
    vocabulario=[
        dict(t="I'll call you.", es='Te llamaré / Te llamo.'), dict(t="I'm going to study.", es='Voy a estudiar.'), dict(t='tomorrow', es='mañana'),
        dict(t='next week', es='la semana que viene'), dict(t='soon', es='pronto'), dict(t='probably', es='probablemente'), dict(t='I think…', es='Creo que…'),
        dict(t="won't", es='no (futuro)', nota='Contracción de will not.'),
    ],
    explicacion=[
        dict(titulo='Will', html='<p>Decisiones en el momento (<span lang="en">It\'s cold. I\'ll close the window.</span>), promesas y ofrecimientos (<span lang="en">I\'ll help you</span>) y predicciones de opinión (<span lang="en">I think it will rain</span>).</p>'),
        dict(titulo='Going to', html='<p>Planes ya decididos (<span lang="en">I\'m going to visit my aunt next week</span>) y predicciones con pruebas (<span lang="en">Look at those clouds! It\'s going to rain.</span>).</p>'),
    ],
    frases=[dict(t="I'll have a coffee, please.", es='Tomaré un café, por favor.'), dict(t="We're going to move to Dublin.", es='Nos vamos a mudar a Dublín.'),
            dict(t="Don't worry, I won't tell anyone.", es='Tranquilo, no se lo diré a nadie.')],
    ejercicios=[
        dict(tipo='elige', pregunta='El teléfono suena. «___ get it!»', opciones=["I'm going to", "I'll", 'I get', "I'm getting"], correcta=1, explicacion='Decisión en el momento: will.'),
        dict(tipo='elige', pregunta='Ya lo hemos decidido: we ___ a car next month.', opciones=["'ll buy", "'re going to buy", 'buy', 'bought'], correcta=1),
        dict(tipo='elige', pregunta='Mira esas nubes: it ___ rain.', opciones=["'ll", "'s going to", 'rains', 'will to'], correcta=1, explicacion='Predicción con pruebas: going to.'),
        dict(tipo='escribe', pregunta='Escribe la contracción de «will not».', respuestas=["won't"], explicacion="will not → won't."),
        dict(tipo='escucha', texto="I'm going to visit my grandparents next week.", opciones=['Voy a visitar a mis abuelos la semana que viene.', 'Visité a mis abuelos la semana pasada.', 'Mis abuelos me visitan cada semana.', 'Voy a llamar a mis abuelos mañana.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Creo que lloverá mañana».', palabras=['I', 'think', 'it', 'will', 'rain', 'tomorrow.']),
        dict(tipo='escribe', pregunta='Ofrécete: «Te ayudaré».', respuestas=["I'll help you", 'I will help you'], explicacion='Ofrecimiento: will.'),
        dict(tipo='elige', pregunta='¿Cuál expresa un plan decidido?', opciones=["I'll study medicine.", "I'm going to study medicine.", 'I study medicine tomorrow.', 'I studied medicine.'], correcta=1),
    ],
))

L.append(dict(
    id='present-perfect', lugar='Perfect Gardens', x=13, y=1, etiqueta='n', linea='G', lineas=['G', 'C'], requiere=['future'],
    titulo='Present perfect: experiencias y resultados',
    resumen='Fin de la línea de Gramática y correspondencia con Conversación: have + participio, ever, never, just, yet.',
    objetivos=['Formar el present perfect.', 'Hablar de experiencias con ever / never.', 'Elegir entre present perfect y past simple.'],
    vocabulario=[
        dict(t='have been', es='he estado / he ido'), dict(t='have seen', es='he visto'), dict(t='have done', es='he hecho'), dict(t='ever', es='alguna vez'),
        dict(t='never', es='nunca'), dict(t='just', es='acabar de'), dict(t='already', es='ya'), dict(t='yet', es='todavía (en negativas) / ya (en preguntas)'),
        dict(t='for / since', es='durante / desde'),
    ],
    explicacion=[
        dict(titulo='Forma', html='<p><em>have / has</em> + participio: <span lang="en">I\'ve finished, she\'s gone, have you eaten?</span> Participios irregulares: <span lang="en">be → been, see → seen, do → done, go → gone, eat → eaten</span>.</p>'),
        dict(titulo='¿Present perfect o past simple?', html='<p>Si dices <strong>cuándo</strong> (ayer, en 2019, hace dos días) va en past simple: <span lang="en">I saw it yesterday</span>. Si no importa cuándo, o el periodo sigue abierto: <span lang="en">Have you ever been to Ireland? I\'ve lived here for five years</span> (y sigo viviendo).</p>'),
    ],
    frases=[dict(t='Have you ever been to New York?', es='¿Has estado alguna vez en Nueva York?'), dict(t="I've just arrived.", es='Acabo de llegar.'),
            dict(t="I haven't finished yet.", es='Todavía no he terminado.'), dict(t="We've known each other since 2015.", es='Nos conocemos desde 2015.')],
    ejercicios=[
        dict(tipo='elige', pregunta='___ you ever been to Scotland?', opciones=['Did', 'Have', 'Has', 'Were'], correcta=1),
        dict(tipo='elige', pregunta='I ___ that film last week.', opciones=["'ve seen", 'saw', 'have saw', 'seen'], correcta=1, explicacion='«last week» dice cuándo: past simple.'),
        dict(tipo='escribe', pregunta='Participio de «eat»:', respuestas=['eaten'], explicacion='eat → ate → eaten.'),
        dict(tipo='elige', pregunta='I have lived here ___ 2020.', opciones=['for', 'since', 'from', 'during'], correcta=1, explicacion='since + punto de partida; for + duración.'),
        dict(tipo='escucha', texto="I've just finished my homework.", opciones=['Acabo de terminar los deberes.', 'Todavía no he terminado los deberes.', 'Terminé los deberes ayer.', 'Voy a terminar los deberes.'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Todavía no he terminado».', palabras=['I', "haven't", 'finished', 'yet.']),
        dict(tipo='escribe', pregunta='Escribe «Nunca he estado en Londres».', respuestas=["I've never been to London", 'I have never been to London'], explicacion='never va entre have y el participio; «been to» para destinos.'),
        dict(tipo='elige', pregunta='She ___ to Paris. Volverá el lunes.', opciones=['has been', 'has gone', 'went', 'goes'], correcta=1, explicacion='gone: se fue y sigue allí; been: fue y volvió.'),
    ],
))

L.append(dict(
    id='job-interview', lugar='Interview Central', x=13, y=3, etiqueta='s', linea='C', lineas=['C'], requiere=['present-perfect', 'directions'],
    titulo='La entrevista de trabajo',
    resumen='Final de la línea de Conversación: junta todo lo aprendido para hablar de tu experiencia y tus planes.',
    objetivos=['Presentar tu experiencia con present perfect y past simple.', 'Hablar de tus puntos fuertes.', 'Hacer preguntas al final de una entrevista.'],
    vocabulario=[
        dict(t='experience', es='experiencia'), dict(t='skills', es='habilidades'), dict(t='strengths / weaknesses', es='puntos fuertes / débiles'),
        dict(t='team', es='equipo'), dict(t='salary', es='sueldo'), dict(t='to apply for a job', es='solicitar un trabajo'), dict(t='CV / résumé', es='currículum'),
        dict(t='I have worked as…', es='He trabajado como…'), dict(t="I'm good at…", es='Se me da bien…'),
    ],
    explicacion=[
        dict(titulo='Contar tu experiencia', html='<p>Present perfect para la experiencia en conjunto: <span lang="en">I\'ve worked in sales for six years</span>. Past simple para hechos concretos con fecha: <span lang="en">In 2022 I led a team of five</span>.</p>'),
        dict(titulo='Good at + -ing', html='<p><span lang="en">I\'m good at solving problems</span>, <span lang="en">I\'m interested in learning new tools</span>: tras preposición, el verbo va en -ing.</p>'),
    ],
    frases=[dict(t='Tell me about yourself.', es='Hábleme de usted.'), dict(t="I've worked as a developer for five years.", es='Llevo cinco años trabajando como desarrollador.'),
            dict(t='What would a typical day look like?', es='¿Cómo sería un día normal en el puesto?'), dict(t='Thank you for your time.', es='Gracias por su tiempo.')],
    cultura=dict(titulo='Sin foto ni edad', html='<p>En Reino Unido y Estados Unidos el currículum normalmente no lleva foto, edad ni estado civil: así se evitan sesgos en la selección.</p>'),
    ejercicios=[
        dict(tipo='elige', pregunta='«Tell me about yourself» te pide…', opciones=['que hables de ti y tu trayectoria', 'que cuentes un secreto', 'que hables de tu familia', 'que leas tu currículum'], correcta=0),
        dict(tipo='elige', pregunta="I'm good at ___ with people.", opciones=['work', 'working', 'to work', 'worked'], correcta=1, explicacion='good at + -ing.'),
        dict(tipo='escribe', pregunta='Escribe «He trabajado como profesor durante tres años».', respuestas=["I've worked as a teacher for three years", 'I have worked as a teacher for three years', "I've been a teacher for three years"], explicacion='present perfect + for.'),
        dict(tipo='elige', pregunta='In 2021 I ___ a new project.', opciones=['have started', 'started', 'start', 'have start'], correcta=1, explicacion='Con fecha: past simple.'),
        dict(tipo='escucha', texto='What are your main strengths?', opciones=['¿Cuáles son sus principales puntos fuertes?', '¿Cuánto quiere cobrar?', '¿Cuáles son sus puntos débiles?', '¿Por qué quiere este trabajo?'], correcta=0),
        dict(tipo='ordena', pregunta='Ordena: «Gracias por su tiempo».', palabras=['Thank', 'you', 'for', 'your', 'time.']),
        dict(tipo='elige', pregunta='«Salary» es…', opciones=['salario', 'salida', 'sala de reuniones', 'saludo'], correcta=0),
        dict(tipo='escribe', pregunta='Escribe «solicitar un trabajo» (to apply…).', respuestas=['to apply for a job', 'apply for a job'], explicacion='apply for: solicitar.'),
    ],
))


def validar(lecciones):
    ids = [l['id'] for l in lecciones]
    assert len(ids) == len(set(ids)), 'ids repetidos'
    por_id = {l['id']: l for l in lecciones}
    vistos = set()
    for l in lecciones:
        assert l['linea'] in l['lineas'] and set(l['lineas']) <= set(LINEAS), l['id']
        for r in l['requiere']:
            assert r in vistos, f"{l['id']}: requiere {r}, que tiene que ir antes en la lista"
            assert set(por_id[r]['lineas']) & set(l['lineas']), f"{r} -> {l['id']}: no comparten línea"
        vistos.add(l['id'])
        for i, e in enumerate(l['ejercicios']):
            donde = f"{l['id']} ejercicio {i + 1}"
            assert e['tipo'] in ('elige', 'escribe', 'ordena', 'escucha'), donde
            if e['tipo'] in ('elige', 'escucha'):
                assert 0 <= e['correcta'] < len(e['opciones']) and len(set(e['opciones'])) == len(e['opciones']), donde
        assert len(l['ejercicios']) >= 6, l['id']
    pos = [(l['x'], l['y']) for l in lecciones]
    assert len(pos) == len(set(pos)), 'dos estaciones en el mismo sitio'


if __name__ == '__main__':
    validar(L)
    salida = Path(__file__).resolve().parent.parent / 'data' / 'lecciones.json'
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(json.dumps({'lineas': LINEAS, 'lecciones': L}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(f'{len(L)} lecciones, {sum(len(l["ejercicios"]) for l in L)} ejercicios -> {salida}')
