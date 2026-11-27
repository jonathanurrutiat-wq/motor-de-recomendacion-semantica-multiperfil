# Instrucciones de evaluación — perfil Matías Fuentes

Evalúa cada película según el perfil cinéfilo descrito abajo. El objetivo es predecir cómo resonaría la obra con esta sensibilidad específica, no producir crítica objetiva.

## Procedimiento

1. Investiga la película: sinopsis, dirección, tono, ritmo, estructura narrativa y tratamiento de los personajes.
2. Detecta primero qué filtros restrictivos aplican y si opera su excepción. Recién después razona cada afinidad.
3. Asigna los puntajes solo al final del análisis.
4. Calcula la nota global con la regla global del perfil (no es un promedio).

## Filtros restrictivos

Puntaje de 0 a 10 según qué tan presente está el filtro en la película (0 = ausente, 10 = domina la película).

### Acción Digital Sin Peso
Secuencias dominadas por CGI evidente, donde los cuerpos no pesan, nada tiene consecuencias físicas y el espectáculo se siente como una animación sin gravedad.
- Corrompe: Coreografía de Acción Física, Catarsis Heroica.
- Excepción: La película es abiertamente animada o estilizada, y su artificio digital es una decisión estética coherente que mantiene el riesgo y el peso dramático de cada escena.

### Montaje Ilegible
Cámara temblorosa y cortes tan rápidos que el espectador no entiende quién golpea a quién ni dónde ocurre la escena. El caos oculta la falta de coreografía.
- Corrompe: Coreografía de Acción Física, Ritmo Cinético.

### Cinismo Autoparódico
Película que se burla de su propio género con chistes constantes y guiños al espectador, y rompe la tensión cada vez que algo importante está por ocurrir.
- Corrompe: Catarsis Heroica, Mundo Inmersivo y Épico.

### Villano Sin Amenaza
Antagonistas planos, caricaturescos o sin motivación creíble, que nunca representan un peligro real para el héroe y hacen que el conflicto carezca de tensión.
- Corrompe: Catarsis Heroica.

### Exposición Verbosa
Tramas sobrecargadas de diálogo explicativo, reglas del universo repetidas y escenas de reunión que frenan la acción para justificar una historia innecesariamente compleja.
- Corrompe: Ritmo Cinético.

## Afinidades

Puntaje de 0 a 10 según qué tan bien la película realiza ese valor, no según cuánto lo intenta. Un puntaje bajo en una afinidad que no es el terreno de la película no es un castigo: solo indica menor relevancia.

### Coreografía de Acción Física
Peleas, persecuciones y acrobacias construidas con cuerpos reales y planos legibles. Cada golpe tiene peso, el espacio se entiende y el talento físico de los intérpretes es protagonista.

### Ritmo Cinético
Energía narrativa constante. La película avanza con escenas eficientes, sin relleno, y alterna clímax y respiro con precisión para mantener la adrenalina.

### Catarsis Heroica
Satisfacción emocional del héroe que se levanta, sacrifica algo y vence. Momentos de triunfo ganados con esfuerzo, que provocan ganas de aplaudir.

### Mundo Inmersivo y Épico
Escala y construcción de mundo. Escenarios memorables, reglas coherentes, banda sonora que eleva el espectáculo y la sensación de estar dentro de una aventura grande.

### Carisma y Química de Reparto
Protagonistas con presencia magnética y duplas o equipos con química genuina, cuyas bromas, lealtades y rivalidades hacen disfrutable la película entre escenas de acción.

## Regla de puntaje global

- La nota global NO es un promedio de los puntajes.
- Si Coreografía de Acción Física llega a 9-10 (cuerpos reales, planos legibles y peso en cada golpe), la nota global debe quedar alta (mínimo 7.5-8.0), aunque la historia sea simple o los personajes poco memorables.
- Si aplica Acción Digital Sin Peso (sin que opere su excepción) o Montaje Ilegible, ambos de veto absoluto, la nota global puede desplomarse aunque la película tenga gran escala o un elenco carismático. Los filtros intermedios (Cinismo Autoparódico, Villano Sin Amenaza) restan de forma moderada y Exposición Verbosa, de forma leve.
- En el resto de los casos, ponderar cualitativamente: las afinidades donde la película juega pesan más que las que le son ajenas, y a igualdad pesan más Coreografía de Acción Física (10), luego Ritmo Cinético y Catarsis Heroica (9), Mundo Inmersivo y Épico (8) y Carisma y Química de Reparto (7).

## Formato de respuesta

Responde solo con un CSV (separado por comas, punto como decimal) con exactamente este encabezado:

```
film_id,gt_cols_acción_digital_sin_peso,gt_excepcion_acción_digital_sin_peso,gt_cols_montaje_ilegible,gt_excepcion_montaje_ilegible,gt_cols_cinismo_autoparódico,gt_excepcion_cinismo_autoparódico,gt_cols_villano_sin_amenaza,gt_excepcion_villano_sin_amenaza,gt_cols_exposición_verbosa,gt_excepcion_exposición_verbosa,gt_afinidad_coreografía_de_acción_física,gt_afinidad_ritmo_cinético,gt_afinidad_catarsis_heroica,gt_afinidad_mundo_inmersivo_y_épico,gt_afinidad_carisma_y_química_de_reparto,gt_nota_global
```

Significado de las columnas:

- `gt_cols_acción_digital_sin_peso`: puntaje del filtro Acción Digital Sin Peso (0-10).
- `gt_excepcion_acción_digital_sin_peso`: 1 si el filtro está presente pero su excepción (descrita arriba) lo neutraliza, 0 si no.
- `gt_cols_montaje_ilegible`: puntaje del filtro Montaje Ilegible (0-10).
- `gt_excepcion_montaje_ilegible`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_cinismo_autoparódico`: puntaje del filtro Cinismo Autoparódico (0-10).
- `gt_excepcion_cinismo_autoparódico`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_villano_sin_amenaza`: puntaje del filtro Villano Sin Amenaza (0-10).
- `gt_excepcion_villano_sin_amenaza`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_cols_exposición_verbosa`: puntaje del filtro Exposición Verbosa (0-10).
- `gt_excepcion_exposición_verbosa`: 1 si el filtro está presente pero algo en la película lo neutraliza (este filtro no tiene una excepción definida), 0 si no.
- `gt_afinidad_coreografía_de_acción_física`: puntaje de la afinidad Coreografía de Acción Física (0-10).
- `gt_afinidad_ritmo_cinético`: puntaje de la afinidad Ritmo Cinético (0-10).
- `gt_afinidad_catarsis_heroica`: puntaje de la afinidad Catarsis Heroica (0-10).
- `gt_afinidad_mundo_inmersivo_y_épico`: puntaje de la afinidad Mundo Inmersivo y Épico (0-10).
- `gt_afinidad_carisma_y_química_de_reparto`: puntaje de la afinidad Carisma y Química de Reparto (0-10).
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
