"""
Catálogo centralizado de ejercicios y sus descripciones.
Este archivo actúa como 'Single Source of Truth' para las descripciones de los ejercicios
en toda la aplicación (tanto para seeds globales como para rutinas RPG).
"""

EXERCISE_CATALOG = {
    "Sentadilla con barra": "Colocar la barra sobre los hombros, pies a la anchura de los hombros, bajar el cuerpo flexionando rodillas y caderas hasta que los muslos queden paralelos al suelo y volver a subir",
    "Press de banca": "Acostado en un banco, agarrar la barra con las manos un poco más abiertas que los hombros, bajar la barra hasta el pecho y empujar hacia arriba",
    "Remo con barra": "Inclinar el torso hacia adelante con la espalda recta, sostener la barra con las manos a la anchura de los hombros, tirar de la barra hacia el abdomen y bajar controladamente",
    "Plancha": "Apoyar antebrazos y puntas de pies en el suelo, mantener el cuerpo recto desde cabeza hasta talones, activando core y glúteos",
    "Peso muerto": "Con barra en el suelo, pies a la anchura de los hombros, inclinarse y agarrar la barra, levantar manteniendo espalda recta y rodillas ligeramente flexionadas, extender caderas al final",
    "Press militar": "De pie, sostener la barra a la altura de los hombros y empujarla verticalmente por encima de la cabeza, manteniendo core firme",
    "Dominadas": "Colgarse de una barra con palmas mirando hacia fuera, tirar del cuerpo hacia arriba hasta que la barbilla pase la barra y bajar controladamente",
    "Crunch abdominal": "Acostado boca arriba, rodillas flexionadas, manos detrás de la cabeza, elevar hombros y pecho del suelo contrayendo el abdomen",
    "Zancadas con mancuernas": "Dar un paso largo hacia adelante, flexionar ambas rodillas hasta que la trasera casi toque el suelo y volver a la posición inicial",
    "Fondos en paralelas": "Sostenerse en barras paralelas, bajar el cuerpo flexionando codos hasta 90° y empujar hacia arriba",
    "Jalón al pecho": "Sentado en máquina, agarrar la barra con manos separadas, tirar hacia el pecho manteniendo torso recto y bajar controladamente",
    "Superman": "Acostado boca abajo, elevar brazos y piernas del suelo simultáneamente, manteniendo posición y luego bajar",
    "Burpees": "Desde pie, agacharse y apoyar manos en el suelo, saltar con pies atrás en posición de plancha, hacer un push-up opcional, volver a pies y saltar verticalmente",
    "Mountain Climbers": "En posición de plancha alta, llevar alternativamente rodillas hacia el pecho de forma rápida y controlada",
    "Saltos en cuerda": "Saltar la cuerda de manera continua, manteniendo ritmo constante y aterrizando suavemente sobre las puntas de los pies",
    "Sprint en cinta": "Correr a máxima velocidad en la cinta durante un intervalo de tiempo o distancia",
    "Jumping Jacks": "Saltar abriendo piernas y brazos simultáneamente y volver a la posición inicial",
    "Plancha lateral": "Apoyar antebrazo y lateral de un pie en el suelo, mantener cuerpo recto, activando core lateral",
    "Kettlebell Swing": "Sostener kettlebell con ambas manos, balancearla entre piernas y luego impulsarla hacia el frente con caderas y glúteos mientras brazos se mantienen rectos",
    "Squat jumps": "Realizar una sentadilla y al subir, impulsarse verticalmente en un salto controlado",
    "High knees": "Correr en el lugar levantando las rodillas lo más alto posible y alternando rápido",
    "Box Jumps": "Saltar desde el suelo sobre una caja o plataforma, aterrizando suavemente con ambos pies",
    "Sit-ups": "Acostado boca arriba, rodillas flexionadas, levantar el torso hasta tocar las rodillas y bajar controladamente",
    "Thrusters": "Combina sentadilla con press de hombros; hacer sentadilla con barra en hombros y al subir, empujar la barra por encima de la cabeza",
    "Rowing machine": "Ejercicio en máquina de remo, tirando del manillar hacia el torso mientras se extienden piernas y se inclina ligeramente el torso hacia atrás",
    "Front Squat": "Sentadilla con barra apoyada en la parte frontal de los hombros, manteniendo torso erguido",
    "Lunges con rotación": "Hacer una zancada adelante y girar torso hacia la pierna delantera mientras se mantiene equilibrio",
    "TRX Row": "Sujetando las asas de TRX, inclinarse hacia atrás y jalar el cuerpo hacia las manos, manteniendo línea recta desde pies hasta cabeza",
    "Russian Twist": "Sentado en el suelo, torso inclinado ligeramente atrás, girar el torso de lado a lado, tocando el suelo con las manos o balón medicinal",
    "Medicine Ball Slam": "Levantar balón medicinal por encima de la cabeza y lanzarlo contra el suelo con fuerza, recogerlo y repetir",
    "Push-ups con apoyo": "Flexiones de brazos clásicas, con manos apoyadas en suelo o plataforma elevada si se necesita menor intensidad",
    "Hollow Hold": "Acostado boca arriba, elevar piernas y hombros del suelo, manteniendo abdomen contraído y espalda baja pegada al suelo",
    "Battle Ropes": "Sostener cuerdas pesadas y generar ondas rápidas con ambos brazos alternando movimientos o simultáneamente",
    "Squat to Press": "Sentadilla con mancuernas y al subir, empujar las mancuernas sobre la cabeza en un solo movimiento fluido",
    "Pull-ups asistidas": "Variante de dominadas usando banda elástica o máquina para reducir el peso corporal",
    "Peso muerto rumano": "Similar al peso muerto, pero manteniendo piernas ligeramente flexionadas y bajando la barra solo hasta media pierna, enfocándose en isquiotibiales y glúteos",
    "Sentadilla búlgara": "Pie trasero apoyado en banco o plataforma, pie delantero en el suelo, bajar el cuerpo flexionando rodilla delantera y volver a subir",
    "Prensa de pierna": "Sentado en máquina, empujar la plataforma con pies hasta extender piernas y volver controladamente",
    "Gemelos de pie": "De pie sobre un escalón o piso plano, elevar talones manteniendo balance y luego bajar controladamente",
    "Elevaciones laterales": "De pie, con mancuernas en manos, elevar brazos hacia los lados hasta la altura de los hombros y bajar lentamente",
    "Leg Raises": "Acostado boca arriba, elevar piernas juntas hasta 90° y bajar controladamente sin tocar el suelo",
    "Flexiones": "Apoyar manos y pies en el suelo, bajar el torso doblando codos hasta casi tocar el suelo y empujar hacia arriba",
    "Crunch abdominal inverso": "Acostado boca arriba, elevar caderas y rodillas hacia el pecho manteniendo abdomen contraído",
    # Aliases o variantes que puedan aparecer en rutinas RPG pero no en la lista global exacta
    "Zancadas": "Dar un paso largo hacia adelante, flexionar ambas rodillas hasta que la trasera casi toque el suelo y volver a la posición inicial",
    "Fondos": "Sostenerse en barras paralelas o banco, bajar el cuerpo flexionando codos y empujar hacia arriba",
    "Dominadas (asistidas si hace falta)": "Colgarse de una barra y subir el cuerpo; usar banda elástica o máquina si se requiere asistencia",
    "Crunch": "Acostado boca arriba, rodillas flexionadas, manos detrás de la cabeza, elevar hombros y pecho del suelo",
    "Curl bíceps con mancuerna": "De pie o sentado, sostener mancuernas y flexionar codos levantando peso hacia los hombros",
    "Tríceps en polea": "De pie frente a polea alta, agarrar barra o cuerda y extender brazos hacia abajo contrayendo tríceps",
    
    # Más Aliases encontrados en rutinas
    "Sentadilla": "Colocar la barra sobre los hombros, pies a la anchura de los hombros, bajar el cuerpo flexionando rodillas y caderas hasta que los muslos queden paralelos al suelo y volver a subir",
    "Curl bíceps": "De pie o sentado, sostener mancuernas y flexionar codos levantando peso hacia los hombros",
    "Gemelos": "De pie sobre un escalón o piso plano, elevar talones manteniendo balance y luego bajar controladamente",
    "Plank": "Apoyar antebrazos y puntas de pies en el suelo, mantener el cuerpo recto desde cabeza hasta talones, activando core y glúteos",
    "Pull-ups": "Colgarse de una barra con palmas mirando hacia fuera, tirar del cuerpo hacia arriba hasta que la barbilla pase la barra y bajar controladamente",
    "Press de banca inclinado": "Acostado en banco inclinado (30-45°), bajar la barra o mancuernas hacia la parte superior del pecho y empujar verticalmente",
    "Remo con mancuerna": "Apoyar una mano y rodilla en banco, con la otra mano tirar de la mancuerna hacia la cadera manteniendo espalda recta",
    
    # Explorador / Monje / Picaro / Ranger
    "Mountain climbers": "En posición de plancha alta, llevar alternativamente rodillas hacia el pecho de forma rápida y controlada",
    "Kettlebell swings": "Sostener kettlebell con ambas manos, balancearla entre piernas y luego impulsarla hacia el frente con caderas y glúteos mientras brazos se mantienen rectos",
    "Jumping jacks": "Saltar abriendo piernas y brazos simultáneamente y volver a la posición inicial",
    "Sprint cinta": "Correr a máxima velocidad en la cinta durante un intervalo de tiempo o distancia",
    "Side Plank": "Apoyar antebrazo y lateral de un pie en el suelo, mantener cuerpo recto, activando core lateral",
    "High Knees": "Correr en el lugar levantando las rodillas lo más alto posible y alternando rápido",
    "Deadlift": "Con barra en el suelo, pies a la anchura de los hombros, inclinarse y agarrar la barra, levantar manteniendo espalda recta y rodillas ligeramente flexionadas, extender caderas al final",
    "Push-ups": "Apoyar manos y pies en el suelo, bajar el torso doblando codos hasta casi tocar el suelo y empujar hacia arriba",
    "Back Squat": "Colocar la barra sobre los hombros, pies a la anchura de los hombros, bajar el cuerpo flexionando rodillas y caderas hasta que los muslos queden paralelos al suelo y volver a subir",
    "Lunges": "Dar un paso largo hacia adelante, flexionar ambas rodillas hasta que la trasera casi toque el suelo y volver a la posición inicial",
    
    # Nuevos ejercicios específicos encontradas
    "Clean and Jerk": "Levantamiento en dos tiempos: cargar la barra a los hombros (clean) y empujarla sobre la cabeza (jerk)",
    "Hanging knee raises": "Colgado de barra, elevar rodillas hacia el pecho contrayendo abdomen",
    "Push Press": "Similar al press militar, pero usando un impulso de piernas para empujar la barra sobre la cabeza",
    "Step-ups": "Subir a un cajón o banco con una pierna, extender cadera y rodilla, y bajar controladamente",
}

def get_description(exercise_name: str) -> str:
    """Devuelve la descripción del catálogo o una por defecto si no existe."""
    return EXERCISE_CATALOG.get(exercise_name, "Realizar el ejercicio manteniendo buena técnica.")
