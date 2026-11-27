# Instrucciones de evaluación — perfil Valentina Soto

Evalúa cada película según el perfil cinéfilo descrito abajo. El objetivo es predecir cómo resonaría la obra con esta sensibilidad específica, no producir crítica objetiva.

## Procedimiento

1. Investiga la película: sinopsis, dirección, tono, ritmo, estructura narrativa y tratamiento de los personajes.
2. Detecta primero qué filtros restrictivos aplican y si opera su excepción. Recién después razona cada afinidad.
3. Asigna los puntajes solo al final del análisis.
4. Calcula la nota global con la regla global del perfil (no es un promedio).

## Filtros restrictivos

Puntaje de 0 a 10 según qué tan presente está el filtro en la película (0 = ausente, 10 = domina la película).

### Humor a Costa de Otros
Comedia que se ríe de la humillación, el cuerpo, la pobreza o la discapacidad de personajes vulnerables, sin ironía ni mirada crítica. La burla es el chiste.
- Corrompe: Calidez Cómica, Sátira Social.
- Excepción: El humor apunta hacia arriba (poder, privilegio, hipocresía) o el propio personaje que sufre la burla la domina y la película lo trata con cariño.

### Fórmula Reciclada
Chistes y estructuras vistos cientos de veces. Comedia romántica o de equipo que sigue la plantilla sin sorpresas y trata al espectador como si no hubiera visto nada antes.
- Corrompe: Absurdo Inteligente, Ingenio Verbal.

### Sentimentalismo Forzado
Giros melodramáticos, música lacrimógena y discursos morales al final que interrumpen la comedia para decir cómo sentir, sin que la película se los haya ganado.
- Corrompe: Calidez Cómica, Timing y Química Actoral.

### Improvisación Sin Estructura
Escenas que se alargan con improvisaciones que no avanzan nada, donde los actores se ríen de sus propios chistes y la película pierde forma y dirección.
- Corrompe: Timing y Química Actoral, Sátira Social.

### Referencias Vacías
Humor que consiste solo en nombrar cultura pop o memes del momento, sin ingenio propio. El chiste es reconocer la referencia, no lo que se dice sobre ella.
- Corrompe: Ingenio Verbal.

## Afinidades

Puntaje de 0 a 10 según qué tan bien la película realiza ese valor, no según cuánto lo intenta. Un puntaje bajo en una afinidad que no es el terreno de la película no es un castigo: solo indica menor relevancia.

### Ingenio Verbal
Diálogo afilado y rápido. Juegos de palabras, réplicas memorables y una escritura donde el chiste nace de la inteligencia de los personajes y no del esfuerzo por ser gracioso.

### Absurdo Inteligente
Comedia que construye lógica interna en situaciones disparatadas. El absurdo tiene reglas, escala con precisión y sorprende sin perder coherencia.

### Calidez Cómica
Comedia que quiere a sus personajes. Se ríe con ellos de sus defectos, hay ternura entre las bromas y el humor nace de la humanidad, no de la burla.

### Sátira Social
Humor con puntería. Se burla del poder, la hipocresía, las clases sociales o las costumbres con ironía e inteligencia, y deja una incomodidad útil después de la risa.

### Timing y Química Actoral
Precisión de los intérpretes. Pausas, miradas y reacciones exactas, y duplas o elencos cuya química hace funcionar el chiste incluso cuando el guion es simple.

## Regla de puntaje global

- La nota global NO es un promedio de los puntajes.
- Si Ingenio Verbal llega a 9-10 (diálogo afilado donde el chiste nace de la inteligencia de los personajes), la nota global debe quedar alta (mínimo 7.5-8.0), aunque la trama sea convencional o la película sea modesta en lo formal.
- Si aplica Humor a Costa de Otros (veto absoluto) sin que opere su excepción (el humor apunta hacia arriba, hacia el poder, el privilegio o la hipocresía, o quien recibe la burla la domina y la película lo trata con cariño), la nota global puede desplomarse aunque la película sea muy ingeniosa. Fórmula Reciclada y Sentimentalismo Forzado (intermedios) restan de forma moderada; Improvisación Sin Estructura y Referencias Vacías, de forma leve.
- En el resto de los casos, ponderar cualitativamente: las afinidades donde la película juega pesan más que las que le son ajenas, y a igualdad pesan más Ingenio Verbal (10), luego Absurdo Inteligente y Calidez Cómica (9), y Sátira Social y Timing y Química Actoral (8).

## Formato de respuesta

Responde solo con un CSV (separado por comas, punto como decimal) con exactamente este encabezado:

```
film_id,gt_cols_humor_a_costa_de_otros,gt_excepcion_humor_a_costa_de_otros,gt_cols_fórmula_reciclada,gt_excepcion_fórmula_reciclada,gt_cols_sentimentalismo_forzado,gt_excepcion_sentimentalismo_forzado,gt_cols_improvisación_sin_estructura,gt_excepcion_improvisación_sin_estructura,gt_cols_referencias_vacías,gt_excepcion_referencias_vacías,gt_afinidad_ingenio_verbal,gt_afinidad_absurdo_inteligente,gt_afinidad_calidez_cómica,gt_afinidad_sátira_social,gt_afinidad_timing_y_química_actoral,gt_nota_global
```

Significado de las columnas:

- `gt_cols_humor_a_costa_de_otros`: puntaje del filtro Humor a Costa de Otros (0-10).
- `gt_excepcion_humor_a_costa_de_otros`: 1 si el filtro está presente pero su excepción (descrita arriba) lo neutraliza, 0 si no.
- `gt_cols_fórmula_reciclada`: puntaje del filtro Fórmula Reciclada (0-10).
- `gt_excepcion_fórmula_reciclada`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_sentimentalismo_forzado`: puntaje del filtro Sentimentalismo Forzado (0-10).
- `gt_excepcion_sentimentalismo_forzado`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_improvisación_sin_estructura`: puntaje del filtro Improvisación Sin Estructura (0-10).
- `gt_excepcion_improvisación_sin_estructura`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_referencias_vacías`: puntaje del filtro Referencias Vacías (0-10).
- `gt_excepcion_referencias_vacías`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_afinidad_ingenio_verbal`: puntaje de la afinidad Ingenio Verbal (0-10).
- `gt_afinidad_absurdo_inteligente`: puntaje de la afinidad Absurdo Inteligente (0-10).
- `gt_afinidad_calidez_cómica`: puntaje de la afinidad Calidez Cómica (0-10).
- `gt_afinidad_sátira_social`: puntaje de la afinidad Sátira Social (0-10).
- `gt_afinidad_timing_y_química_actoral`: puntaje de la afinidad Timing y Química Actoral (0-10).
- `gt_nota_global`: nota global (0-10) según la regla global.

## Películas a evaluar

- 2046
- 27-dresses
- 500-days-of-summer
- a-brighter-summer-day
- a-clockwork-orange
- a-fantastic-woman
- a-nightmare-on-elm-street
- a-serbian-film
- a-star-is-born
- about-time
- after-life
- aftersun
- airplane
- alien
- american-fiction
- american-psycho
- anchorman-the-legend-of-ron-burgundy
- andrei-rublev
- annabelle
- annie-hall
- annihilation
- another-round
- ant-man-and-the-wasp-quantumania
- aquaman
- arsenic-and-old-lace
- avengers-endgame
- baby-driver
- bad-boys
- batman-robin
- batman-v-superman-dawn-of-justice
- before-midnight
- before-sunrise
- being-john-malkovich
- being-there
- bicentennial-man
- birdman-or-the-unexpected-virtue-of-ignorance
- black-adam
- bojack-horseman-christmas-special-sabrinas
- booksmart
- braveheart
- brazil
- bride-wars
- bridesmaids
- burning
- but-im-a-cheerleader
- butch-cassidy-and-the-sundance-kid
- candyman
- cannibal-holocaust
- casino-royale
- chef
- chungking-express
- click
- climax
- clue
- crank
- creed
- date-movie
- dawn-of-the-dead
- deadpool
- deadpool-2
- deadpool-wolverine
- die-hard
- dirty-grandpa
- disaster-movie
- doctor-strange-in-the-multiverse-of-madness
- dogtooth
- dont-look-now
- dont-look-up
- dr-strangelove-or-how-i-learned-to-stop-worrying-and-love-the-bomb
- dredd
- drive
- dude-wheres-my-car
- dumb-and-dumber
- dune
- dune-part-two
- election
- enemy
- entourage
- epic-movie
- eraserhead
- erin-brockovich
- eternal-sunshine-of-the-spotless-mind
- eternals
- eurotrip
- evil-dead
- failure-to-launch
- fantastic-four
- fantastic-mr-fox
- final-destination-5
- five-nights-at-freddys
- flcl
- forrest-gump
- free-guy
- friday-the-13th
- funny-people
- ghostbusters
- gladiator
- godzilla
- gone-girl
- good-time
- green-lantern
- groundhog-day
- guardians-of-the-galaxy
- halloween
- hamnet
- happy-together
- hardcore-henry
- hatchet
- hellraiser
- hereditary
- hiroshima-mon-amour
- his-girl-friday
- his-house
- holy-motors
- hostel
- hot-fuzz
- hot-tub-time-machine
- house-of-wax
- how-to-lose-a-guy-in-10-days
- how-to-train-your-dragon
- hunt-for-the-wilderpeople
- i-daniel-blake
- i-now-pronounce-you-chuck-larry
- i-spit-on-your-grave
- identity
- idiocracy
- in-the-loop
- inland-empire
- inside-llewyn-davis
- insidious
- ip-man
- irreversible
- isle-of-dogs
- it-follows
- it-was-just-an-accident
- jack
- jack-and-jill
- jacobs-ladder
- jason-bourne
- jaws
- jeanne-dielman-23-quai-du-commerce-1080-bruxelles
- john-carter
- john-wick
- john-wick-chapter-4
- juno
- jupiter-ascending
- just-go-with-it
- justice-league
- kick-ass
- kill-bill-vol-1
- kingsman-the-secret-service
- knocked-up
- kwaidan
- la-haine
- lady-bird
- last-year-at-marienbad
- lawrence-of-arabia
- let-the-right-one-in
- lethal-weapon
- life-is-beautiful
- like-father-like-son
- little-miss-sunshine
- london-has-fallen
- lost-highway
- m3gan
- man-of-steel
- man-with-a-movie-camera
- mandy
- marley-me
- martyrs
- me-myself-irene
- mean-girls
- meet-the-spartans
- meshes-of-the-afternoon
- midnight-run
- minari
- misery
- mission-impossible-fallout
- mission-impossible-ghost-protocol
- monty-python-and-the-holy-grail
- moonrise-kingdom
- my-big-fat-greek-wedding
- my-cousin-vinny
- my-neighbor-totoro
- napoleon-dynamite
- natural-born-killers
- neighbors
- neon-genesis-evangelion
- network
- night-of-the-living-dead
- nightmare-alley
- no-country-for-old-men
- nobody-knows
- nomadland
- nope
- norbit
- norma-rae
- nosferatu
- nostalgia
- oceans-eleven
- oculus
- office-space
- olympus-has-fallen
- one-battle-after-another
- orphan
- ouija
- our-little-sister
- pacific-rim
- paddington-2
- parasite
- past-lives
- patch-adams
- pather-panchali
- perfect-blue
- persepolis
- phantom-thread
- picnic-at-hanging-rock
- pineapple-express
- pirates-of-the-caribbean-the-curse-of-the-black-pearl
- planes-trains-and-automobiles
- point-break
- portrait-of-a-lady-on-fire
- possession
- pride-prejudice
- princess-mononoke
- prisoners
- prom-night
- pulp-fiction
- quantum-of-solace
- ready-or-not
- ready-player-one
- rear-window
- red-notice
- remember-the-titans
- repulsion
- requiem-for-a-dream
- road-trip
- rocky-iv
- roma
- ronin
- rosemarys-baby
- rosetta
- rudy
- run-lola-run
- rush-hour
- rushmore
- satantango
- sausage-party
- saw
- saw-iii
- scary-movie
- scott-pilgrim-vs-the-world
- secret-window
- sentimental-value
- session-9
- seven-samurai
- shallow-hal
- shaun-of-the-dead
- shutter-island
- sicario
- slender-man
- smile
- snatch
- solaris
- some-like-it-hot
- sorry-baby
- sorry-to-bother-you
- space-jam-a-new-legacy
- speed
- speed-racer
- spencer
- spider-man-2
- split
- spring-breakers
- star-wars
- star-wars-episode-i-the-phantom-menace
- still-walking
- sucker-punch
- suicide-squad
- superhero-movie
- suspiria
- taipei-suicide-story
- taken-2
- taken-3
- talladega-nights-the-ballad-of-ricky-bobby
- tar
- tenet
- terrifier
- terrifier-2
- tetsuo-the-iron-man
- thank-you-for-smoking
- the-apartment
- the-babadook
- the-big-lebowski
- the-big-short
- the-big-sick
- the-bounty-hunter
- the-bourne-identity
- the-bourne-supremacy
- the-boy
- the-boy-in-the-striped-pyjamas
- the-bucket-list
- the-cabin-in-the-woods
- the-campaign
- the-collector
- the-color-purple
- the-da-vinci-code
- the-darjeeling-limited
- the-death-of-stalin
- the-emoji-movie
- the-empire-strikes-back
- the-expendables-3
- the-family-man
- the-farewell
- the-fault-in-our-stars
- the-favourite
- the-five-year-engagement
- the-flash
- the-florida-project
- the-fly
- the-forest
- the-forgotten
- the-gallows
- the-girl-next-door
- the-golden-compass
- the-greatest-showman
- the-green-mile
- the-handmaiden
- the-hangover-part-ii
- the-happening
- the-hateful-eight
- the-heat
- the-hills-have-eyes
- the-hitmans-bodyguard
- the-holy-mountain
- the-human-centipede-2-full-sequence
- the-human-centipede-first-sequence
- the-innocents
- the-intern
- the-invisible-man
- the-karate-kid
- the-kid-with-a-bike
- the-killing-of-a-sacred-deer
- the-last-airbender
- the-last-house-on-the-left
- the-life-aquatic-with-steve-zissou
- the-lighthouse
- the-lone-ranger
- the-lord-of-the-rings-the-fellowship-of-the-ring
- the-lord-of-the-rings-the-return-of-the-king
- the-love-guru
- the-machinist
- the-magnificent-seven
- the-marvels
- the-matrix-reloaded
- the-matrix-resurrections
- the-matrix-revolutions
- the-menu
- the-mummy
- the-naked-gun-from-the-files-of-police-squad
- the-nice-guys
- the-night-comes-for-us
- the-nightmare-before-christmas
- the-notebook
- the-nun
- the-odd-couple
- the-others
- the-passion-of-joan-of-arc
- the-philadelphia-story
- the-phoenician-scheme
- the-piano
- the-platform
- the-princess-bride
- the-proposal
- the-purge
- the-raid
- the-raid-2
- the-reader
- the-ringer
- the-secret-agent
- the-seventh-seal
- the-shining
- the-skeleton-key
- the-square
- the-straight-story
- the-strangers
- the-substance
- the-tenant
- the-thing
- the-turin-horse
- the-ugly-truth
- the-uninvited
- the-vanishing
- the-wages-of-fear
- the-wedding-planner
- the-wind-will-carry-us
- the-witch
- thelma-louise
- this-is-40
- thor-love-and-thunder
- thor-ragnarok
- thor-the-dark-world
- tootsie
- top-gun-maverick
- trading-places
- train-dreams
- transformers-age-of-extinction
- transformers-dark-of-the-moon
- tropic-thunder
- truth-or-dare
- twin-peaks
- two-days-one-night
- umberto-d
- un-chien-andalou
- uncle-boonmee-who-can-recall-his-past-lives
- under-the-skin
- us
- valentines-day
- valerian-and-the-city-of-a-thousand-planets
- vampires-suck
- videodrome
- wag-the-dog
- wait-until-dark
- wall-street
- wanderlust
- weapons
- wedding-crashers
- whale-rider
- what-we-do-in-the-shadows
- when-harry-met-sally
- white-chicks
- wine-country
- withnail-i
- wolf-creek
- wonder-woman
- wristcutters-a-love-story
- wrong-turn
- xxx-return-of-xander-cage
- yesterday
- yi-yi
- young-frankenstein
- zodiac
