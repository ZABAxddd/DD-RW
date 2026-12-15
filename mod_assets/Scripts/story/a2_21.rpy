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
    # Aparecemos en el aula del club.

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

    show monika 5a zorder 2 at l11
    with dissolve_scene_full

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

    # Se corta la escena, cambiando a la casa de MC:
    scene black with dissolve_scene_full
    pause 3.0
    scene bg bedroom with dissolve_scene_full

    "Cuando llegue a casa, hice lo de siempre."
    "Deje las cosas en mi habitación, cené, me duché, y me pasé el resto de la tarde sin hacer gran cosa."
    "Después de un día entero rodeado de gente necesitaba algo de comodidad."

    scene bg bedroom_pc

    "Acabe sentado frente al ordenador."

    with dissolve_cg

    "Jugando al LOL mientras intentaba no pensar demasiado en nada."
    "Había pasado un rato, hasta que llegó una notificación."
    "???" "¿Estás ocupado?"
    "Sonreí."

    mc "Depende, estoy a mitad de una partida."

    s "Entonces sí estás ocupado."

    mc "Pero podemos hablar si quieres."

    s "¡Bien!"

    "A partir de ahí, la conversación simplemente siguió."
    "Hablamos del festival, de Natsuki y sus cupcakes."
    "De Yuri y su misteriosa escapada a la exposición de libros."
    "Y de como Monika había conseguido hablar con varios estudiantes, mientras nosotros estábamos fuera."
    "Poco a poco, empezamos a hablar de cosas completamente distintas."
    "Películas, videojuegos o tonterías absurdas que habíamos visto por internet."
    "Sayori incluso volvió a sacar el tema de mi poema."

    s "Sigo sin olvidar que intentaste engañarme."
    s "Si yo no lo hubiera notado, jamás hubieses dicho que ese poema no era tuyo."

    "Sonrío al ver el mensaje."

    mc "...Vale, sí."

    s "¡Ja!"

    "La conversación continuó durante un buen rato."
    "Era extraño."
    "Nos habíamos declarado el dia antes del festival."
    "Y habíamos pasado prácticamente todo el festival juntos."
    "Y aún así, parecía que ninguno de los dos tenía demasiada prisa por hablar directamente de ello."
    "A decir verdad, no me sentía incómodo."
    "Simplemente había algo distinto entre nosotros."
    "Cada mensaje parecía tener un significado ligeramente diferente."
    "Cómo si ambos fuéramos conscientes de lo que había cambiado."
    "Pero ninguno quisiera señalarlo."

    mc "¿Sabes? Una vez escuché una frase de una película."
    mc "Creo que era una frase de “Good Will Hounding.”."

    s "Ah, ¿Sí?"

    mc "Seee... creo que era de esa."

    s "No la he visto."

    mc "Hmmm, yo tampoco la recuerdo demasiado bien."

    s "Pues algún día podemos verla juntos."

    mc "Jeje, Claro."

    s "¿De qué iba?"

    "Eh...."

    mc "De un chico muy inteligente, creo."

    s "¡Suena bien!"
    s "¿Y que decía?"

    mc "Algo sobre de que tendrás momentos malos, pero ellos te harán abrir los ojos a las cosas buenas que no estabas viendo."

    "Honestamente, no pensé demasiado en lo que acababa de escribir."
    "Para mí era solo una frase, aunque Sayori tardo un poco más en responder."

    s "Sí..."

    "Después escribió de nuevo."

    s "Tiene sentido."

    "Simplemente seguí mirando la pantalla."

    mc "¿Tú qué opinas?, es un poco cursi, ¿no lo crees?"

    s "Un poquito."

    "..."

    mc "Sabía que dirías eso."

    "Está vez, ella tardó un poquito más."
    "Pero el mensaje apareció finalmente."

    s "Creo que voy a salir un rato."

    "Fruncí el ceño."

    mc "¿Ahora?"

    s "Sí, necesito aire."

    mc "¿Todo bien?"

    "La respuesta llegó casi inmediatamente."

    s "Sí :D"

    "Volví a mirar la pantalla."
    "Algo en ese mensaje me hizo dudar."
    "Pero no sé exactamente qué."
    "Era el mismo emoticono, y la misma forma de escribir se siempre."
    "Pero juro por mi madre que había algo... quizá estaba imaginándolo."

    mc "Vale... si necesitas algo, avísame escribiéndome con tú celular."

    s "Lo haré..."

    "Y entonces, dejo de responder."
    "Me quedé mirando la conversación unos segundos, quizá había dicho algo que no debía."
    "No sé qué podría haber sido, pero aquella frase..."
    "Tal vez toque un tema que no debí tocar."
    "No pude darle más vueltas, escuché unos golpes en la puerta."
    "Me levante, todavía confuso."

    scene bg living at night_ambient_flicker
    with wipeleft_scene

    mc "¿Quién podría ser?"

    "Cuando abrí, Sayori estaba ahí, ella sonreía... Una sonrisa perfectamente normal."

    show sayori 2bq zorder 2 at t11
    s "¡Holis!"

    mc "¿Sayori?"

    s 1ba "Sip."

    show sayori 1by zorder 2 at s11

    "Ella se encoje de hombros."

    s "Pensé que podríamos dar una vuelta."

    "La mire durante unos segundos."

    mc "¿Ahora?"

    show sayori 1bs zorder 2 at h11
    s "¿Por qué no?"

    "Su sonrisa se hace más grande."

    s 2ba "Hace buen tiempo."

    "Parece que no ha ocurrido nada..."
    "Pero no puedo dejar de pensar en esa conversación."

    mc "Vale..."

    "Sayori se aparto un poco de la puerta."

    show sayori 4ba zorder 3 at h11
    s "¡Entonces vamos!"

    mc "¿A dónde?"

    s 1bl "No sé, podemos decidirlo por el camino."

    mc "Sayori... se honesta."
    show sayori 1bl zorder 2 at s11
    mc "No tienes ningún plan, ¿Verdad?"

    s 3bl "¡Claro que tengo un plan!"

    mc "¿Cuál?"

    show sayori 4bq zorder 2 at t11
    s "Salir."

    mc "Eso no es un plan, tontita."

    s 2ba "Jajaja, Entonces podemos iniciar por ahí, ¿de acuerdo?"

    mc "Que podemos hacer, Adelante."

    show sayori at rhide

    hide sayori
    pause 0.1
    scene bg house at night_ambient_flicker
    with wipeleft_scene

    "Cerré la puerta detrás de mí y salí con ella."

    scene bg residential_day at night_ambient_flicker
    with dissolve_cg

    "Durante un rato caminamos por las calles, ya oscurecidas por la hora."
    "Contabamos algunos chistes entre nosotros, hasta que doblamos por un callejón algo iluminado."

    show sayori 3be zorder 2 at l11
    s "Ah, espera."

    mc "¿Qué pasa?"

    s 1ba "Quiero enseñarte algo."

    show sayori 1ba zorder 2 at thide

    hide sayori

    "Entonces, Sayori me llevo a una pared junto a uno de los edificios."
    "Había estado allí durante el festival, aunque no le había prestado demasiada atención."
    "Era un gran panel lleno de papeles escritos a mano."
    "En la parte superior había un título:"
    "COSAS QUE QUIERO HACER DESPUÉS DE SALIR DE LA PREPARATORIA"

    mc "¿Ya lo conocías?"

    s "Sí, lo vi hace unas semanas, aunque antes no habían tantos papeles."

    "Juntos, empezamos a leer algunas de las respuestas."
    "Viajar a otro país."
    "Aprender a tocar la guitarra."
    "Viajar a Europa."
    "Aprender a cocinar algo que no sean fideos instantáneos."
    "Sayori señaló este último.*"

    show sayori 2bd zorder 0 at t11
    s "Ese me gusta."

    mc "¿Por qué?"

    s "Porque me parece realista."

    mc "Es verdad, olvidé que tú tampoco sabes cocinar."

    s 5bd "¡Oye! ¡S-sé hacer cosas!"

    mc "¿Cómo cuáles?"

    s 5bc "...Cosas..."

    mc "Respuesta errónea."

    show sayori 1bq zorder 2 at t11

    "Entonces, ella suelta una risa."

    s "¡No importa!"

    "Al lado del panel, había varios papeles y bolígrafos."
    "Sayori tomo uno."

    s 2bc "Podemos escribir algo."

    show sayori 2bb
    mc "¿Ahora?"

    s 4bd "Sí."

    mc "¿Qué se supone que tengo que poner?"

    s 2ba "Algo que quieras hacer después de graduarte."

    mc "Eso es demasiado amplio…"

    s 2bq "¡Esa es la gracia!"

    show sayori 1by

    "Sayori se quedó mirando el papel."
    "Y por primera vez desde que habíamos salido, dejó de bromear."

    show sayori 1bo

    "Ella se quedó pensando por unos segundos, y empezó a escribir."
    "Yo, decidí tratar de mirar por encima de su hombro."

    s 3bh "¡No mires!"

    mc "Solo tenía curiosidad."

    s 3ba "La curiosidad mato al gato, ¿Recuerdas?"

    "Dice Sayori en un tono que no suena amenazante en absoluto."

    mc "¿Qué has puesto?"

    s 4bq "Bueno, ahora sí puedes mirar."

    "Ella me pasa el papel doblado."

    s 3bd "Quiero que lo leas."

    mc "Espera, antes de eso…"

    "Cogí otro papel, y escribí el mío."
    "Termine de escribir, y Sayori, al igual que yo, intentó mirar."

    s "¿Qué has puesto?"

    "Le extiendo mi papel y ella lo toma"

    mc "Quiero que ambos leamos el del otro."

    s "Oh, suena bien…"

    "Sayori sonríe suavemente."
    "Ella finalmente lee mi papel."

    mc "¿Y?"

    s "Es bonito."

    mc "¿Solo bonito?"

    s "Sip."

    mc "Honestamente esperaba algo más."

    s "Jaja, no te preocupes [player], es algo lindo de tu parte que hayas compartido esto conmigo…"

    "Tras decir esto, siento que un calor recorre mi pecho mientras mis mejillas se tiñen de rojo."
    "Sayori lo nota, pero parece no querer meterse conmigo por eso ahora."
    "Ella sonrió otra vez, y señaló mi papel."
    "¿De verdad quieres eso?"
    "Yo también termino sonriendo."

    mc "Supongo que sí."

    s "¡Entonces yo también!"

    mc "¿Uh? ¿Tú también qué?"

    "Sayori lanza una última mirada a mi papel, antes de devolverlo, aún con su enigmática sonrisa."

    s "No es nada."

    "Decidí no insistir más, en cambio, mire finalmente lo que había escrito:"
    "Ver qué clase de persona terminó siendo."
    "Me quede algunos segundos en silencio."

    mc "Este es bastante bueno."

    s "¿Lo es?"

    mc "Lo es…"

    "Sayori volvió a mirar el panel."

    s "Hay tantas cosas que todavía no sabemos…"

    mc "Supongo que sí."

    s "Podemos descubrirlas después."

    mc "¿Después de graduarnos?"

    s "Sí..."

    "Ella se giro hacía mí con una sonrisa."

    s "Tenemos tiempo."

    "Me quede mirándola fijamente."

    mc "¿Y ahora qué?"

    "Sayori se mete las manos en los bolsillos."

    s "¡Ahora podemos buscar algo para comer!"

    mc "Debí saber que acabaríamos hablando de comida."

    s "Jeje, sé que nada de mí puede sorprenderte."

    mc "A veces creo que tienes un segundo estomago o algo así."

    "Y así, pasamos el resto del tiempo juntos."

    # Se corta la escena.
    # Pasamos a la habitación de MC, al día siguiente:

    "Amanecí un sábado."
    "Después de cenar en un sitio sencillo con Sayori, se hizo bastante tarde."
    "Ninguno de los dos dijo nada al respecto."
    "Cuando llegamos a casa y ella se quedó mirando el reloj."
    "Su expresión decía que ella ya sabía que era demasiado tarde como para volver sola a su casa."
    "Así que simplemente se quedó."
    "Yo le presté una camiseta vieja y también una manta extra."
    "Y sin mucho drama, acabó durmiendo en mi cama."
    "Yo me acomodé al borde."
    "Lo más lejos posible para no invadir su espacio, o al menos eso intenté..."
    "Cuando abrí los ojos, la luz de la mañana entraba suave por la ventana."
    "Sayori seguía profundamente dormida a mi lado."
    "Con el pelo revuelto y una expresión completamente relajada."
    "Dormía como un bebé... o como una marmota."
    "Aunque mejor dicho... Una marmota bebé."
    "Me quede mirándola más, era tan extraño verla así, tan quieta."
    "Sobretodo cuando recuerdo que está en movimiento constante, hablando o riendo, o quizás arrastrándome a alguna idea absurda."
    "Ahora solo podía escuchar su respiración densa y pausada, sin preocupaciones visibles."
    "En mi infinita amabilidad, decidí no despertarla."
    "Me levanté con cuidado, me puse una camiseta y bajé a la cocina."
    "Por alguna razón me apetecía hacer algo, y no era solo para mí."
    "Abrí la nevera, revisé lo que había y empecé a preparar el desayuno."
    "Tostadas, un par de huevos con fruta que no estuviese demasiado madura y café."
    "Nada sofisticado, pero al menos olía bastante bien."
    "Seee, estoy satisfecho..."
    "Mientras cocinaba, me dí cuenta de que estaba... bien."
    "Me sentía menos apagado, cómo si un interruptor dentro de mí se hubiese encendido después de estos días."
    "La verdad es que no recuerdo haber consumido drogas, pero me siento bastante más ligero de lo normal."
    "Y como era de esperarse, el olor de la comida hizo su trabajo."
    "Escuche pasos suaves, y al girarme."
    "Vi a Sayori asomarse por la puerta de la cocina."
    "Sus ojos seguían medio cerrados y su pelo era un auténtico desastre."
    "Llevaba mi camiseta, la cual le quedaba bastante grande."
    "Mientras se frotaba un ojo con su mano."

    s "Huele bien..."

    mc "Buenos días, Sayori. Parece que se te han pegado las sábanas."

    "Ella se acerco un poquito más, apoyándose en la encimera mientras yo terminaba de servir los platos."
    "Me miro por un breve momento, como si se diera cuenta de algo."

    s "¿De verdad eres [player]?"

    mc "¿Cómo?"

    s "Simplemente parece que de verdad estás aquí."

    "Me quedé quieto un momento, removiendo el café con la cuchara."
    "Sonrío mientras miro tranquilamente a Sayori."

    mc "¿Eso es un cumplido?"

    s "Un cumplido, creo…"

    "Sonríe un poco, aún somnolienta, pero despertando más."

    s "Parece como si... no sé ¿acaso te ha sentado bien todo esto?"

    "Me tomé mi tiempo para procesar la pregunta."
    "Le pase un plato y me senté frente a ella."

    mc "Tal vez."

    "Ella tomo un bocado, y cerró los ojos, disfrutando."

    s "Hmmm~ Eshta bueno."

    "Yo también tomo un bocado."

    mc "¿A qué shi~?"

    "Después de masticar, trago la comida de una vez."

    mc "Supongo que pasar tiempo contigo no es tan malo."

    s "Qué detallista eres, [player]."

    mc "Solo callate y come antes de que la comida se ponga fría."

    "Sayori y yo decidimos seguir comiendo tranquilamente."
    "Creo que este va a ser un buen fin de semana."

    # Se corta la escena.

    "Lunes."
    "Me desperté más temprano de lo normal. No sabía muy bien por qué.. O tal vez sí."
    "Desde el fin de semana con Sayori, mis mañanas se sentían aunque sea un poco distintas."
    "Me sentía más ligero, como si estos días con Sayori hubiesen cambiado algo en mí."
    "Las clases iniciaron sin nada especial."
    "Natsuki me lanzó un par de miradas raras en el pasillo."
    "Yuri me saludo con su usual “hola” callado."
    "Y Monika me recordó que en el club íbamos a organizar los materiales para la próxima actividad."
    "En el descanso, Sayori me encontró y me habló de un sueño absurdo que había tenido, riéndose de si misma como siempre."
    "Todo parecía en orden."
    "Demasiado en orden."
    "Cuando llegamos al club, Monika tenía una lista en la mano."

    m "Okay, ¡todo el mundo!"

    "Monika empieza a hablar en tono práctico."

    m "Necesitamos papel de colores, cinta un par de cartulinas más... y probablemente también necesitemos marcadores."
    m "El presupuesto del club no es exactamente grande, así que tendremos que organizarnos."

    "Natsuki miraba la lista con el celo fruncido."
    "Parecía estar sumando precios en voz baja, su postura era bastante tensa."
    "Sayori, estaba se gada a su lado."
    "Y se dio cuenta al momento."
    "Se inclinó hacia ella con esa naturalidad habitual."

    s "¿Te preocupa algo?"

    n "¿Eh?"

    "Natsuki levanta la mirada."

    n "No..."

    s "Oh, ¿Estás segura?"

    n "Sí..."

    s "Lo digo porque estás haciendo esa cara."

    "Natsuki suspira con frustración, parecía no tener mucha paciencia hoy"

    n "¿De qué cara estás hablando?"

    s "La que usas cuando piensas mucho en algo."

    n "No estoy pensando mucho en nada..."

    s "Jeje~, sí lo estás haciendo."

    n "¡Qué no!"

    "Sayori parpadeo un poco y luego sonrió nuevamente."

    s "Vale."

    "Natsuki se quedó callada, aún más incómoda."
    "Volvió a mirar la lista."

    n "Son bastantes cosas…"

    m "No te preocupes demasiado, podríamos comprarlo poco a poco."
    m "Incluso podríamos reutilizar parte del material del festival."

    "Dice Monika en su habitual tono pacífico."

    n "Aun así..."

    "Natsuki suspira nuevamente."

    n "Probablemente el dinero no va a alcanzar."

    "Sayori inclinó la cabeza."

    s "¿Cuánto falta?"

    n "No te debería importar…"

    s "Pero si falta poco…"

    n "Sayori."

    "El tono de Natsuki provocó que Sayori guardara silencio por un segundo."
    "Yo las observaba desde el otro lado del aula."
    "Definitivamente pude notar que había algo que estaba mal."
    "Lejos del presupuesto, Natsuki parecía estar más cansada de lo habitual."
    "Sayori volvió a mirar los números."

    s "Yo podría poner una parte."

    "Natsuki se quedó quieta."

    n "¿Q-qué?"

    s "Dinero, podría poner un poco para que no tengamos que preocuparnos tanto."

    n "No."

    s "No pasa nada."

    n "He dicho que no…"

    s "Natsuki, de verdad, no me importa…"

    n "¡Pues a mí sí!"

    "Sayori dejó de sonreír un momento."

    s "Yo… únicamente trataba de ayudar."

    n "Ya lo sé."

    "Pese a eso, Natsuki seguía intranquila."
    "Y Sayori la miraba en silencio."

    s "Entonces... ¿Por qué estás tan enfadada..?"

    "Natsuki apretó el papel entre sus dedos."

    n "Porque no necesito que me ayudes…"

    s "Natsuki, solo dije que podía poner un poco."

    n "¿No será porque te doy lástima?"

    "El aula quedó en silencio."
    "Sayori tardo en responder, su expresión mostro una mayor confusión."

    s "¿Eh? ¡Claro que no, Natsuki!"
    s "No quise hacerte sentir mal, yo solo…"

    n "¿Entonces que es?"

    s "Es porque somos amigas."

    n "No por ser amigas significa que debes ayudar en todo."

    s "Solo quería ayudar al club…"

    n "Je, claro…"

    "Natsuki soltó una risa seca, sin humor."

    n "Siempre haces lo mismo."

    mc "Natsuki..."

    "Sin embargo, Natsuki ni siquiera me miro."

    n "Siempre tienes que arreglarlo todo. Que todo tiene que estar bien contigo..."
    n "Si alguien está deprimido, simplemente sonríes. O si alguien tiene un problema, le dices que “todo estará bien”."
    n "O si algo no sale bien... intentas solucionarlo siempre."

    "Sayori permaneció completamente inmóvil."

    n "Pero no siempre funciona..."
    n "No todo se puede arreglar con una sonrisa, Sayori."
    n "No puedes ir por ahí actuando como si todo fuera fácil... ¡porque no lo es!"

    "Sayori bajo la mirada lentamente, Natsuki pareció darse cuenta de lo que salía de su boca."
    "Su expresión se suavizó por un momento."

    n "Yo..."

    "Pero el estrés podía más."

    n "¡No necesito que me tengas lástima!"

    "Sayori levantó la mirada, aún bastante relajada."

    s "Vale..."

    n "Sayori, yo no..."

    s "Está bien, Natsuki."

    "La sonrisa de Sayori ya no era la de antes, era más pequeña y educada."

    s "No pasa nada."

    n "Sí que pasa, solo quería decir qu-"

    s "Ya entendí."

    "Sayori simplemente se levantó, recogió su mochila sin prisas."
    "Se movia de forma bastante cuidadosa."

    y "Sayori... no tienes qué irte, podemos hablarlo calmadamente."

    "Natsuki, dándose cuenta de lo que había dicho, intento detenerla de igual modo."

    n "Espera, no... no era para tanto. Solo..."

    "Sayori se colgó la mochila."

    s "Natsuki."
    s "Ya dije que no pasa nada."

    m "Sayori, quédate, por favor."

    "Yuri asintió, y casi en un susurro dijo:"

    y "No te vayas así..."

    "Sayori las miro a todas un momento, después hizo una pequeña inclinación de cabeza."
    "Es que usaba cuando quería cortar una conversación sin pelear."

    s "Estoy bien, de verdad..."

    "Y entonces salió."
    "La puerta se cerró con un clic suave."
    "El silencio que dejó fue bastante pesado en el aula."
    "Yo me quedé mirando el sitio donde había estado sentada."
    "Natsuki apretaba los dientes y estaba cabizbaja."
    "Monika se llevó una mano a la sien."
    "Yuri apretaba el borde de su libro con más fuerza de lo normal."
    "Ninguno había conseguido detenerla."
    "Nos quedamos en silencio."
    "La puerta todavía estaba cerrada, pero ninguno de nosotros parecía saber que hacer con el silencio había dejado Sayori."

    mc "¿Natsuki...?"

    "Natsuki no respondió rápidamente, seguía bastante tensa."

    mc "Creo que te pasaste..."

    n "Lo sé..."
    n "¿Pero acaso lo que he dicho es mentira?"

    m "Hmmm, Natsuki, si estabas enojada, igualmente podrías haberle hablado de otra manera."

    "Monika se acerco un poco."

    n "Que sí..."

    "Yuri, tímidamente, se pone delante de nosotros para decir algo."

    y "Creo que... todos pusimos ver qué estás pasando por algo ahora mismo... ¿Estoy en lo correcto o...?"

    "Natsuki levantó la mirada hacia Yuri."

    n "¿Cómo?"

    y "Hoy te ves... ya sabes, ¿Más tensa?"
    y "Y cuando viste el precio de los materiales, parecías preocupada."

    "Natsuki volvió a bajar la mirada."

    n "Mi papá perdió su trabajo."

    "El aula se quedó en silencio nuevamente."

    mc "¿Qué?"

    "Intento procesar está información lo mejor posible."

    n "Hace unos días..."

    "Se encogió un poco de hombros, tratando de restarle la mayor importancia posible."

    n "Fue despedido, y no ha podido conseguir otro trabajo."

    m "Natsuki... No tenías porque ocultarnoslo."

    n "¡Sí tenía!"
    n "Yo... solo... no quería que nadie empezara a tratarme diferente por ello."

    "La voz de Natsuki parecía ahora más cansada que enfadada."

    n "En casa estamos intentando arreglarnoslas... tenemos que pagar las cosas de siempre, comprar comida, las facturas..."
    n "Y luego llego aquí y veo que hay que comprar un montón de cosas para una actividad..."

    "Ella observa la lista que había dejado sobre la mesa."

    n "Y sí, estoy... preocupada."

    mc "Natsuki, lamento mucho todo esto, pero concuerdo con Monika en qué podrías habérnoslo dicho."

    n "¿Qué habría cambiado?"
    n "¿Qué todos me dijeran que no me preocupara por esto?"
    n "¿Qué me dijeran que todo va a salir bien?"

    "Natsuki frunció en ceño."

    n "Y eso es lo que más me fastidia de Sayori…"

    "Monika, Yuri y yo intercambiamos miradas, los tres estamos preocupados."

    n "Siempre dice que vamos a encontrar una manera..."
    n "Y que “todo saldrá bien”."
    n "Yo sé que lo hace porque quiere ayudar, pero a veces simplemente quisiera que entendiera de una vez."
    n "Que entendiera que no todo se arregla solo por creer que todo irá sobre ruedas."

    mc "Entiendo."

    n "¿Ahora entienden por qué dije lo que dije?"

    mc "Sí..."
    mc "Pero... yo sé la clase de persona que es Sayori..."

    n "..."

    mc "Y si hay algo que te puedo asegurar, es que no es del tipo de persona que querría hacerte sentir menos por algo que no es culpa tuya."
    mc "Probablemente solo buscaba ayudarte."

    n "Sí..."
    n "Pero ese es el problema."

    mc "¿El problema?"

    n "Que sé que no lo hizo con mala intención."
    n "Yo sé que solo intentaba hacerme sentir más tranquila."
    n "Pero estaba tan harta de todo que cuando empezó a hablar de poner dinero para los materiales y ayudarme..."

    "Suspiro."

    n "Sentí que me estaba teniendo lástima."

    m "¿Y por eso explotaste de esa manera?"

    n "Sí..."

    "Se hizo un breve silencio."

    n "Pero eso no significa que me arrepienta de todo lo que he dicho o pienso..."
    n "Sigo pensando que Sayori quiere solucionarlo todo con ese optimismo excesivo."
    n "Y seguiré pensando que no siempre es necesario."
    n "Solo..."

    "Se tensa un poco al recordar lo que dijo."

    n "No tuve que decírselo de esa manera..."

    mc "Natsuki, yo... Creo que ahora veo esto de una forma distinta..."

    n "Lo sé."

    y "Creo que Sayori también entendera que estabas molesta."
    y "Pero seguramente le hizo sentir mal..."

    "Natsuki cerró brevemente los ojos."

    n "Ya me di cuenta."

    m "Creo que solo deberíamos darle más espacio y tiempo."

    mc "Sí..."

    "Miré hacia la puerta."

    mc "Pero no quiero dejarla sola, ni me sentiría tranquilo conmigo mismo..."

    n "..."
    n "Ve."

    mc "¿Eh?"
    mc "¿Estás segura? ¿crees que debería?"

    n "Sí."

    "Natsuki levantó la mirada hacia mí."

    n "Ve a buscarla."
    n "Y dile que..."
    n "Dile que lo siento..."

    "Le soy una sonrisa pequeña a Natsuki."

    mc "Lo haré..."
    mc "Se lo diré."

    n "¡P-pero no le vayas a decir que estaba totalmente equivocada y que me arrepiento de todo!"

    "Parece que ha vuelto, aunque sea por un momento, la Natsuki de siempre."

    mc "Jeje, no te preocupes, no lo haré..."

    n "Bien."
    n "Porque sigo pensando lo mismo..."

    mc "Sí sí, ya me quedo claro."

    n "Idiota."

    "Me levante de mi asiento y tomé mi mochila."

    m "[player]."

    "Me volteé a ver a Monika antes de llegar a la puerta."

    m "Ten cuidado con ella, por favor."

    mc "Lo tendré..."

    y "Por favor, asegúrate de que ella esté bien..."

    "Dice Yuri con su casual tono bajo."
    "Hago un gesto de aprobación."
    "Mire una ultima vez al aula."
    "Y entonces salí..."
    "Tenía que ir donde estaba ella."
    "Salí del aula intentando no correr."
    "Ya que no tenía ni idea de que le iba a decir cuando la viese."
    "Y pensé que caminar más lento me ayudaría a pensar en ello."
    "Sayori había salido unos minutos antes, así que probablemente ya estaría llegando a casa."
    "El camino de me hizo más corto de lo normal, y para cuando llegué, me quedé parado en la puerta de su casa."
    "Mire la puerta, levante la mano... y luego sentí como si se bajara sola."

    mc "¿Debería tocar?"

    "*suspiro*"
    "Al final podía quedarme ahí todo el día... o.... Simplemente entrar, pese a que pudiese enojarse conmigo por entrar."

    mc "¿Sayori?"

    "No hubo respuesta, entré con mucho cuidado y cerré detrás de mí, todo parecía demasiado tranquilo."
    "Avancé un poco y la vi, ella estaba sentada en el sofá, inclinada hacia adelante."
    "Los brazos apoyados sobre sus piernas."
    "La mochila olvidada a un lado."
    "Parecía estar más cansada que otra cosa."
    "Mejor dicho, es como si toda su energía para el resto del día se hubiese agotado."

    mc "Hola."

    s "¿[player]?"

    mc "Hola otra vez..."

    s "¿Qué estás haciendo aquí?"

    mc "Quise venir a verte."

    s "¿Hasta aquí?"

    mc "Sip."

    s "Debí saberlo."

    mc "Sayori..."

    s "Vale, vale..."

    "Intento sonreír, pero era una sonrisa pequeña y no la de cuando estaba realmente contenta."

    s "Bueno, te conozco, así que creo que esto tampoco se me hace tan raro de tu parte."

    "Sayori se hizo a un lado en el sofá, y palmeo un lugar al lado suyo."

    s "Sientate..."

    "Me senté junto a ella."
    "Durante unos segundos, no dijimos nada."
    "La mire de reojo, seguía con esa expresión de agotamiento."

    mc "¿Estás bien?"

    s "Es la pregunta que más me esperaba de ti."

    mc "Es que últimamente parece que siempre tengo que hacértela."

    s "Eres bastante considerado."

    mc "Hablo en serio..."

    s "Jaja, yo también."

    "Sonrió un poco, está vez parecía más auténtica su sonrisa."

    mc "Natsuki está arrepentida."

    "Su sonrisa se le bajó un poco."

    s "¿Lo está?"

    mc "Sí."

    s "¿Te dijo algo?"

    mc "Ella me pidió que te dijera cómo se siente."

    "Sayori bajó la mirada."

    s "Ya..."

    mc "Ella dijo que no quiso decirlo de esa manera..."

    s "¿Entonces que quiso decir?"

    mc "Simplemente creo que estaba muy estresada."

    s "¿Es por los materiales?"

    mc "Bueno, en parte..."

    s "¿Hay algo más? ¿Qué pasó?"

    "Me quede callado un momento, sentía incomodad, ya que Natsuki no quería que nadie más supiera de esto."
    "Pero pensé que era bueno que Sayori lo supiese."

    mc "Su padre perdió su trabajo hace unos pocos días..."

    "Sayori me miro fijamente."

    s "¿Qué?"

    mc "Lo despidieron."

    s "No sabía nada de nada..."

    mc "Ella tampoco quiso que nadie lo supiera."

    s "Oh..."

    "Sayori se quedó procesando esa información, mirando al suelo."

    s "¿Entonces por eso se encontraba de esa manera?"

    mc "Sí."

    s "Y cuando le ofrecí poner dinero..."

    mc "Ella sintió que le tenías lástima."

    s "Yo no..."

    "Ella se detiene."

    s "Yo no quise hacer eso."

    mc "Lo sé..."

    s "Solo quise ayudar."

    mc "También lo sé."

    "Sayori se abrazo un poco a su misma."

    s "Cielos, ahora me siento un poco mal."

    mc "No tienes que perdonarla pronto si no quieres, es mejor que te tomes tu tiempo."

    s "Lo sé."
    s "No voy a pretender como si no hubiera pasado nada..."
    s "Pero me alegro de saber qué estaba pasando."

    mc "¿Te encuentras mejor?"

    s "Un poquito."

    mc "¿Eso significa que puedo intentar animarte?"

    s "Estas en tu derecho de intentarlo."

    mc "¿Y que pasa si fracaso?"

    s "Tendrás que intentarlo nuevamente..."

    mc "¿Y si fracaso por segunda vez?"

    s "¡Tendrás que comprarme comida!"
    s "Soy una chica bastante exigente..."

    "Solte una carcajada, seguido de ella."
    "Durante un rato, hablamos de cualquier cosa menos de lo ocurrido."
    "De una profesora, de una película, del club y cualquier tontería que hiciera que nuestro tiempo juntos fuese menos pesado."
    "Y funcionó, un poco..."
    "Después de un rato parecía más relajada, pero todavía había algo en su cara, que no desaparecía del todo."

    mc "Sayori."

    s "¿mmm?"

    mc "¿Estás enfadada?"

    "Esta vez no sonrió."

    s "Sí..."

    "La respuesta fue bastante más directa de lo que esperaba."

    s "Estoy enfadada, y mucho."

    "Miro hacia el techo."

    s "Porque soy como cualquier persona, no soy una muñeca con pulso, [player]."

    "Su tono no era algo, muchísimo menos agresivo."
    "Pero era firme."

    s "Ahora ya sé porque Natsuki estaba así, entiendo un poco mejor lo que pasó en realidad."
    s "Entiendo que esté preocupada, incluso puedo entender que no quisiera que le tuviese lástima."
    s "También sé que no todo de mí debe agradarle."

    "Respiro hondo."

    s "Pero eso no significa que deje de dolerme lo que me dijo."

    mc "Comprendo..."

    s "Estoy enfadada, y me siento mal... Pero eso no significa que eso no esté bien."

    "Sayori me mira directamente a los ojos."

    s "Tampoco voy a hacerme la loca y olvidar lo que me dijo solo porque sé que estaba pasando por algo o porque es mi amiga."

    mc "Y no tienes por qué hacerlo."

    s "¿Pero sabes? Eso no significa que deba a tratar a Natsuki como si fuera una basura."

    "Su expresión se endurece un poco más."

    s "No planeo humillarla, y mucho menos devolverle el golpe."
    s "No porque este enfadada significa que debo convertirme en una bravucona..."

    mc "Pienso que eso dice bastante de ti."

    s "Nop."

    "Ella niega con la cabeza ante lo que he dicho."

    s "Simplemente no busco rebajarme a mí misma."

    "Me mantuve en silencio ante las palabras de Sayori"

    s "Lo que dijo estuvo mal, y en parte entiendo por qué lo dijo."

    "Yo solo asiento."

    s "Además..."

    "Su expresión se suavizó."

    s "Jamás voy a dejar de poder enfadarme."

    mc "Me alegra de que puedas hacerlo..."

    "Ella me mira ligeramente confusa."

    s "¿Enfadarme contigo?"

    mc "Nope."
    mc "El hecho de que sepas contarme todo esto."

    "Sayori me miro por unos segundos, y posteriormente apoyo su cabeza sobre mi hombro, dejándose caer. Claramente aún sigue agotada."

    s "Gracias por venir..."

    mc "No tienes que agradecerme por eso."

    s "Sí tengo."

    mc "¿Hmmm? ¿Por qué?"

    s "Porque sin ti, podría haberme quedado sola pensando demasiado..."

    "Empece a sentir un calorcito en mi pecho, sentí como mis mejillas se enrojecían."
    "Y finalmente, decidí simplemente quedarme aquí con ella."
    "Quizá eso es lo que realmente necesitamos..."

    # Se corta la escena, pasamos al día siguiente:

    "Las clases pasaron sin nada especialmente memorable."
    "Los profesores solo hablaban de cosas que olvidaríamos antes de llegar a casa."
    "Durante el descanso, Sayori parecía haber vuelto a su humor habitual, riéndose como si nada."
    "Pero ambos sabíamos que lo de ayer no había desaparecido."
    "Y no era algo fácil de borrar por solo una noche."
    "Durante el recreo, se acercó a mí inmediatamente al encontrarme frente a la multitud de estudiantes."

    s "Hola."

    mc "Hola."

    s "¿Dormiste bien?"

    mc "Más o menos."

    s "Seee, yo tampoco."

    mc "Ya veo... ¿Tienes algo que ver con lo de ayer?"

    "Sayori permaneció callada, mirando hacia el suelo, claramente pensativa."

    s "Un poco..."

    mc "Dejame adivinar, ¿Sigues molesta?"

    s "Algo así."

    "Lo dijo de forma sorpresivamente directa."

    s "Aunque me parece que ya no tanto como ayer."

    mc "Eso está bastante bien."

    s "Seguramente…"

    "Sayori metió sus manos en sus bolsillos mientras su expresión demostraba que estaba pensando y dándole muchas vueltas a algo."

    s "Estuve pensando en Natsuki."

    mc "¿Te aparece hablar con ella?"

    s "No lo sé... Yo..."
    s "Una parte de mi quiere, pero la otra parte de mi quiere que lo deje pasar y ya..."

    mc "¿A qué parte creés que deberías escuchar?"

    s "No tengo la menor idea."

    mc "Si quieres podemos esperar."

    s "¿Esperar? ¿Esperar el qué?"

    mc "A que sepas que le puedes decir."

    "Sayori me mira de reojo con una sonrisa medio cansada."

    s "Eres bastante paciente cuando quieres..."

    mc "No te acostumbres."

    s "Lo único que quiero es que esto no se quede así..."

    mc "¿Por?"

    s "Porque ella es mi amiga de todos modos, incluso cuando estoy enfadada con ella."
    s "Quizás debería hablar con ella."

    mc "Cuando quieras, siempre puedes contar con mi apoyo."

    "Sayori me mira fijamente a los ojos."

    s "¿Vas a estar ahí?"

    mc "Síp."

    s "¿Incluso si se pone raro?"

    mc "No veo por qué no."

    "Sayori soltó una pequeña risa, aunque nerviosamente."

    s "¡Entonces está decidido!"

    mc "¡Venga!"

    "Cuando llegamos al club, el ambiente se notó algo distinto en seguida."
    "La luz solar entraba por las ventanas, iluminando el polvo que flotaba en el aire."
    "Monika estaba ordenando unos papeles en su escritorio."
    "Yuri tenía un libro abierto en la mesa."

    m "¡Ah! ¡[player], Sayori! Ya están aquí, justo a tiempo."

    s "Buenos días, Monika."
    s "Hmmmm... ¿Sabes dónde está Natsuki?"

    "Monika mira en dirección a Yuri, preparándose para decir algo."

    m "Ella... se fue hace un rato."
    m "Parecía bastante agotada... y algo desanimada."
    m "Probablemente solo quería descansar por hoy."

    y "No quiso quedarse... debe estar pasando por mucho."

    "Yuri se ve bastante preocupada..."
    "Monika intenta mantener su actitud de lideresa, pero también está algo tensa."
    "La sonrisa de Sayori se suaviza ante las palabras de Yuri y Monika."

    s "Oh..."

    m "¿Querías hablar con ella o algo así?"

    s "Sí, bueno..."
    s "No pasa nada, podré hacerlo otro día."

    "Monika se le quedó viendo a Sayori."

    m "Je... Seguro encontrarás el momento indicado."

    s "Por supuesto."

    "Sayori se acercó a una de las mesas y dejó su mochila."
    "Me quedé junto a la puerta."
    "Ahora que Natsuki no estaba, ya no tenemos tan claro qué es lo que vamos a hacer, por lo que veo..."
    "No tardé mucho en acercarme a Sayori."

    mc "¿Entonces?"
    mc "¿Nos quedamos?"

    "Sayori se quedó mirando el aula."

    s "Ni yo sé."
    s "Podemos esperar un poco si quieres."

    "Monika se pone delante de nosotros."

    m "No hace falta que se queden con nosotros."

    "Yuri, quien se había puesto de pie, se pone tímidamente al lado de Monika."

    y "Sí... supongo que Monika y yo podemos encargarnos nosotras mismas."

    mc "Ya veo."

    "Mi mirada se dirige a Sayori."

    mc "¿Qué dices, Sayori?"
    mc "¿Te apetece salir a hacer algo?"

    s "Hmmmm, ¿ahora?"

    mc "Sí, ya que hemos venido hasta aquí..."

    "Sayori se quedó pensando un segundo."

    s "No está de más dar una vuelta."

    mc "Seeeeh, me parece bien."
    mc "Pero entonces ya va siendo hora."

    "Sayori se despide de Monika y Yuri."

    m "¡Pásenlo bien!"

    mc "Eso intentaremos."

    "Salgo del aula seguido por Sayori."
    "Veamos qué podemos hacer ahora..."

    # Se corta la escena.
    scene black with dissolve_scene_full
    pause 1.5
    scene bg residential_day with dissolve_scene_full

    "Sayori caminaba a mi lado a mi misma velocidad."
    "De vez en cuando miraba algún escaparate o miraba algo que llamase su atención."

    mc "Bueno... creo que no ha ido como esperabas."

    s "¿Lo dices por lo de Natsuki, verdad?"

    mc "Sip."

    s "No pasa nada."
    s "No sabía si iba a querer hablar conmigo de todas formas."

    "Sayori se quedó mirando al infinito."

    s "No me gusta que estemos así."

    mc "Comprendo."

    s "No quiero ir detrás de ella todo el rato."
    s "Quizás debo darle algo de espacio. ¿O tú qué crees?"

    mc "Me parece razonable."

    s "Aunque... no quiero que piense que ya no me importa."

    mc "Ya..."

    "Seguimos caminando en silencio por varios segundos hasta romper el silencio."

    s "Por cierto, ¿qué se supone que vamos a hacer?"

    mc "No lo sé, ¿tú qué quieres?"

    s "Yo te he preguntado primero..."

    "Sayori se ríe muy suavemente."

    s "Hmmmm, ¿crees que podríamos ir hacia el centro?"

    mc "Vale."

    s "Sí, y de paso miramos algunas tiendas."

    mc "También."

    s "Aunque técnicamente yo no tengo que comprar nada."

    mc "Lo sé, pero podríamos ver qué tipo de cosas hay."
    mc "A lo mejor encontramos algo que nos gusta."

    "Miro en dirección a la calle que lleva hasta el centro de la ciudad."

    s "Bueno, ¿vamos entonces?"

    mc "Definitivamente."

    # Se corta la escena.

    "El camino hacia el centro estaba muy concurrido."
    "Había estudiantes paseando por el lugar, gente volvía de su trabajo y algún que otro niño caminaba con sus padres."
    "Sayori parecía más cómoda ahora que habíamos empezado a hablar de cosas banales."
    "Me contó que había jugado un simulador de citas bastante bueno hace ya un tiempo."
    "Terminamos discutiendo sobre cuál de los personajes era más insoportable."

    mc "Nah, sigo pensando que el protagonista era un imbécil."

    s "No lo es..."

    mc "Toma decisiones incoherentes durante toda la historia. ¿Qué quieres decir?"

    s "No lo hace por malicia, es algo bobo pero no tiene malas intenciones."

    "Ambos seguíamos platicando juntos hasta que llegamos a una esquina y Sayori se detuvo."

    s "Espera."

    mc "¿Qué pasa?"

    "Sayori señaló una tienda de artículos para el hogar."

    s "En verdad me apetece entrar."

    mc "Ah, ¿has visto algo?"

    s "Creo recordar que tienen una cosa que vi la semana pasada."

    mc "¿De qué se trata?"

    s "Un despertador..."

    mc "Sayori, no."

    s "Pero... tiene forma de gato."

    mc "Vas a tirar tu dinero a la basura."
    mc "No te despiertas por nada del mundo y mucho menos por un despertador."

    s "Hey, ¿pero podemos entrar o no?"

    mc "Como tú quieras."

    "Sayori entró a la tienda, seguida por mí."
    "En una de las estanterías había un pequeño despertador blanco con forma de gato. Tenía dos orejas puntiagudas, una expresión bastante inexpresiva y campanillas en la zona superior."
    "Sayori lo agarró con cuidado."

    s "Mira."

    mc "Lo estoy viendo."

    s "¿No crees que es muy bonito?"

    "Me quedé en silencio."
    "Mi respiración se contuvo mientras trataba de pensar en una respuesta que no delatara mi opinión real sobre el diseño del despertador."

    mc "Bueno... supongo que tiene lucecitas y es..."

    "Inmediatamente Sayori me interrumpió."

    s "Espera, creo que puedes cambiarle el sonido."

    mc "¿Eh? ¿Qué sonido hace?"

    s "Pues..."

    "Sayori pulsa un botón que estaba en la parte inferior del despertador."
    "E inmediatamente, el aparato emitió un ruido bastante desagradable..."

    mc "..."

    s "..."
    s "No es tan malo, ¿no?"

    "Sayori volvió a pulsar el botón para detenerlo."

    s "Probablemente ese sonido no..."

    mc "Oh, ¿y cuánto cuesta?"

    "Sayori buscó la etiqueta con la mirada."

    s "Un poco."

    mc "Ya, pero cuánto."

    "Sayori me mostró el precio."

    mc "¿Eh? Esto no es un poco."
    mc "Es carísimo."

    s "Seeeeh... ¿no lo compensa, verdad?"

    mc "Puedes encontrar despertadores normales por mucho menos."
    mc "Aunque siendo realistas, no te vas a levantar con nada."

    s "Bueno..."

    mc "Sayori, el día del festival te llamé varias veces y no contestaste."
    mc "No creo que comprar otro despertador vaya a solucionar nada."

    s "¿Sabes qué?"

    "Sayori se quedó mirando el precio y el aparato."

    s "Probablemente tienes razón."
    s "Quizá otro día..."

    "¿Por qué de la nada me siento orgulloso de ella?"
    "¿Sayori está tomando decisiones financieras responsables?"
    "De todos modos, la miro directamente a los ojos."

    mc "Hiciste lo correcto, Sayori."

    "Salimos de la tienda juntos."
    "Una vez estuvimos fuera, Sayori parecía un poco pensativa."

    s "Pienso que habría quedado lindo en mi habitación."

    mc "Habría quedado debajo de tu cama."

    "Sayori se ríe ante lo dicho por mí."

    s "¿De verdad siempre piensas ese tipo de cosas de mí?"

    mc "Hmmmmm..."
    mc "¿Sí?"

    s "Jejeje, no exageres tanto."

    mc "Hasta estoy siendo amable, ¿de qué estás hablando?"

    "Solté una carcajada mientras ambos seguíamos caminando por el centro."
    "Un poco más adelante encontramos una cafetería."
    "No destacaba por ser precisamente elegante, pero no parecía demasiado llena."
    "Por tanto llamó nuestra atención... especialmente la de Sayori."

    mc "¿Te apetece entrar?"

    s "¡Sííí~!"

    # El escenario cambia al interior del lugar.

    "Sin esperar más, entramos a pedir algo..."
    "Sayori eligió una bebida fría y una porción de pastel. Yo pedí un café con leche y un sándwich."
    "Nos sentamos a una de las varias mesas junto a los ventanales."
    "Nos limitamos a degustar de lo que habíamos pedido durante unos minutos."

    mc "¿Te gusta?"

    s "Sí que me gusta."

    mc "¿De verdad?"

    s "Supongo que es un poco empalagosa..."
    s "Pero no pasa nada, está buena."

    "Ella comió otro poco mientras yo le daba un nuevo bocado a mi sándwich."

    mc "¿Te acuerdas de cuánto intentamos hacer una tarta?"
    mc "Esa que parecía una piedra y que hiciste por mi cumpleaños."

    "Sayori parecía atragantarse al escuchar eso."

    s "Ah."

    "Se me quedó mirando fijamente."
    "Aquello parecía algo que quería olvidar."

    s "¿De verdad te parecía una piedra?"
    s "Pensé que le había faltado azúcar... Jejeje."

    mc "¿Solo azúcar?"

    s "No tenía tan mala pinta."

    mc "Tenía buen aspecto antes de meterla en el horno."

    "Sayori parecía recordar algo."

    s "De hecho, creo que todavía tengo la receta."

    mc "No la vuelvas a utilizar..."

    s "Hey, podríamos intentarlo de nuevo."

    mc "¿Para qué?"

    s "Para ver si sale bien esta vez."
    s "¿No te interesa?"

    mc "¿Y si sale igual?"

    s "Te hornearé esa receta para hacerte perder el tiempo. ¿Es un trato justo?"

    mc "Jejeje... Totalmente, Sayori."

    "Tragué un sorbo de mi café con leche."

    mc "Por cierto."
    mc "¿Qué tal llevas el trabajo de literatura?"

    s "Yo... no he empezado aún."

    mc "¿Lo dices en serio?"

    s "Seeeh, pero creo que lo tendré controlado."

    "Ya conozco lo que significa eso..."

    mc "Sayori..."
    mc "Deberías empezar antes."

    "Genuinamente me preguntaba cómo le iba a Sayori respecto a sus notas."
    "Sayori no era la más académica, pero pienso que es más inteligente de lo que quiere admitir."
    "Ella se quedó simplemente mirando su plato en silencio."

    s "Lo sé..."
    s "Sabes que me cuesta un poco ponerme con las cosas..."

    mc "¿Es por el trabajo?"

    s "Por todo un poco, supongo."

    "Ella no parecía darle demasiadas vueltas."

    mc "Si quieres podemos hacerlo juntos algún día."

    s "..."
    s "Creo que me gustaría."
    s "Gracias por eso, [player]."

    mc "No hay de qué."

    "Volvimos a comer."
    "Pensé que quizá le aburría ese tema, así que no insistí más."
    "Hablábamos de cosas ligeras."
    "Como anécdotas de cuando éramos niños o del club."
    "También discutimos de la próxima película que podríamos ver."
    "Cuando terminamos de comer, nos quedamos viendo cómo había empezado a llover."
    "No era una lluvia muy fuerte, pero sí algo ruidosa."

    s "Parece que va a durar un rato."

    mc "Sí."

    "Sayori asintió viendo los coches pasar despacio sobre el asfalto mojado y a las personas caminando con paraguas."
    "Entonces, una pareja cruzó la calle corriendo para evitar un charco."

    mc "Bien, al menos no somos nosotros."

    s "¿Por?"

    mc "No quisiera repetir lo de aquella vez."

    "Sayori no tardó mucho en entender lo que yo estaba diciendo."

    s "¡[player]!, no me lo recuerdes..."

    mc "De todos modos sé que recuerdas perfectamente mi caída."

    s "Jaja, ¡basta! Es muy vergonzoso..."

    mc "Parecías bastante divertida con eso..."

    s "Tú también te reíste de mí cuando me caí."

    mc "Era para tratar de voltear la tortilla."

    "Ambos aguantamos la risa al recordar aquel momento."

    # Se corta la escena.

    "Cuando la lluvia empezó a disminuir, salimos de la cafetería."
    "Sayori se quedó mirando al cielo."

    s "Podríamos dar vueltas por el parque."

    mc "¿No tienes frío?"

    s "Más o menos."

    mc "Podemos ir a ver más escaparates o ir a otro sitio si quieres."

    s "Nah, solo me apetece caminar."

    "Así que fuimos al parque."
    "Había poca gente y los caminos estaban húmedos, con hojas pegadas al suelo."
    "Sayori caminaba unos pasos por delante de mí."
    "De vez en cuando se detenía para mirar alguna cosa."
    "Yo solo la seguía sin demasiada prisa."

    mc "Jamás olvidaré cuando intentaste llevar una rana a casa."
    mc "¿Lo recuerdas?"

    s "Nop."

    mc "La trajiste en una caja de zapatos."
    mc "La querías cuidar..."

    s "Espera... ¿era esa que era muy pequeña?"
    s "¿Esa que te hizo gritar como una niña cuando saltó a tu cabeza?"

    "..."
    "No debí recordárselo."
    "¿Por qué lo haría?"

    mc "Sip..."
    mc "Esa misma."
    mc "Aunque jamás me dijiste de dónde vino esa rana..."
    mc "No había lagunas ni ríos cercanos donde vivíamos."

    "Entonces veo cómo la expresión de Sayori se torna algo más nerviosa."

    s "Jejejejeje..."
    s "¿Recuerdas ese día que volvimos de la escuela y estabas muy triste porque habías perdido tu juguete favorito?"
    s "Te pasaste toda la tarde buscando en el parque."
    s "Y yo odiaba verte así..."
    s "Así que caminé un montón, hasta el canal de agua que estaba cruzando la autopista."
    s "Mi mamá me dijo que las ranas traen buena suerte, y quise dártela para que te alegraras..."
    s "¿Fui muy cursi, no es así?"

    mc "..."

    "Awww..."
    "Creo que necesito insulina..."

    mc "¿Hiciste todo eso por mí?"
    mc "Sayori, esa zona es peligrosa... te podrías haber lastimado."
    mc "Además... al final el juguete estaba bajo mi cama."

    "*suspiro*"
    "No puedo evitar que se me escape una sonrisa..."

    mc "Eres increíble, ¿te lo he dicho?"
    mc "Siempre piensas en los demás antes que en ti misma."
    mc "Muchísimas gracias..."

    s "[player]... tú... No tienes que darme las gracias."

    mc "..."
    mc "¿Quieres que nos vayamos?"

    s "¿Ya?"

    mc "¿O quieres que nos quedemos aquí?"

    s "Nah, no tengo problema..."
    s "Podemos irnos cuando quieras."

    "¿Acaso no tiene ninguna preferencia?"

    mc "Me da pereza caminar..."
    mc "Quedémonos cinco minutos más."

    s "Qué flojo..."

    mc "Qué va."

    "Sayori se distrajo con cualquier cosa."
    "Yo saqué el teléfono para comprobar la hora."
    "Cuando levanté la mirada, Sayori seguía observando el mismo sitio."
    "Ella parece algo distante..."
    "¿Qué pasará por su cabeza en este momento?"

    # Se corta la escena.

    "Después de salir del parque, caminamos hacia una calle más tranquila y menos concurrida."
    "Había algunas tiendas pequeñas y varios locales que llevaban ahí desde hacía años."
    "Sayori se detuvo frente a una librería."

    s "Hace mucho que no entramos aquí."

    mc "Es cierto."

    s "¿Quieres mirar?"

    mc "Definitivamente."

    "Al entrar, el lugar tenía estanterías bastante altas y libros colocados en pequeñas mesas junto a la entrada."
    "Sayori se acercó a una sección de novelas."
    "Por otro lado, yo fui hacia los libros de segunda mano."
    "Nos separamos temporalmente para mirar por nuestra cuenta y buscar algo que mereciera la pena."

    mc "Espera."
    mc "¿Este es el libro que usaba Yuri?"
    mc "Se ve muy denso... mejor no."

    "Vuelvo a levantar la mirada y noto cómo Sayori seguía parada en la misma sección."

    mc "¿Has encontrado algo?"

    s "¿Hmmm? No realmente."

    mc "¿Buscabas algo en particular?"

    s "Nop."
    s "Solo miraba."

    "Sayori estiró la mano y tomó una novela cualquiera de una de las inmensas estanterías."
    "Mientras escaneaba las letras con la mirada."
    "Parecía algo decaída y extrañamente vacía."
    "Después de un minuto, volvió a deslizar el libro a su lugar muy gentilmente."
    "Me acerqué a ella, acortando la distancia entre ambos."

    mc "¿No te llama ninguno?"
    mc "Normalmente te mueres por llevarte al menos uno."

    "Ella baja la mirada, entrelazando las manos detrás de su espalda."

    s "Siento que es demasiada información a la vez..."

    mc "Bueno, supongo que es porque tienes tanta variedad frente a ti."

    s "Puede ser."
    s "Antes me quedaba un montón de tiempo aquí dentro. ¿Te acuerdas?"

    mc "Je, ¿cómo olvidarlo?"

    "Suelta una risita suave, teñida de una nostalgia un poco deprimente."

    s "Eras un gruñón... siempre te enojabas porque tardaba en decidirme."

    mc "Eso es porque tardabas una eternidad."
    mc "Es más."
    mc "Incluso llegué a pensar que te habías muerto aquí dentro."

    s "Es que nunca sé cuál es interesante..."
    s "¿Y si escojo mal?"
    s "No quisiera perderme de algo especial..."

    "Sayori miró hacia la salida."
    "No estoy seguro de si tendrá prisa por algo."

    mc "¿Estás segura? ¿No te llevarás ninguno?"
    mc "Te puedo comprar el que quieras..."

    s "Nah... Está bien."
    s "Te lo agradezco, vámonos."

    "Ella giró sobre sus talones y caminó hacia la salida."
    "La seguí de cerca sin insistir."
    "Siento una extraña sensación de frío instalándose en mi estómago."
    "..."

    # Cambia la escena.

    "Al salir de la librería, la brisa fresca de la tarde nos recibió en la acera."
    "Sayori dio un par de pasos hacia adelante y se giró hacia mí con una sonrisa ligera."

    mc "¿De verdad no encontraste nada que te llame la atención?"

    s "Uhhhh, sí. Había un par de historias que parecían bastante llamativas."

    mc "¿Entonces?"

    s "Bueno..."
    s "No es como que necesitara comprar uno hoy."

    mc "¿Y para qué hemos entrado?"
    mc "Me haces dar vueltas por la tienda para leer las portadas..."

    s "Jejeje, así hacemos tiempo después de clases, ¿no crees?"
    s "Además, ¿por qué tanta prisa, eh?"
    s "No me digas que quieres volver a encerrarte en tu cuarto."

    mc "Touché, tienes un punto."

    s "¡Ja!"
    s "Te conozco demasiado bien, [player]."

    "Mientras caminábamos, nos dimos cuenta de que el cielo se había despejado bastante."
    "Y los últimos rayos de sol de la tarde apenas se reflejaban en los pequeños charcos que había dejado la lluvia."
    "Todo mientras Sayori hacía equilibrio justo por la línea blanca de la acera."
    "Como cuando éramos niños."
    "Qué recuerdos..."
    "Luego noté cómo Sayori caminaba más lento al ver unos escaparates de las tiendas por las que pasábamos."
    "Así que nos detuvimos en silencio."

    mc "¿Todo bien?"
    mc "Parece que has visto un fantasma en esa tienda de ropa."

    s "¿Eh? Ah, ¡sí, sí! Solo estaba pensando en qué suéter amarillo se parece mucho a uno que tenía mi madre hace años."

    mc "Espera, ¿era ese que ella usaba siempre?"

    s "Ese mismo."

    "Mientras dejábamos poco a poco que la conversación fluyera de una tontería a otra..."
    "El olor a comida caliente nos hizo detenernos frente a una pequeña cafetería con mesas junto a la ventana."

    mc "Hmmmm, ¿tienes hambre?"

    s "Un poquito..."

    mc "¿En sayorinés, eso significa que sí?"

    s "Significa que tengo un poco de hambre."
    s "No vayas a suponer que le quiero hacer daño a tu billetera."

    mc "Entendido."
    mc "Entremos de una buena vez."

    s "Venga."

    "Entramos y buscamos una mesa apartada junto a la ventana."
    "Pedimos algo sencillo para picar."
    "El calor del local no tenía nada que ver con el aire fresco de la tarde que empezaba a caer tras salir del instituto."

    mc "Oye, pues no estaba nada mal el sitio."

    s "¿Ves? Parece que tengo metido un radar para encontrar comida."

    mc "¿Y ese radar no te ayuda a llegar puntual a clases?"

    s "¡Hey!"
    s "Estoy segura de que la profesora solo me tiene manía."

    mc "Por las barbas de Moisés... Sus clases son las más aburridas."

    s "Yo estuve a punto de quedarme dormida."
    s "Si no llegaba a sonar el timbre, me quedo pegada al pupitre hasta mañana."

    mc "Pues menos mal que sonó."

    s "La verdad me hacía falta salir un poco de la rutina..."
    s "Gracias por invitarme a salir, [player]."

    mc "No tienes que agradecer nada."
    mc "Hoy tocaba desconectar un poco."

    "Terminamos hablando de cosas como los libros que habíamos leído hace poco."
    "No obstante, a medida que avanzaba la merienda y el silencio se colaba entre bocado y bocado."
    "Noté que la mirada de Sayori volvía a desviarse hacia la ventana cubierta por las gotas que la lluvia había dejado atrás."

    mc "Oye..."

    s "¿Sí...?"

    mc "Aún le estás dando vueltas a lo del club, ¿no es así?"

    "Sayori me miraba como si la hubiera pillado con las manos en la masa."

    s "Es que..."
    s "Cuando entramos al aula y vi que no estaba en su rincón, yo..."

    "Deja la frase incompleta, aunque el resto ya lo puedo completar yo en mi mente."

    mc "Monika y Yuri dijeron que se había ido temprano porque estaba agotada, Sayori."
    mc "No tuvo nada que ver contigo."

    s "Ya sé, pero no pude evitar pensar que quizá se fue antes para no tener que verme la cara después de lo de ayer..."

    mc "Eso no es verdad y lo sabes."
    mc "Ayer mismo, en cuanto saliste del aula, ella dijo que lo sentía."
    mc "Ella sabe que se pasó contigo."

    s "*suspiro*"
    s "Sí, tú me lo dijiste ayer... pero es que yo tampoco pude hablar con ella hoy para arreglarlo."

    mc "Sayori, tú solo querías ayudarla con los gastos de la actividad."

    s "Pero mira cómo se puso, [player]..."
    s "Yo... sé que ella está pasando por un momento súper difícil con lo del trabajo de su padre..."
    s "Tiene un montón de estrés encima..."
    s "Y yo solo la hice sentir mal siendo tan insistente."

    mc "Sayori, queramos o no, cuando alguien está muy agobiado... le cuesta aceptar ayuda de los demás."
    mc "No es culpa tuya."

    s "[player], lo digo en serio."
    s "Ponte a pensarlo, siempre me meto en los problemas de los demás."
    s "Porque quiero que todo el mundo esté contento aunque no me hayan llamado."
    s "Simplemente desde ayer no paro de darle vueltas a cómo soy con la gente."

    mc "¿Qué estás insinuando?"

    s "[player]..."
    s "¿Tú crees... que soy molesta?"

    mc "¿Molesta?"
    mc "¿De dónde sacas eso ahora?"

    s "No sé. A veces intento animar a la gente aunque no me lo hayan pedido."
    s "Solo quiero que todo parezca menos difícil..."
    s "Quiero que sean más alegres."

    mc "Bueno, supongo que eso depende de cada quien."

    s "Ya, pero..."
    s "¿Y si al meterme solo empeoré las cosas?"

    mc "A ver... Si quieres que sea honesto..."
    mc "Creo que te cuesta a veces darte cuenta de cuándo alguien necesita su espacio."

    s "Vaya... eso no suena demasiado bien."

    mc "No he terminado, déjame acabar."

    s "Ah..."
    s "Perdón."

    mc "Querer ayudar a alguien no tiene nada de malo, Sayori."
    mc "No creo que tengas que dejar de hacerlo por miedo a meter la pata."
    mc "Eso sí, a veces tienes que escuchar primero."
    mc "Antes que cualquier otra cosa."

    s "¿Y qué hago si me quedo ahí parada y no sé qué decir?"
    s "No quiero responder con un ‘sí’ o con un ‘ajá’ cada vez que me están hablando."

    mc "Entonces... no dices nada."

    s "¿Eh? ¿Cómo?"

    mc "A veces solo acompañarlos es suficiente."
    mc "O puedes ofrecerte, pero siempre que ellos te digan lo que necesitan si les preguntas."

    s "Parece más fácil de lo que es, [player]."

    mc "..."
    mc "Seeeh... probablemente tengas razón."

    s "Es que no quiero que Natsuki piense que me estoy metiendo en su vida por curiosidad o por lástima."
    s "Pero mucho menos quiero ignorarla."

    mc "Dudo que tengas que hacer ninguna de las dos."
    mc "Solo dale algo de espacio."

    s "Bueno... ¿y si se enfada y no quiere volver a hablar conmigo jamás?"

    mc "Pues... no puedes obligar a nadie a estar preparado para hablar contigo."

    s "..."
    s "Jejeje..."
    s "¿Este es acaso otro lado sabio tuyo que no me habías mostrado?"

    mc "No te acostumbres... era lo que tenía que decir."

    s "Gracias, [player]."

    "Entonces, llegó lo que habíamos pedido anteriormente y con ello se disipó toda la tensión poco a poco."

    mc "No hay de qué."
    mc "Ahora comeré antes de que tú te lleves mi comida."

    s "Jajajaja."

    # Se corta la escena.

    "Tras comer y salir de la cafetería..."
    "Pasamos por un supermercado pequeño para comprar algunas cosas antes de regresar a casa."
    "Sayori caminaba por los pasillos con las manos en la espalda."
    "Inspeccionando las estanterías como si estuviese haciendo un control de calidad."

    s "Oye."
    s "Creo que deberíamos comprar esto."

    mc "¿Hmmm?"
    mc "¿Una caja familiar de galletas de chocolate?"
    mc "¿Estás segura de esto?"

    s "Totalmente."

    mc "Si tú lo dices... A la cesta."

    s "¿Qué? ¿No vas a cuestionar mi decisión?"
    s "¿No me vas a dar un sermón sobre cómo afectará a mi vejez y todo eso...?"

    mc "Hoy no."
    mc "Hoy tengo algo de pereza como para decirte algo, eres libre."

    s "Bueno... ¡Oh, mira!"
    s "¡También necesitamos jugo de manzana!"

    mc "Jejeje, seeeeh..."
    mc "No te preocupes."

    "Me empieza a picar la billetera..."

    # Se corta la escena.

    "Al final acabamos comprando bastante más cosas de las que habíamos planeado."
    "Cuando salimos a la calle, Sayori miró de reojo la bolsa de plástico llena que cargaba yo."

    s "Hmm... creo que hemos comprado demasiado."

    mc "¿Hemos? Tú elegiste literalmente más de la mitad de lo que va aquí dentro."

    "Como era costumbre, Sayori fingió amnesia."

    s "No sé de qué estás hablando."
    s "Yo no recuerdo haber pedido tantas cosas."

    mc "Jejeje... Sayori siendo Sayori."

    "Continuamos el camino hacia su casa."
    "La tarde había pasado volando y el cielo ya empezaba a oscurecerse."
    "Tiñéndose de azul profundo mientras las primeras farolas se encendían."
    "Seguimos hablando sobre los preparativos del club y de lo que podríamos hacer el fin de semana."

    mc "Por cierto, ¿mañana voy yo a buscarte por la mañana o te vas a quedar dormida otra vez?"

    s "¡Hey! ¡Esta semana solo llegué tarde dos veces!"

    mc "Hoy es martes, Sayori."

    s "Bueno... mañana prometo estar en tu puerta puntual."

    mc "Si no estás a las ocho en punto, me iré sin ti."

    s "Mentiroso, siempre dices lo mismo y nunca lo haces."

    mc "Sigue confiando en eso y te llevarás una sorpresa..."

    "Sayori soltó una risita."
    "Aunque a medida que nos acercábamos a nuestras casas, sus respuestas se volvían cada vez más breves."
    "A veces tardaba un poco más en contestar, como si su mente estuviera divagando."
    "Pero no pregunté para no arruinar el ambiente."
    "Cuando llegamos finalmente a la entrada de su casa, nos detuvimos frente a la puerta."

    mc "Bueno... supongo que aquí termina nuestra pequeña excursión."

    s "Sí, ha estado bien."

    mc "¿Solo bien? Después de que te invité a comer y cargué todas tus compras."

    "Me llevé una mano al pecho y la otra a la frente para fingir indignación y tristeza actuada."

    s "Jejeje, ha estado muy bien, tontito."
    s "De verdad."

    mc "Así me gusta más. Me alegro de que te hayas distraído un rato."

    "Sayori se quedó mirándome en silencio durante un momento, con una expresión suave."
    "Sus ojos azules penetraban los míos."
    "Antes de que pudiera decir nada más..."
    "Ella se me acercó y me dio un beso en mis labios."
    "Fue breve y algo tímido."
    "Cuando se separó, tenía una pequeña sonrisa en los labios."

    s "Gracias por hoy, [player]."

    mc "..."
    mc "No hay necesidad de agradecerme nada."
    mc "A mí también me apetecía pasar la tarde contigo..."

    s "Me alegra por eso..."
    s "Descansa, ¿vale?"
    s "Nos vemos mañana."

    mc "Lo mismo."
    mc "No te quedes despierta hasta muy tarde."

    s "¡No prometo nada!"

    "Nos despedimos y esperé en la acera hasta verla entrar en casa y cerrar la puerta antes de empezar a caminar de vuelta hacia la mía."
    "Mientras regresaba, repasé la tarde por encima."
    "Sin duda fue un día largo, pero no me quejo."
    "Paseamos, comimos y fuimos al supermercado."
    "Nada fuera de lo común."
    "Pero ese beso final tampoco había estado nada mal..."
    "Aunque quizás ella estaba cansada... Espero que esto le haya hecho bien a ella."
    "Lo más importante es cómo se siente ella..."

    # Se corta la escena.
    scene black with dissolve_scene_full
    pause 1.5
    scene bg sayori_bedroom at night_ambient_flicker with dissolve_scene_full
    $ renpy.notify("Perspectiva de Sayori")

    "Cierro la puerta principal y echo el pestillo."
    "Me quedo un segundo pegada a la madera."
    "Escuchando cómo los pasos de [player] se alejan por la calle."
    "En cuanto dejo de oírlos, suelto el aire y noto cómo se me cae la cara..."
    "Mis mejillas duelen de haber estado sonriendo toda la tarde..."
    "Subo las escaleras arrastrando los pies como bloques de concreto."
    "Abro la puerta de mi cuarto."
    "Y en cuanto doy la luz, puedo ver cómo todo sigue igual..."
    "La ropa en el suelo, las sábanas desarregladas, los libros y los poemas en el escritorio desorganizados y todo fuera de su sitio..."
    "Han pasado más de tres días, y aún no he tenido el impulso de recogerlo."
    "Camino hasta la cama, dejo caer la mochila y me siento en el borde."
    "El silencio del cuarto de repente me aplasta con fuerza."

    s "Qué tonta eres, Sayori..."
    s "De verdad creíste que salir un rato iba a servir de algo."

    "La tarde fue bonita."
    "Realmente disfruté estar con él..."
    "Quise besarlo realmente..."
    "Pero ahora ya no me queda nada de esa emoción."
    "Ese calor..."
    "El pecho me pesa muchísimo, como si tuviera una piedra enorme ahí dentro que no me deja respirar bien."
    "Es un dolor constante que no se va ni cuando estoy con la gente que quiero..."
    "Me dejo caer de lado sobre el colchón."
    "Sin siquiera quitarme el uniforme, miro mi celular encima de la mesita, pero verlo solo me agota."
    "No puedo escribirle y fingir que todo está bien."
    "Pero... no quiero que él sepa que sigo igualmente mal."
    "[player] se esforzó muchísimo hoy..."
    "Gastó su dinero, me hizo sentir escuchada e improvisó toda la salida."
    "Lo hizo esperando verme sonreír..."
    "Esperando que yo empiece a mejorar..."
    "Pero si hay algo cierto..."
    "Es que se va a cansar de mí."
    "Todos se cansarán."
    "Al principio son amables y pacientes."
    "Pero esperan que te cures rápido."
    "Esperan que su esfuerzo sirva de algo."
    "Y cuando ven que pasa el tiempo y no mejoras..."
    "Cuando ven que por más que te animen, sigues igual de mal..."
    "Se frustrarán... se enojarán contigo por no estar bien y te abandonarán..."
    "Cierro los ojos, encogiéndome en las sábanas deshechas."
    "El viernes decidí no tirar la toalla."
    "Pero tengo miedo de que el día en que MC se dé cuenta de que no tengo arreglo..."
    "Se harte de intentar salvarme y me deje completamente sola..."

    # Se corta la escena.
    jump a2_3
