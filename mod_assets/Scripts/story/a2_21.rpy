label a2_21:
    pause 1.5
    scene black
    show text "{size=60}El día del festival{/size}"
    with dissolve_scene_full
    pause 3.0
    scene bg bedroom with dissolve_scene_full
    $ renpy.notify("Perspectiva de [player]")

    "Llegó el día del festival."
    "Esperaba ir a clases con Sayori en un día tan señalado."
    "Pero no responde al teléfono."
    "Pensé en ir a su casa a despertarla, pero quizá es demasiado."
    "En este momento, los preparativos del evento deben estar casi listos."
    "La pancarta que pintamos Yuri y yo ya se secó, así que la enrollo con delicadeza para llevármela."
    "Ella me envió un mensaje muy agradable para que no me olvide nada y yo le dije que no se preocupara."
    "Creo que me siento igual que Natsuki sobre el recital. Tiene su gracia."
    "Tengo ganas de que acabe para disfrutar del festival con Sayori y Yuri."
    "Pero, conociendo a Monika, seguro que el recital también será genial."
    "Aunque... me gustaría que Sayori también estuviera aquí."
    "Supongo que no pasa nada si llego un poquito tarde, quizás está durmiendo como una marmota otra vez."
    "La conozco desde hace muchos años, yo sé que es imposible que me sorprenda por algo así."
    "Finalmente decido esperar unos minutos más..."

    scene black with wipeleft_scene
    pause 3.0
    scene bg living with wipeleft_scene

    "Estaba a punto de darme por vencido, hasta que veo que se abre la puerta de su casa."
    "Sayori sale como un bala, tratando de arreglarse su cabello mientras intenta ponerse los zapatos."

    show sayori 4r zorder 2 at t11
    s "¡[player]!"

    "Ella alza su mano para saludarme, y la misma sonrisa de siempre se dibuja en su rostro."

    show sayori 5a zorder 2 at h11
    s "L-lo siento! ¡Me dormí más de lo que esperaba!"

    "Realmente dudo de que le preocupe haberme hecho esperar."
    "Pero es Sayori, claramente no puedo enojarme con ella solo por esto."
    "Mientras finjo clavar mi mirada en el camino a la escuela, miro de reojo a Sayori."
    "Nada fuera de lo común…"

    show sayori 4a at h11
    s "¿Vamos a ir o…?"

    "Sayori muestra su sonrisa mientras ambos caminamos rumbo al festival."
    "Ya no me acuerdo de por qué estaba un poco preocupado."
    "Lo único que necesito para pasarla bien hoy es el festival, el club y a Sayori."

    # Se corta la escena.
    scene black with dissolve_scene_full
    pause 1.5
    scene bg club_day with dissolve_scene_full

    # Pausa de tiempo 

    # Aparecemos en el aula del club.

    play music t3 fadein 1.0
    show monika 5a zorder 2 at t11
    m "¡Sayori, [player]!"
    m "Ustedes dos son los primeros en llegar."
    m 2e "Tardaron un poco más de lo que esperaba…"
    m 5a "Pero lo importante es que al menos mantienen su compromiso."

    "Comenta Monika, mostrando su sonrisa serena de siempre."

    show sayori 5b zorder 2 at t21
    show monika 1a at t22 
    s "Sí, lamento haberme quedado dormida... MC solo estaba esperando por mí."

    "Menciona Sayori mientras ríe tímidamente."

    m 4j "Jejeje, Descuida, no tengo problema con eso."

    show monika at thide

    hide monika

    show sayori 1y at t11 

    "Miro el rostro sonrojado de Sayori, aunque una duda se planta en mi mente."

    show sayori at thide

    hide sayori

    mc "Qué extraño. Pensé que Yuri ya habría hecho acto de presencia."

    "Monika coloca unos pequeños folletos los pupitres del aula."
    "Deben ser los que contienen los folletos que vamos a recitar."
    "Al final, lo que hice fue buscar en internet un poema que podría agradarle a Monika y se lo envié."
    "Por lo tanto, es el que me toca recitar."

    show monika 4b zorder 2 at t11
    m "¿Quieren hecharle ojo a los folletos?"
    m 2a "¡Quedaron de maravilla!"

    mc "Sí, claro."

    show sayori 4r zorder 2 at t22
    show monika zorder 1 at t21
    s "¡Yo también!"

    show monika at thide
    show sayori at thide

    hide monika 
    hide sayori

    "Ambos agarramos los pequeños folletos."
    "Y mientras nos sentamos en unos pupitres para leerlos juntos, el celular de Monika empieza a vibrar."

    show monika 2d at t11
    m "¿Hmm?"

    "Monika saca el celular."

    show monika 1a

    "Ella esboza una sonrisa satisfecha, luego se dirige a nosotros."

    m 5a "Espérenme aquí, Natsuki y Yuri ya llegaron."
    m "Solo quieren que les ayude a subir algunas cosas."

    show sayori 1a at t22
    show monika at t21
    s "Esta bien Monika."

    show monika at t41
    show monika at thide

    hide monika

    show sayori at t11

    "Ella camina hacia la puerta, parece entusiasmada también."
    "Aunque dejando eso de lado, miro a Sayori."

    mc "¿Quieres leer aún?"

    "Ella me mira como una niña emocionada, claramente su respuesta será positiva."

    show sayori 1q at h11
    s "¡Siempre!"

    show sayori 1a

    "Sin más rodeos, le entrego dos folletos a Sayori y yo me quedo con unos tres folletos."
    "Ella tiene el mío y el de Monika."
    "Yo tengo el de Yuri, Natsuki y el de Sayori."
    "Ambos empezamos a leer los poemas detenidamente."
    "Soy sacado de mis pensamientos al escuchar a Sayori."

    s 3b "hmmm"
    s "¿Este es tuyo?"

    mc "Sí."

    s 1x "¡A ver!"

    show sayori 1o 

    "Sayori agarra el poema y empieza a leerlo."

    show sayori 1n

    "Inicialmente parece concentrada, pero poco a poco, una sonrisa empieza a dibujarse en su rostro."
    "Perfecto, presiento que no sospecha nada…"

    show sayori 2x at h11
    s "Je…"

    mc "¿Qué?"

    s 1a "Oh, no es nada."

    show sayori 1o

    "Continua leyendo y se le escapa otra risita."
    "Empiezo a sentirme un poco nervioso."
    "¿Por qué sigue leyéndolo?"

    s 4s "Ay, esto está bien bonito."

    mc "Hmmm, ¿Lo está?"

    s 3x "¡Totalmente!"

    "Lee otra parte y sigue sonriendo."

    s 3a "No sabía que podías escribir algo así."

    mc "¡O-oye! ¿Qué quieres decir con eso?"

    s 2d "Tranquilo, [player], ¡es solo un cumplido!"

    "Nuevamente, ella vuelve a posar su mirada en el poema."

    s 4s "Me gusta mucho."

    mc "M-me alegro."

    s 2o "Pero…"

    "Ella se detiene"

    mc "¿Pero qué?"

    s "Espera."

    "Ella empieza a releer una de las líneas."

    s 1f "..."

    "No. No, no, no, esa cara no me gusta."

    s 1g "Esto…"

    "Vuelve unas líneas atrás."

    s 2g "¿Tú escribiste esto?"

    mc "¿Qué quieres decir?"
    mc "Por supuesto que sí."
    mc "La pregunta ofende."

    s 2h "¿Estás seguro?"

    mc "¿Por qué no iba a estar seguro?"

    "Mierda, ¿Por qué dije que lo escribí yo?"

    s 1k "Solo…"

    "Lo mira durante unos segundos."


    s 1f "No parece tuyo."

    mc "¿¡Qué!?"

    s 1d "N-no te lo tomes a mal."

    "Ella sigue riéndose suavemente."

    s 2f "Oh, vamos [player], te conozco."
    s 1l "Es que esto es demasiado... tú no escribes así."

    "¿Cómo puede haberse dado cuenta tan rápido?"
    "Piensa en otra cosa, di algo."

    mc "Solo tengo un lado poético que nunca te he enseñado."

    s 1i "¿En serio?"
    s 1j "¿Acaso eres un poeta secreto, [player]?"

    mc "Desde siempre."

    show sayori 1q at h11
    s "Jejejeje…"
    s 2a "¡Mentiroso!"

    "Mientras ella sigue viendo el poema, parece recordar algo finalmente."

    s 2b "De hecho…"

    "Por favor... que no se de cuenta."

    s 3d "Creo que he visto esta frase antes."

    mc "¿Dónde?"

    s 1l "No estoy segura, pero..."

    "Ella piensa durante unos segundos."

    s 4a "¡Ya sé, en Reddit!"

    mc "..."

    s 1b "¿Qué?"

    mc "¿Tú tienes una cuenta en Reddit?"

    s 1l "¿Eh? Claro."

    mc "¿Tú?"

    s 1d "¿Por qué lo dices de esa manera?"

    mc "Porque pensaba que eras la ultima persona en el mundo que tendria una cuenta en... no sé, ¿Reddit?"

    s 3i "¿¡Y por qué no tendría Reddit!?"

    mc "No sé, ¿quizás porque la única vez que te he visto usando internet fue para buscar un tutorial para hacer tortillas?"
    mc "Tortillas que jamás hiciste en realidad."

    s 1l "Jejeje... eso también lo hago..."

    mc "¡Lo sabía!"

    s 1a "¡Pero lo importante es que también tengo Reddit!"

    mc "Lo cambia todo."

    s 2b "¿Qué cosas?"

    mc "Necesito saber que clase de cosas publicas ahí."

    s 1l "..."

    mc "Sayori."

    s 5a "Nada."

    mc "Ese \"nada\" ha sonado demasiado a que hay algo."

    s 4l "¡Ya dije que no hay nada!"

    mc "¿Tienes nombre de usuario?{nw}"

    s 1j "¡No!"

    mc "¡Has respondido demasiado rápido!"

    s 1f "..."

    mc "..."

    "..."
    "Antes de que pudiese hacer más preguntas, Monika entra al aula, seguida de Yuri y Natsuki."
    "Llevan consigo las pancartas y los cupcakes."

    show sayori 4o zorder 3 at hop(x=640,z=1.00), t44  
    show monika 5a zorder 4 at l43
    show natsuki 5g zorder 2 at l42
    show yuri 4b zorder 1 at l41
    m "¡Ya estamos aquí!"
    show monika zorder 4 at f43
    m "Ya termine de ayudarlas."

    show monika zorder 3 at t43
    show natsuki zorder 4 at f42
    n "Ugh, sigo pensando que podría haber llevado los cupcakes yo sola." 

    show monika 2b zorder 4 at f43
    show natsuki zorder 3 at t42
    m "Jejeje, supongo que solo quería asegurarme de que no hubiera un incidente en las escaleras."

    show monika at t43

    "Yuri asiente ante lo dicho por Monika."

    show sayori 3x zorder 5 at h44 
    s "¡Déjenmelo a mí!"

    show sayori at thide
    show monika at thide
    show yuri at thide
    show natsuki at thide

    hide sayori
    hide natsuki
    hide yuri 
    hide monika 

    "Sayori se levanta y camina en dirección a ellas, probablemente queriendo ayudar a decorar y tenerlo todo listo."

    mc "¡Oye Sayori! todavía no hemos terminado nuestra conversación."

    "Sayori se gira mientras me mira nerviosamente."

    show sayori 5b at t11
    s "¿Conversación? Je, ¿de qué conversación hablas?"

    mc "La de tu misteriosa cuenta de Reddit."

    show sayori 4p at h11
    s "¡[player]!"

    show sayori zorder 3 at t44
    show natsuki 2k zorder 4 at t43
    show yuri 2f zorder 2 at t42
    show monika 2d zorder 1 at t41
    show natsuki zorder 4 at f43
    n "Espera, ¿de verdad Sayori tiene Reddit?"

    show natsuki zorder 3 at t43
    show yuri zorder 4 at f42
    y "¿Reddit?"

    show monika 2b zorder 4 at f41
    show yuri zorder 3 at t42
    m "Vaya, eso sí que no me lo esperaba."

    show monika zorder 3 at t41
    show sayori zorder 4 at hf44
    s "¡Déjenlo ya! ¡No es para tanto!"

    show sayori at t44
    mc "Dice que no la dejemos."

    show sayori 3j at h44

    "¡No! ¡Tenemos que preparar el festival!"

    show sayori 1a
    show monika 2a
    show natsuki 5a
    show yuri 1a

    "Después de eso, se forma un pequeño silencio."
    "Pero no dura demasiado, ya que Natsuki suelta un pequeño sonido de protesta."

    show natsuki 4b zorder 5 at f43
    n "Creo que tiene razón."

    "Yuri sonríe tímidamente, está vez concediéndole la razón a Natsuki."

    show natsuki 4b zorder 5 at t43
    show yuri 1b zorder 6 at f42
    y "No podemos quedarnos aquí hablando todo el día."

    show monika 5a zorder 7 at hf41
    show yuri at t42
    m "Exactamente."

    show monika at t41
    mc "Sip, pero probablemente diría que Sayori nos ha salvado de perder toda la mañana."

    show sayori 1q zorder 8 at hf44
    s "Ese es mi mayor talento, por fin lo reconoces."

    show sayori at t44

    "Acto seguido, Sayori me da un suave codazo juguetón."
    "Monika se pone delante de todos, mientras miraba al resto del grupo."

    show monika 5a zorder 9 at f41
    show sayori 1a
    show natsuki 5g
    show yuri 
    m "Okay, todo el mundo."
    m 1a "Ya hemos descansado suficiente."

    "Los ojos de Monika brillan con profunda determinación mientras nos mira a todos."

    m 2e "Hoy tenemos una misión."
    m "Debemos montar nuestro puesto antes de que empiece el festival."

    "Entonces, Sayori levantó el puño."

    show sayori 2r at hf44
    s "¡Entonces vamos a hacerlo!"

    show yuri zorder 10 at f42
    y "¡S-sí!"

    show natsuki 5j zorder 11 at f43
    n "¡Venga!"

    show monika at t41
    show sayori at t44
    show natsuki at t43
    show yuri at t42
    mc "De acuerdo."

    "Monika parecía bastante satisfecha ante todas estas respuestas, manteniendo su actitud de lideresa."

    show monika 5a zorder 10 at h41
    m "Perfecto, ¡pues empezemos!"

    show monika at thide
    show sayori at thide
    show natsuki at thide
    show yuri at thide

    hide yuri
    hide monika
    hide sayori
    hide natsuki
    scene bg club_day with wipeleft_scene

    "Y sin más preámbulos, todos nos pusimos manos a la obra."
    "Monika, está coordinando y comprobando que todo esté listo."
    "Sayori está ocupada ayudando con los panfletos y moviéndose energéticamente de un lado al otro."
    "Yuri parece colocar meticulosamente los banners y la decoración para que quede lo mejor posible."
    "Natsuki prepara las mesas para recibir a los estudiantes que vengan ansiosos de sentarse a probar sus cupcakes."
    "Y yo... Bueno, ayudo donde hace falta."

    scene bg corridor_festival with wipeleft_scene
    play music t6 fadein 0.5 loop
    play sound walk fadein 0.5 noloop
    play sound multitud fadein 1.5 loop

    "De todos modos…"
    "Poco a poco el ruido de los pasillos fue aumentando progresivamente."
    "Voces, canciones y pasos se mezclaban con el movimiento constante de estudiantes que iban de un lado al otro."
    "Había salido del aula para escaparme de ayudar, y al mismo tiempo ir al baño…"
    "Pero cuando salí del club, apenas pude reconocer algunos de los pasillos que había recorrido cientas de veces."
    "Había carteles en todos lados, las puertas de las aulas estaban abiertas y se podían ver las diversas actividades que se realizaban"
    "Hay gente que estaba moviendo mesas y sillas por los pasillos y hay estudiantes moviéndose de un lado al otro."
    "Okey, creo que el festival definitivamente va a comenzar dentro de nada."

    stop sound fadeout 2.0
    scene black with wipeleft_scene
    pause 2.0
    scene bg club_festival with wipeleft_scene

    "Parece que todo está casi listo."
    "El aula quedo precioso en mi opinion, con los carteles que hize junto a Yuri"
    "Tambien veo que Yuri coloco las velas aromaticas los cuales me hacen sentir ligero"
    "Tambien veo que en cada puesto hay un pastelillo"
    "Me sorprende que Natsuki haya podido hacer esto sola."

    mc "Oh, ¿Acaso ya han terminado?"

    show monika 2k zorder 2 at t11
    m "Casi, sigo comprobando que no nos falte nada."

    show monika 2l zorder 2 at t21
    show natsuki 5k zorder 3 at t22
    n "¿No lo has comprobado demasiadas veces ya?"

    m "Je, bueno, solo quiero que todo salga bien."

    show yuri 4a zorder 3 at t31
    show monika zorder 2 at t32
    show natsuki zorder 2 at t33
    y "Pero creo que todo está preparado ya, Monika…"

    "Monika se estira, reflexionando."

    m 2a "Hmmm, supongo que tienes razón."

    "Ella mira la hora."

    show monika 5a at h32
    m "Está bien, tenemos una hora antes del festival."
    m "Voy a tomar el tiempo para organizar todo para cuando comienze nuestro acto"

    show sayori 1a zorder 4 at t44
    show natsuki zorder 3 at t43
    show monika zorder 2 at t42
    show yuri zorder 3 at t41
    s 1a "Esta bien Monika"

    show sayori 3a zorder 4 at t33
    show natsuki zorder 3 at t32
    show yuri zorder 3 at t31
    show monika at thide

    hide monika

    s "Entonces, ¿Qué hacemos ahora?"

    show natsuki at f32 
    n 2j "Nada. Supongo, ya hemos terminado."

    show natsuki at t32 
    mc "Podríamos salir un rato."

    show sayori at f33 
    s 1x "¿A ver el festival?"

    show sayori at t33 
    mc "Exactamente."

    show natsuki at f32 
    n 3z "Bueno, yo tampoco tengo nada mejor que hacer..."

    mc "Oh, ya veo."
    mc "¿Eso significa que vienes?"

    show natsuki at f32 
    n 42c "Ni te emociones, solo me apetece dar una vuelta."

    show natsuki at t32 
    show sayori 4s at hf33 
    s "¡Entonces seremos 3!"

    # "Yuri está sentada cerca de nosotros, tratando de concentrarse en su folleto."

    show yuri zorder 4 at f31
    show sayori at t33
    y "Y-yo... creo que me quedaré aquí."

    show yuri 4a zorder 4 at t31
    show sayori 2c at f33
    s "¿Segura?"

    show yuri 4b zorder 4 at f31
    show sayori at t33
    y "Sí... solo quiero repasar un poco antes del recital."

    show yuri 4b zorder 4 at t31
    show natsuki 2d zorder 5 at f32
    n "Oh, vamos, pasear no es un crimen, puedes venir."

    show yuri 1u zorder 4 at f31
    show natsuki zorder 5 at t32
    y "No, en serio está bien..."

    show yuri zorder 4 at t31
    mc "Bueno, supongo que como quieras..."

    show natsuki at thide
    show sayori at thide
    show yuri at thide

    hide natsuki
    hide sayori 
    hide yuri

    "Sin esperar más, los tres salimos del aula, no sin antes despedirnos de Monika y Yuri."

    stop music fadeout 1.0
    scene black with dissolve_scene_full
    # Mientras tanto, Monika y Yuri:
    pause 1.0

    "Creo que ya fue suficiente practica con mi poema."
    "Monika me observa de forma extraña."
    "La verdad me incomoda un poquito."
    "En fin creo que hubiera sido mejor salir con los chicos."
    "Se siente un poco... ¿aburrido diria?"
    "Creo que seria buena idea salir un rato"

    m "¿No ibas a quedarte?"

    show bg club_festival 

    show monika 5a zorder 2 at i11
    with open_eyes(2.0)

    $ renpy.notify("Perspectiva de Yuri")

    y "¿M-Monika?"
    y "Y-yo pues..."

    camera:
        subpixel True
        transform_anchor True
        anchor (0.5, 0.5)
        pos (0.5, 0.5)
        ease_cubic 1.3 anchor (0.35, 0.43) zoom 1.5 # la puerta pasa al centro
                            # deriva suave al terminar

    y "Pensándolo mejor, tomar un poco de aire nunca viene mal."

    camera: 
        ease_cubic 1.0 anchor (0.5, 0.5) zoom 1.0
        default

    show monika at h11
    m "Claro."
    m "..."

    "Yuri se retira del aula"

    m "Que discretos son las chicas..."

    scene black with Dissolve(2.0)
    pause 1.0
    play sound "sfx/giggle.ogg"
    pause 2.0
    play music t6 fadein 1.5
    play sound multitud fadein 1.0 loop
    scene bg cancha_festival with dissolve_scene_full
    # Volvemos con MC:
    $ renpy.notify("Perspectiva de [player]")

    "Ya fuera del aula, empezamos a caminar los 3 juntos."
    "Podemos notar como la escuela se ha transformado totalmente." 

    show bg cancha_festival at pan_derecha

    "La cancha está llena de olores a yakisoba y tokoyaki." with dissolve_cg

    show bg corridor_festival at pan_izquierda 

    "Las aulas están llenas de cafés y casas embrujadas." with dissolve_cg

    scene bg escenario_festival:
        subpixel True
        xcenter 0.5
        ycenter 0.5
        zoom 1.3
        linear 12.0 zoom 1.0

    "También hay actuaciones organizadas por gente de todos los años." with dissolve_cg

    show bg corridor2_festival at pan_izquierda

    "Y al igual que nosotros, también hay clubes organizando actividades para reclutar nuevos miembros." with dissolve_cg

    scene bg corridor_festival 

    "Creo que hay demasiado que ver por hoy..." with dissolve_cg

    # Se corta la escena, para representar que ha pasado un buen rato.

    "La siguiente hora paso mucho más rápido de lo que esperaba."
    "Primero estuvimos dando vueltas por los distintos puestos, viendo cómo había quedado la escuela."
    "Sayori, como era de esperarse, quiso probar casi todo lo que se encontraba."
    "Hasta intentó chantajearme para que le compre un poco de comida."
    "Pero solo porque es Sayori, termine cediendo a sus caprichos."
    "Inicialmente Natsuki se quejaba de que estábamos perdiendo el tiempo."
    "Pero luego ella se separó momentáneamente de nosotros para mirar las exposiciones de arte e ilustraciones del club de manga."
    "En ese tiempo, Sayori y yo simplemente seguimos paseando y viendo demostraciones de un club deportivo."
    "Pero el tiempo se nos estaba escapando."
    "Ya había pasado casi 1 hora."
    "Tendríamos que volver pronto al recital."

    mc "Supongo que ya va siendo hora de volver."

    "Me giro hacía Sayori."

    mc "¿Vamos de una vez?"

    # "Sayori asiente afirmativamente."
    # "Con una pequeña sonrisa que demuestra que lo ha pasado bien pero que sabe que es hora de irse."

    show sayori 1a zorder 2 at t11
    s "¡Vamos!"
    s 3b "¿Pero sabes donde está Natsuki?"

    mc "Es cierto, ¿Dónde estará?"

    show sayori at thide

    hide sayori

    "Por un momento sentí a alguien detrás de mí."
    "Pensé que podría ser Natsuki, así que me volteo lentamente."

    show yuri 4b at t11
    mc "Oh, ahí estás, Nats--{nw}"

    show yuri 3p at h11 
    y "Ah, [player]..."

    "¿Qué?"

    mc "¿Yuri?"

    show sayori 4b at t22
    show yuri at t21
    s "Sí~ ¡Yuri!"

    y 4c "Sí... soy yo..."

    "Yuri parece algo avergonzada."

    # y 3o "Pensé que quizás la estarían regresando."

    mc "¿Qué estás haciendo aquí?"

    s 2b "¡Pensábamos que te habías quedado en el aula!"

    show yuri 4b at t21

    "Yuri aparta la mirada hacia un lado, se ve tímida como siempre."

    y "Bueno... sí, supongo que eso era lo que había dicho."

    mc "Entonces... ¿Te apetece contarnos por qué saliste?"

    y 3u "Quise ver una exposición de libros que estaba en uno de los pasillos."

    s "¿Libros?"

    "Yuri sonríe muy levemente."

    y 1a "Sí... Había algunos bastante interesantes."

    mc "¿Fuiste tú sola?"

    "Yuri asiente afirmativamente."

    y 4a "Yo... no quería molestarlos con mi presencia, además de que pensé que era una buena oportunidad para hechar un vistazo."

    s 4x "¿Qué? ¡Jamás serías una molestia, Yuri!"
    s 3l "¡Podrías habernos avisado!"

    y 4a "Yo... lo sé, pero vi que ustedes la estaban pasando muy bien."

    "Sayori sonríe."

    s 1r "Bueno, ya que estamos, ¡ven con nosotros!"

    "Yuri parece estar un poco más animada."

    y 2c "Lo intentaré…"

    "Antes de decir algo más, escuchamos unos pasos acercándose por el pasillo."

    show sayori zorder 3 at thide

    hide sayori

    show yuri 3a at t21
    show natsuki 4e zorder 2 at t22
    n "¡Ah!, ¿Ya están aquí?"

    "Natsuki apareció doblando la esquina y se detuvo al ver a Yuri."

    n 3k "¿Yuri?"

    y 4a "Natsuki."

    n 5b "Pensaba que te habías quedado con Monika."

    y 2g "Y yo pensaba que tú estabas con ellos."

    "Menciona Yuri, refiriéndose a mí y a Sayori."

    n 5c "Estuve un rato, pero luego fui a ver la exposición del club de manga…"

    show natsuki at t32
    show yuri at t31
    show sayori 4n at r33
    s "Oh, ¿Había cosas buenas?"

    n 4l "Podría decirse que sí, habían algunas ilustraciones que estaban bastante bien."

    "Natsuki parece darse cuenta de algo."

    n 5k "Espera, ¿ustedes dos han estado juntos todo este tiempo?"

    s 1y "¡Sí!"

    "Natsuki sonríe naturalmente, su expresión confiada dice algo que no me gusta…"

    n 4y "Ja, que conveniente."

    mc "¿A qué se supone que quieres llegar?"
    mc "¿Qué significa eso?"

    n 5t "No es nada, solo callate."

    y 3g "..."
    y 3q "Deberíamos volver, recuerden que el recital empieza pronto."

    mc "Muy cierto…"

    show yuri at thide
    show natsuki at thide
    show sayori at thide

    hide sayori
    hide natsuki
    hide yuri

    "Y así, finalmente, los cuatro emprendimos el camino de vuelta al aula."
    "Después de recorrer el festival por separado, finalmente estábamos todos juntos otra vez."
    "Claro, sin contar a Monika, la cual probablemente siga en el club de literatura."

    stop music fadeout 1.0
    stop sound fadeout 2.0
    scene black with dissolve_scene_full
    # Se corta la escena, indicando que ha ocurrido algo de tiempo.
    pause 3.0
    scene bg club_festival

    with dissolve_scene_full
    play music t3 
    show monika 5a zorder 2 at l11

    "Cuando regresamos al aula, Monika ya estaba esperándonos."

    show monika at h11

    "Se alegró al vernos aparecer juntos, y en seguida quiso saber que hemos estado haciendo."

    show monika at thide

    hide monika

    "Tras un par de bromas, nos preparamos para el recital."
    "Al principio solo había unas cuantas personas frente a nosotros."
    "Desde luego no era la multitud que Monika había imaginado."
    "Pese a eso, solo seguimos."

    show natsuki 5g at t11

    "Natsuki fue la primera en ponerse algo nerviosa."

    show natsuki 4h at t11

    "Intento disimularlo fingiendo despreocupación, pero parecía pendiente de la reacción del público."

    show natsuki 2k at t11

    "Aunque quizás no lo querría admitir."

    show natsuki 4d at t11

    "Cuando termino de leer, pareció relajarse al escuchar varios comentarios positivos entre los espectadores."

    show natsuki zorder 2 at thide

    hide natsuki

    show yuri 4a zorder 1 at t11

    "Yuri parecía más concentrada, pero también más nerviosa."

    show yuri 3i zorder 2 at t11

    "Ella leía su poema con calma."

    show yuri 4a zorder 2 at t11

    "Y cuando terminó, parecía bastante aliviada. Pese a que seguía evitando el contacto visual con el público."

    show yuri at thide

    hide yuri

    show monika 1a zorder 1 at t11

    "Monika era la siguiente, ella intentó mantener su seguridad habitual."

    show monika 3n zorder 2 at t11

    "Aunque parecía ligeramente más callada que de costumbre."

    show monika 2l zorder 2 at t11

    "Incluso ella parecía estar algo decepcionada con la cantidad de gente que había asistido."

    show monika 5a zorder 2 at t11

    "Aún así, continuó como si nada y se esforzó para hacer que todo terminará de la mejor manera posible."

    show monika zorder 2 at thide

    hide monika

    show sayori 1l zorder 1 at t11

    "Y Sayori..."
    "Al principio parecía emocionada."

    show sayori 2y zorder 2 at t11

    "Al ver al público, se sintió algo nerviosa."
    "Ella no parecía haber leído en público antes."

    show sayori 1q zorder 2 at t11

    "Cuando terminó, sonrió con alivio."
    "Verla volver con esa expresión... Hizo que sintiera que mi corazón empezaba a latir más rápido y fuerte."
    "Después de todo... quizás este festival no había salido mal en absoluto pese a todo."

    show sayori at thide

    hide sayori

    "Definitivamente, creo que todos nos habíamos imaginado algo más grande."
    "Quizás bastante más grande."
    "Pero al menos algunas personas se quedaron para escucharnos, y por lo que pude ver, parece que lo han disfrutado."
    "Y Monika pareció recuperar al menos una parte de su entusiasmo."
    "Después de aquello, el resto del festival ocurrió mucho más rápido."
    "Natsuki se dedico a vender los cupcakes que había preparado."
    "Y poco a poco, se quedaba mirando como la gente volvía por otro."
    "Cada vez que algún alumno decía que estaban ricos, Natsuki no fingía que le importará demasiado."
    "Pero era bastante evidente de que estaba orgullosa."
    "Yuri fue a ver algunas exposiciones que aún seguían abiertas."
    "Monika se dedico a repartir los últimos panfletos."
    "Y Sayori... solo se dejaba llevar por el momento."
    "Visitamos algunos puestos de comida, para celebrar."
    "Ya que al menos el festival no había salido nada mal."
    "Desde luego el Club de Literatura no era el más popular y tampoco hubo demasiada gente..."
    "Pero los cupcakes habían gustado y hubo gente que al menos mostró interés por nuestro Club."
    "Para ser nuestro primer festival..."
    "Salió bastante bien."
    "Y, simplemente nos dedicamos a disfrutar del resto del festival."
    stop music fadeout 1.0
    # Se corta la escena, cambiando a la casa de MC:
    scene black with dissolve_scene_full
    pause 3.0
jump a2_22
