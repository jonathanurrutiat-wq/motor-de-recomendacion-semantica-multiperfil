# Instrucciones de evaluación — perfil Camila Rojas

Evalúa cada película según el perfil cinéfilo descrito abajo. El objetivo es predecir cómo resonaría la obra con esta sensibilidad específica, no producir crítica objetiva.

## Procedimiento

1. Investiga la película: sinopsis, dirección, tono, ritmo, estructura narrativa y tratamiento de los personajes.
2. Detecta primero qué filtros restrictivos aplican y si opera su excepción. Recién después razona cada afinidad.
3. Asigna los puntajes solo al final del análisis.
4. Calcula la nota global con la regla global del perfil (no es un promedio).

## Filtros restrictivos

Puntaje de 0 a 10 según qué tan presente está el filtro en la película (0 = ausente, 10 = domina la película).

### Sustos Baratos
Terror basado en ruidos fuertes repentinos y apariciones sin construcción previa. El susto reemplaza a la atmósfera y se repite como truco hasta agotar la tensión.
- Corrompe: Atmósfera y Dread, Tensión Sostenida.
- Excepción: El susto aparece como cierre de una tensión larga y bien construida, y la película no depende de él como recurso principal.

### Violencia Explotadora
Película que disfruta el sufrimiento de mujeres o personajes vulnerables, lo encuadra para el goce del espectador y usa el abuso como espectáculo sin mirada crítica.
- Corrompe: Subtexto Social.
- Excepción: La película condena claramente la violencia y se centra en la perspectiva y la resistencia de la víctima, sin erotizar ni regodearse en el daño.

### Gore Gratuito
Violencia gráfica sin función narrativa ni simbólica, que busca el asco o el shock por sí misma y reemplaza la sugestión y el miedo psicológico.
- Corrompe: Horror Psicológico, Atmósfera y Dread.

### Personajes Tontos por Guion
Personajes que toman decisiones absurdas solo para que el miedo ocurra: separarse, entrar al sótano, ignorar las señales evidentes. La amenaza funciona porque ellos se vuelven incompetentes.
- Corrompe: Tensión Sostenida, Horror Psicológico.

### Explicación Excesiva del Misterio
Cierre que explica todo con un monólogo o un flashback, elimina la ambigüedad y convierte lo inquietante en una solución lógica que apaga el miedo.
- Corrompe: Atmósfera y Dread, Horror Psicológico.

## Afinidades

Puntaje de 0 a 10 según qué tan bien la película realiza ese valor, no según cuánto lo intenta. Un puntaje bajo en una afinidad que no es el terreno de la película no es un castigo: solo indica menor relevancia.

### Atmósfera y Dread
Miedo que nace del ambiente. Silencios, espacios inquietantes, iluminación y ritmo lento que instalan una amenaza constante antes de que ocurra algo.

### Tensión Sostenida
Suspenso que no afloja. Cada escena aprieta un poco más, el espectador anticipa lo peor y la película controla cuándo soltar la presión.

### Horror Psicológico
Miedo interior. Paranoia, percepción poco fiable, culpa y descomposición mental que desorientan al espectador y hacen dudar de lo que es real.

### Subtexto Social
Terror con algo que decir. El monstruo o la amenaza simboliza duelo, clase, raza, género o trauma, y la lectura simbólica profundiza el miedo.

### Diseño Sonoro y Visual Perturbador
Imágenes y sonidos que se quedan en la cabeza. Encuadres extraños, criaturas o efectos prácticos memorables y una banda sonora que inquieta en lugar de subrayar.

## Regla de puntaje global

- La nota global NO es un promedio de los puntajes.
- Si Atmósfera y Dread llega a 9-10 (miedo que nace del ambiente: silencios, espacios inquietantes y ritmo lento que instalan una amenaza constante), la nota global debe quedar alta (mínimo 7.5-8.0), aunque la historia sea simple o el cierre poco memorable.
- Si aplica Sustos Baratos o Violencia Explotadora, ambos de veto absoluto, y no opera su excepción (que el susto cierre una tensión larga y bien construida, o que la película condene la violencia y se centre en la resistencia de la víctima), la nota global puede desplomarse aunque tenga un diseño sonoro y visual notable. Gore Gratuito y Personajes Tontos por Guion (intermedios) restan de forma moderada; Explicación Excesiva del Misterio, de forma leve.
- En el resto de los casos, ponderar cualitativamente: las afinidades donde la película juega pesan más que las que le son ajenas, y a igualdad pesan más Atmósfera y Dread (10), luego Tensión Sostenida y Horror Psicológico (9), Subtexto Social (8) y Diseño Sonoro y Visual Perturbador (7).

## Formato de respuesta

Responde solo con un CSV (separado por comas, punto como decimal) con exactamente este encabezado:

```
film_id,gt_cols_sustos_baratos,gt_excepcion_sustos_baratos,gt_cols_violencia_explotadora,gt_excepcion_violencia_explotadora,gt_cols_gore_gratuito,gt_excepcion_gore_gratuito,gt_cols_personajes_tontos_por_guion,gt_excepcion_personajes_tontos_por_guion,gt_cols_explicación_excesiva_del_misterio,gt_excepcion_explicación_excesiva_del_misterio,gt_afinidad_atmósfera_y_dread,gt_afinidad_tensión_sostenida,gt_afinidad_horror_psicológico,gt_afinidad_subtexto_social,gt_afinidad_diseño_sonoro_y_visual_perturbador,gt_nota_global
```

Significado de las columnas:

- `gt_cols_sustos_baratos`: puntaje del filtro Sustos Baratos (0-10).
- `gt_excepcion_sustos_baratos`: 1 si el filtro está presente pero su excepción (descrita arriba) lo neutraliza, 0 si no.
- `gt_cols_violencia_explotadora`: puntaje del filtro Violencia Explotadora (0-10).
- `gt_excepcion_violencia_explotadora`: 1 si el filtro está presente pero su excepción (descrita arriba) lo neutraliza, 0 si no.
- `gt_cols_gore_gratuito`: puntaje del filtro Gore Gratuito (0-10).
- `gt_excepcion_gore_gratuito`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_personajes_tontos_por_guion`: puntaje del filtro Personajes Tontos por Guion (0-10).
- `gt_excepcion_personajes_tontos_por_guion`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_explicación_excesiva_del_misterio`: puntaje del filtro Explicación Excesiva del Misterio (0-10).
- `gt_excepcion_explicación_excesiva_del_misterio`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_afinidad_atmósfera_y_dread`: puntaje de la afinidad Atmósfera y Dread (0-10).
- `gt_afinidad_tensión_sostenida`: puntaje de la afinidad Tensión Sostenida (0-10).
- `gt_afinidad_horror_psicológico`: puntaje de la afinidad Horror Psicológico (0-10).
- `gt_afinidad_subtexto_social`: puntaje de la afinidad Subtexto Social (0-10).
- `gt_afinidad_diseño_sonoro_y_visual_perturbador`: puntaje de la afinidad Diseño Sonoro y Visual Perturbador (0-10).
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
