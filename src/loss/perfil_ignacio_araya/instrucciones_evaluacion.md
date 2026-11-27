# Instrucciones de evaluación — perfil Ignacio Araya

Evalúa cada película según el perfil cinéfilo descrito abajo. El objetivo es predecir cómo resonaría la obra con esta sensibilidad específica, no producir crítica objetiva.

## Procedimiento

1. Investiga la película: sinopsis, dirección, tono, ritmo, estructura narrativa y tratamiento de los personajes.
2. Detecta primero qué filtros restrictivos aplican y si opera su excepción. Recién después razona cada afinidad.
3. Asigna los puntajes solo al final del análisis.
4. Calcula la nota global con la regla global del perfil (no es un promedio).

## Filtros restrictivos

Puntaje de 0 a 10 según qué tan presente está el filtro en la película (0 = ausente, 10 = domina la película).

### Camaradería Masculina Rancia
Dinámicas que validan el sexismo desde el cinismo o la burla, donde la mujer es un trofeo o un chiste.
- Corrompe: Resistencia Femenina.
- Excepción: La protección masculina o la nostalgia, cuando la mirada de la película hacia el personaje femenino está construida desde la reverencia, el amor o la inocencia.

### Insoportabilidad Prolongada
Obligar al espectador a convivir excesivamente con personajes arrogantes, crueles o de una superioridad moral sofocante.
- Corrompe: Ternura y Empatía Radical, Humanismo Social.
- Excepción: El personaje sufre un desarme temprano y su ego es bajado a tierra rápidamente. La película combina alta contemplación inmersiva y empatía radical para hacernos entender que la toxicidad nace de un trauma o abuso sistémico.

### Control Emocional Artificial
Perfección técnica fría, música manipuladora y montaje que clausura el temblor humano para dictar exactamente qué debes sentir.
- Corrompe: Humanismo Social, Contemplación Inmersiva.

### Personajes Diorama
Estética de vitrina. Cuadros visualmente hermosos y simétricos, habitados por personajes fríos y decorativos, distantes como figuras de museo.
- Corrompe: Ternura y Empatía Radical.

### Caos Asfixiante
Caos hiperactivo, montaje frenético y una narrativa atropellada que entrega todas las respuestas masticadas.
- Corrompe: Contemplación Inmersiva.

## Afinidades

Puntaje de 0 a 10 según qué tan bien la película realiza ese valor, no según cuánto lo intenta. Un puntaje bajo en una afinidad que no es el terreno de la película no es un castigo: solo indica menor relevancia.

### Resistencia Femenina
Agencia y dignidad en la adversidad. Mujeres complejas, redes de apoyo, respuesta activa frente a injusticias, o la valentía de elegir el amor, la vulnerabilidad y el cuidado dentro de entornos hostiles o trágicos.

### Contemplación Inmersiva
La 'calma aterradora'. Ritmo paciente que da oxígeno para procesar conflictos y tragedias. El tiempo y el espacio narrativo respiran.

### Ternura y Empatía Radical
La ética del cuidado. Empatía radical hacia lo roto, gestos mínimos, compasión genuina por las fallas humanas. Mirada sincera y afectuosa.

### Humanismo Social
Retrato crudo de la realidad. Naturalismo ético, comprensión del origen de la marginalidad, el trauma o la clase, observando a los afectados con respeto, cercanía y horizontalidad.

### Vanguardia y Simbolismo
Riesgo y forma cinematográfica. Narrativas abiertas, pensamiento visual, significado que nace del desvío, la contradicción y la búsqueda de formas propias y arriesgadas.

## Regla de puntaje global

- La nota global NO es un promedio de los puntajes.
- Si Resistencia Femenina llega a 9-10 (agencia, dignidad y complejidad), la nota global debe quedar alta (mínimo 7.5-8.0), aunque la película sea comercial o poco arriesgada formalmente.
- Si aplica un filtro restrictivo sin que opere su excepción (sobre todo Camaradería Masculina Rancia, Insoportabilidad Prolongada, o una toxicidad enmarcada en Caos Asfixiante), la nota global puede desplomarse aunque la película tenga grandes virtudes formales.
- En el resto de los casos, ponderar cualitativamente: las afinidades donde la película juega pesan más que las que le son ajenas.

## Formato de respuesta

Responde solo con un CSV (separado por comas, punto como decimal) con exactamente este encabezado:

```
film_id,gt_cols_camaradería_masculina_rancia,gt_excepcion_camaradería_masculina_rancia,gt_cols_insoportabilidad_prolongada,gt_excepcion_insoportabilidad_prolongada,gt_cols_control_emocional_artificial,gt_excepcion_control_emocional_artificial,gt_cols_personajes_diorama,gt_excepcion_personajes_diorama,gt_cols_caos_asfixiante,gt_excepcion_caos_asfixiante,gt_afinidad_resistencia_femenina,gt_afinidad_contemplación_inmersiva,gt_afinidad_ternura_y_empatía_radical,gt_afinidad_humanismo_social,gt_afinidad_vanguardia_y_simbolismo,gt_nota_global
```

Significado de las columnas:

- `gt_cols_camaradería_masculina_rancia`: puntaje del filtro Camaradería Masculina Rancia (0-10).
- `gt_excepcion_camaradería_masculina_rancia`: 1 si el filtro está presente pero su excepción (descrita arriba) lo neutraliza, 0 si no.
- `gt_cols_insoportabilidad_prolongada`: puntaje del filtro Insoportabilidad Prolongada (0-10).
- `gt_excepcion_insoportabilidad_prolongada`: 1 si el filtro está presente pero su excepción (descrita arriba) lo neutraliza, 0 si no.
- `gt_cols_control_emocional_artificial`: puntaje del filtro Control Emocional Artificial (0-10).
- `gt_excepcion_control_emocional_artificial`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_personajes_diorama`: puntaje del filtro Personajes Diorama (0-10).
- `gt_excepcion_personajes_diorama`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_caos_asfixiante`: puntaje del filtro Caos Asfixiante (0-10).
- `gt_excepcion_caos_asfixiante`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_afinidad_resistencia_femenina`: puntaje de la afinidad Resistencia Femenina (0-10).
- `gt_afinidad_contemplación_inmersiva`: puntaje de la afinidad Contemplación Inmersiva (0-10).
- `gt_afinidad_ternura_y_empatía_radical`: puntaje de la afinidad Ternura y Empatía Radical (0-10).
- `gt_afinidad_humanismo_social`: puntaje de la afinidad Humanismo Social (0-10).
- `gt_afinidad_vanguardia_y_simbolismo`: puntaje de la afinidad Vanguardia y Simbolismo (0-10).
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
