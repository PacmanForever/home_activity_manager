# Requisits de Home Activity Manager

## 1. Objectiu

Crear una integració local de Home Assistant per centralitzar en un únic dispositiu la configuració i la gestió de cada electrodomèstic no intel·ligent o bústia. La integració pot fer servir entitats que ja existeixen a Home Assistant com a fonts de dades, especialment un sensor de potència d'un interruptor, però la detecció del cicle o de l'arribada de correu, l'estat, la configuració i les accions han de pertànyer al dispositiu gestionat per la integració.

L'usuari no ha de necessitar crear automatitzacions o blueprints externs per detectar l'inici o el final del cicle ni per executar les accions configurades.

Les agrupacions de primer nivell són `climate`, `large_appliances`, `animal_care`, `openings`, `sun_protection`, `deliveries`, `electronics`, `small_appliances` i `security`. `large_appliances` reuneix rentadores, assecadores, rentaplats, neveres i congeladors; `animal_care` conté l'aquari. `electronics` conté pantalles, equips audiovisuals, consoles i ordinadors. `small_appliances` conté aparells genèrics controlats per interruptor i aspiradors robòtics amb entitat `vacuum`. `security` conté sistemes d'alarma amb detecció per interruptor o entitat `alarm_control_panel`. Cada agrupació conté classes d'aparell i, sota cada classe, les modalitats de detecció amb el seu perfil concret. Les entrades auxiliars i les accions disponibles es declaren explícitament a cada perfil; no totes estan disponibles en totes les modalitats. L'estructura ha de permetre afegir perfils futurs sense repartir condicions específiques per perfil entre els fluxos, el runtime i les plataformes d'entitats.

## 2. Identitat del projecte

- **Nom visible**: Home Activity Manager
- **Domini**: `home_activity_manager`
- **Tipus**: integració personalitzada de Home Assistant, distribuïble amb HACS
- **Funcionament**: local; sense API externa ni credencials
- **Font d'activitat**: una entitat de Home Assistant determinada per la modalitat seleccionada
- **Agrupacions inicials**: `climate`, `large_appliances`, `animal_care`, `openings`, `sun_protection`, `deliveries`, `electronics`, `small_appliances`, `security`
- **Idioma font**: anglès
- **Idiomes de la interfície**: anglès, castellà i català

El domini es manté diferenciat de `appliance_cycle`, que ja fa servir una altra integració.

## 3. Gestió de dispositius

La integració ha de permetre:

- **Crear** un dispositiu per a cada electrodomèstic, amb nom i tipus propis.
- **Modificar** la configuració d'un dispositiu existent sense crear-ne un duplicat. El nom, les fonts, els valors i les accions s'han de poder canviar després de la configuració inicial, però el tipus general i la modalitat d'activitat són immutables; per canviar-los cal crear un dispositiu nou.
- **Eliminar** un dispositiu de la integració i retirar-ne les entitats del registre de Home Assistant quan ja no hi hagi cap entrada que les faci servir.
- Agrupar els dispositius individuals sota un dispositiu pare compartit per categoria general, no per perfil concret. Cada entrada de configuració correspon a una categoria i pot contenir diversos aparells. Cada aparell conserva les seves entitats, l'estat runtime i la configuració; el pare només existeix mentre hi ha almenys un aparell d'aquella categoria.
- Mantenir cada aparell i la seva configuració aïllats dels altres, encara que comparteixin la mateixa integració.
- Recuperar les entrades configurades després d'un reinici de Home Assistant.

Eliminar un dispositiu de la integració no ha d'esborrar entitats, helpers, temporitzadors ni scripts creats o gestionats per l'usuari.

## 4. Configuració de cada dispositiu

Cada dispositiu ha de tenir una configuració pròpia amb els camps següents.

### Jerarquia d'agrupacions

La jerarquia canònica de configuració és **agrupació de primer nivell → classe d'aparell → modalitat/perfil**. Aquest arbre s'ha de mantenir coherent amb `APPLIANCE_GROUPS` i els perfils registrats, i s'ha de documentar igualment al README. Els selectors del flux mostren aquests nivells en passos successius i ordenen alfabèticament les agrupacions, les classes i les modalitats segons les etiquetes traduïdes a l'idioma actiu. En la creació inicial, el formulari demana el nom, una àrea opcional i l'agrupació; en afegir un dispositiu des de les opcions d'una agrupació existent, demana el nom i una àrea opcional i mostra l'agrupació corresponent com a valor de només lectura. En tots dos casos, l'àrea triada s'aplica només al dispositiu nou i no s'hereta de les entitats font. Si no se'n tria cap, el dispositiu queda sense àrea i no es modifica cap àrea existent. Les accions de gestió de dispositius també s'ordenen alfabèticament segons les etiquetes de l'idioma actiu.

```text
Climatització (climate)
|-- Aire condicionat
|   |-- Sensor de contacte/obertura (air_conditioner_contact)
|   `-- Sensor de potència (air_conditioner_power)
|   `-- Entitat climate (air_conditioner_climate)
|-- Ventilador
|   |-- Sensor de potència (fan_power)
|   |-- interruptor (fan_switch)
|   `-- Entitat fan (fan_entity)
`-- Termòstat
	`-- Entitat climate (thermostat_climate)

Grans electrodomèstics (large_appliances)
|-- Rentadora -- Sensor de potència (laundry)
|-- Assecadora -- Sensor de potència (dryer)
|-- Rentaplats -- Sensor de potència (dishwasher)
|-- Nevera
|   |-- Sensor de potència (refrigerator)
|   `-- Interruptor (refrigerator_switch)
`-- Congelador
	|-- Sensor de potència (refrigerator)
	`-- Interruptor (refrigerator_switch)

Cura d'animals (animal_care)
`-- Aquari
	|-- Interruptor (aquarium_plug)
	`-- Sensor de potència (aquarium_power)

Obertures (openings)
|-- Porta
|   |-- Sensor de contacte (opening)
|   `-- Entitat cover (opening_cover)
|-- Corredís -- Sensor de contacte (opening)
|-- Finestra -- Sensor de contacte (opening)
`-- Accés
	|-- Sensor de contacte (access_contact)
	`-- Entitat cover principal (opening_cover)

Protecció solar (sun_protection)

`-- Tendal
	|-- Sensor de contacte (sun_protection_contact)
	`-- Entitat cover (sun_protection_cover)

Lliuraments (deliveries)
`-- Bústia
	|-- Contacte de portella (mailbox_slot)
	`-- Moviment interior (mailbox_motion)

Electrònica (electronics)
|-- Pantalla (screen)
|   |-- Interruptor (screen_switch)
|   `-- Media player (screen_media_player)
|-- Equip audiovisual (av_equipment)
|   |-- Interruptor (av_equipment_switch)
|   `-- Media player (av_equipment_media_player)
|-- Consola (console)
|   `-- Interruptor (console_switch)
`-- Ordinador (computer; PC o NAS)
	`-- Interruptor (computer_switch)

Petits electrodomèstics (small_appliances)
|-- Genèric
|   `-- Interruptor (generic_switch)
`-- Aspirador robòtic (robot_vacuum)
	`-- Entitat vacuum (robot_vacuum_vacuum)

Seguretat (security)
`-- Sistema d'alarma (alarm_system)
	|-- Interruptor (alarm_switch)
	`-- Panell de control d'alarmes (alarm_control_panel)
```

Els noms entre parèntesis són identificadors de perfil, no nivells addicionals. Els perfils de rentat i refrigeració comparteixen ara `large_appliances` sense canviar els identificadors ni la configuració de cada aparell. `aquarium_plug` requereix un interruptor com a font d'activitat; `aquarium_power` requereix un sensor de potència i pot tenir un interruptor de control opcional. Tots dos poden exposar lectures opcionals de lluminositat, temperatura de l'aigua, pH i nivell d'aigua; la lluminositat és una lectura, no un control d'entitat `light`. Porta, corredís i finestra comparteixen el perfil de contacte `opening`; només la porta convencional ofereix també `opening_cover`, on el cover representa la mateixa porta. La classe Access ofereix el contacte `access_contact` o un cover principal `opening_cover`, amb pany opcional i sense una segona persiana associada. La persiana associada és una capacitat opcional del perfil de porta per contacte, no una classe de protecció solar. Blind deixa d'estar disponible en les noves configuracions de protecció solar, però les entrades legacy amb classe `blind` han de continuar sent editables.

### 4.1 Flux de configuració

La creació segueix la jerarquia d'agrupació, classe i modalitat definida a «Jerarquia d'agrupacions» i després presenta els passos de sensors, paràmetres i accions. El primer formulari demana el nom, una àrea opcional i l'agrupació. En afegir des de les opcions d'una entrada agrupada, el formulari demana el nom, permet triar una àrea opcional i mostra l'agrupació corresponent preomplerta i de només lectura abans de seleccionar la classe i la modalitat. En tots dos fluxos, l'àrea triada s'aplica només al nou dispositiu; si s'omet, no s'assigna cap àrea. No es canvien les àrees dels aparells existents ni s'hereta l'àrea d'una entitat font. Els registres antics sense nom propi mostren la classe traduïda com a fallback. Abans d'eliminar un dispositiu, es demana confirmar-ho marcant una casella; enviar el formulari sense marcar-la mostra un error i no modifica la configuració ni retira les entitats. Tancar o cancel·lar el formulari tampoc no modifica la configuració. En editar, el tipus i la modalitat existents es mostren fixos juntament amb el nom, i se segueix amb sensors, paràmetres i accions. Les accions compartides del grup es configuren separadament a les opcions de l'entrada agrupada.

1. **Tipus i nom**: seleccionar el tipus general i definir-ne el nom.
2. **Modalitat d'activitat**: seleccionar la font d'activitat entre les disponibles per al tipus.
3. **Sensors**: seleccionar la font d'activitat obligatòria i les entrades compatibles.
4. **Paràmetres**: mostrar els llindars, temporitzacions i opcions aplicables.
5. **Accions**: mostrar els grups d'accions disponibles, que poden quedar buits.

Els passos segueixen la navegació estàndard cap endavant dels fluxos de Home Assistant; no cal afegir controls personalitzats per tornar a pantalles anteriors. En editar, es mostra la configuració desada. La validació s'ha de mostrar al pas corresponent abans de completar el flux. Cada perfil declara les seves fonts obligatòries i opcionals, paràmetres, grups d'accions i entitats de sortida.

Després de seleccionar el tipus i la modalitat, els passos de sensors, paràmetres i accions són independents per a cada perfil (combinació de tipus i modalitat). Cada perfil té identificadors de pas, formularis, camps, selectors i labels propis. No s'han de compartir pantalles, definicions de sensors ni labels entre perfils, encara que es repeteixin; una etiqueta opcional o obligatòria s'ha d'escriure directament al formulari de cada perfil i no derivar-se de condicions dinàmiques. Es pot reutilitzar lògica interna de validació o runtime sempre que no torni a unificar les definicions visibles dels formularis.

Aquest flux és el lloc central per configurar tot el comportament propi de l'electrodomèstic. Les automatitzacions externes no poden ser un requisit de funcionament. Es poden seleccionar entitats o accions ja existents a Home Assistant, inclosos scripts com a accions opcionals, però la integració ha de controlar directament la detecció de cicle i el moment d'execució de les accions.

### 4.2 Entitats d'entrada

- **Potència**: selector d'una entitat de potència de Home Assistant; obligatori en les modalitats per potència i opcional en les altres modalitats d'aparells endollats. Cal interpretar `W`/`kW` i ignorar lectures no vàlides sense fallar. HAM sempre crea un wrapper propi «Potència actual», igual que per a l'energia, i mai no hi afegeix «(HAM Proxy)». La font original es conserva sense alterar-ne l'associació; si una versió anterior l'havia associat directament al dispositiu HAM, se'n desfà aquesta associació antiga.
- **Energia**: selector opcional d'un sensor d'energia existent en aparells endollats. Si es selecciona, es mostra el seu total en kWh; altrament, si hi ha potència, es calcula un total persistent. Les dues acumulacions són independents i canviar de font pot canviar el total visible; un sensor extern no disponible no provoca un canvi automàtic de font. Quan hi ha potència, el botó de reinici continua disponible amb o sense sensor extern i posa a zero el total exposat per la integració. Amb una font externa, es guarda la lectura actual com a base i els increments posteriors es mostren com a consum des del reinici; l'entitat font no s'escriu ni es modifica.
- **Sensor de contacte/obertura de l'AC**: selector obligatori només al perfil `air_conditioner_contact`; no s'ofereix als perfils `air_conditioner_power` ni `thermostat_climate`. `on` significa AC en funcionament i `off` aturat; les transicions actualitzen l'estat de funcionament.
- **Obertura de porta de nevera**: selector obligatori dels perfils `refrigerator` i `refrigerator_switch`; reflecteix l'estat de porta i inicia o cancel·la l'alarma de porta oberta.
- **Interruptor de nevera**: al perfil `refrigerator`, selector opcional d'un interruptor controlable que no altera la detecció per potència. Al perfil `refrigerator_switch`, l'interruptor és obligatori, controla l'alimentació i és també la font binària d'activitat (`on` inicia i `off` finalitza el període).
- **Arribada de correu**: `mailbox_motion` requereix un sensor binari de moviment interior i `mailbox_slot` un sensor binari a la portella d'entrada. Una transició `off`→`on` després d'haver observat `off` indica una arribada; l'estat inicial `on` no ha de generar una arribada falsa.
- **Porta principal de la bústia**: selector opcional dels dos perfils de bústia. Si es configura, l'obertura neteja «pendent de recollir» i cancel·la els recordatoris; si s'omet, l'estat pendent només es pot netejar amb el botó manual i no s'ofereixen recordatoris que depenen de la porta.
- **Porta**: per contacte, requereix un contacte d'obertura i pot incloure un pany opcional i cap o una persiana associada. La persiana associada selecciona exactament una font (contacte o entitat `cover`), mai totes dues; el contacte de la persiana ha de ser diferent del contacte de la porta. Els selectors opcionals han de permetre esborrar la selecció directament; si se seleccionen totes dues fonts, l'usuari n'ha de poder esborrar una i continuar. En mode `cover`, l'entitat és la porta mateixa i no es mostra una segona font de persiana. Quan n'hi ha una, la porta i la persiana tenen sensors independents de durada d'obertura; el sensor de la persiana només existeix mentre hi ha una font associada.
- **Accés**: requereix un contacte (`access_contact`) o un cover principal (`opening_cover`); el pany és opcional en tots dos modes. Amb cover, només els estats estables `open` i `closed` defineixen l'estat i el període obert; `opening` i `closing` no acaben ni inicien l'interval. No s'afegeix una segona persiana associada.
- **Pany i persiana associada**: els hooks de pany bloquejat/desbloquejat i persiana oberta/tancada només s'executen en canvis d'estat estables de la font configurada. Un cover que es mou no es considera encara obert o tancat.
- **Obertura de porta per a bugaderia**: selector opcional per a rentadora, rentaplats i assecadora; activa estat de porta i «pendent de buidar».
- **Interruptor de control**: selector opcional en aparells endollats. La integració n'exposa el control; només determina l'activitat si és la font seleccionada.
- **Alarma**: `alarm_switch` requereix un interruptor, i `alarm_control_panel` requereix una entitat del domini corresponent. No s'ofereixen entrades de potència ni energia. El panell nadiu continua essent la font d'activitat; si no té dispositiu pare, s'associa directament al dispositiu HAM, i si ja en té un se'n conserva l'associació i es crea un proxy controlable al dispositiu HAM que reflecteix l'estat i reenvia les ordres suportades. El panell original no es modifica.
- **Electrònica**: `screen_switch`, `av_equipment_switch`, `console_switch` i `computer_switch` requereixen un interruptor com a font d'activitat. `screen_media_player` i `av_equipment_media_player` requereixen una entitat `media_player`. Els perfils admeten potència i energia acumulada opcionals només com a lectures. En mode interruptor, `on` inicia l'activitat i `off` l'acaba; en mode `media_player`, `off` és inactiu i qualsevol altre estat disponible és actiu. `unknown` i `unavailable` no provoquen transicions. La classe `computer` és la classe visible «Ordinador» per a PCs i NAS. La consola no ofereix modalitat `media_player`.
- **Ventilador per entitat fan** (`fan_entity`): requereix una entitat `fan`. `on` inicia l'activitat i `off` l'acaba; canviar la velocitat mentre és `on` no reinicia el cicle. `unknown` i `unavailable` no provoquen transicions. Potència i energia acumulada són lectures opcionals. La font es representa al dispositiu HAM i se'n reenvien els controls compatibles segons la regla de la secció 5.
- **Petits electrodomèstics** (`generic_switch`, `robot_vacuum_vacuum`): el perfil genèric requereix un interruptor com a font d'activitat i pot incloure potència i energia opcionals només com a lectures. L'aspirador robòtic requereix una entitat `vacuum`; `cleaning`, `returning` i `paused` indiquen activitat, `idle` i `docked` indiquen inactivitat, i `error`, `unknown` i `unavailable` no provoquen transicions. La font `vacuum` es representa i es controla des del dispositiu HAM; els controls compatibles es reenvien a la font original. Tots dos perfils ofereixen les accions comunes d'inici/final i no creen «Pendent de buidar» ni temps restant estimat.
- **Aquari**: `aquarium_plug` requereix un interruptor com a font d'activitat; `aquarium_power` requereix un sensor de potència i admet un interruptor de control opcional. Ambdós perfils admeten un sensor opcional d'energia acumulada i lectures opcionals d'il·luminància, temperatura de l'aigua, pH i nivell d'aigua. Sense sensor acumulat, el total es calcula a partir de la potència quan el perfil la té configurada.

Les fonts obligatòries depenen de la modalitat seleccionada. La classe Aire condicionat ofereix contacte/obertura (`air_conditioner_contact`), potència (`air_conditioner_power`) i `climate` (`air_conditioner_climate`); la classe Termòstat ofereix `climate` (`thermostat_climate`). El contacte és obligatori només en la modalitat de contacte i l'entitat climate només en les modalitats climate. Només la font seleccionada determina l'activitat. No es requereixen helpers externs: la integració proporciona les entitats de sortida de la secció 5. Les fonts seleccionades són externes i mai no s'han d'esborrar ni canviar de propietat d'integració. La regla de representació i duplicació de la secció 5 s'aplica a tots els dominis i perfils. Els inputs usats només internament, com el moviment d'arribada de la bústia, no es mostren ni s'associen al dispositiu HAM. En descarregar o retirar la configuració, es desfà una associació directa només si l'entitat encara és al dispositiu HAM.

### 4.3 Detecció del cicle per potència

Tots els paràmetres de durada configurables s'expressen en segons. Els valors s'han de poder ajustar individualment per dispositiu, però no és obligatori modificar-los. La integració els aplica automàticament quan es crea el dispositiu. Els valors per defecte són els mostrats a les captures:

| Paràmetre | Valor inicial | Unitat | Comportament |
| --- | ---: | --- | --- |
| Llindar de potència d'inici | 4 | W | La potència ha de superar el llindar durant la histèresi d'inici per considerar que l'aparell ha començat. |
| Histèresi d'inici | 15 | s | Temps durant el qual la potència s'ha de mantenir per sobre del llindar d'inici. |
| Llindar de potència de finalització | 1 | W | La potència ha de baixar del llindar durant la histèresi de finalització per considerar que l'aparell ha acabat. |
| Histèresi de finalització | 60 | s | Temps durant el qual la potència s'ha de mantenir per sota del llindar de finalització. |
| Temps màxim de funcionament | buit | s | Opcional; buit desactiva l'avís de temps màxim. |

La configuració ha d'evitar canvis d'estat repetits per oscil·lacions breus de potència. Un cop iniciat un cicle, lectures entre els llindars d'inici i finalització no l'han de marcar com acabat. La validació ha d'impedir una configuració incoherent en què el llindar de finalització sigui igual o superior al d'inici. Els dos llindars han d'estar entre 0 i 20.000 W.

Totes les histèresis, durades màximes, retards i intervals configurables han d'estar entre 0 i 86.400 segons. El temps màxim de funcionament, els retards i els intervals obligatoris han de ser superiors a zero; els camps opcionals buits continuen desactivats.

Cada dispositiu pot tenir un **temps màxim de funcionament** configurable en segons. Si no s'especifica cap valor, aquesta protecció queda desactivada. El temps es compta des de l'inici confirmat del cicle. En superar-lo, la integració ha d'executar una sola vegada les accions de temps màxim configurades per a aquell cicle, si n'hi ha. La superació del límit no ha de marcar per si sola el cicle com a acabat ni apagar automàticament l'interruptor; qualsevol apagada s'ha de configurar explícitament com una acció.

### 4.4 Perfils de tipus i comportaments addicionals

Els tipus s'han de definir en un registre de perfils extensible. Cada perfil declara fonts d'entrada, grups de paràmetres, grups d'accions, capacitats i entitats de sortida. Els fluxos i les plataformes han de derivar-ne els camps visibles; no han d'acumular condicions específiques disperses per nom de tipus. Els perfils de rentadora, rentaplats i assecadora es mantenen separats encara que facin servir avui els mateixos detectors i grups. Afegir un tipus nou que faci servir una estratègia existent ha de requerir registrar-ne el perfil i traduccions; només una estratègia nova requereix un detector nou.

- **Aire condicionat per sensor de contacte/obertura** (`air_conditioner_contact`): el sensor és la font binària de funcionament. Les transicions `off`→`on` i `on`→`off` inicien i finalitzen respectivament el període actiu. La potència i l'energia són opcionals; no es creen «pendent de buidar» ni temps restant estimat.
- **Aire condicionat per potència** (`air_conditioner_power`): usa llindars/histèresi de potència per detectar activitat. No es creen «pendent de buidar» ni temps restant estimat.
- **Aire condicionat per entitat `climate`** (`air_conditioner_climate`): requereix una entitat `climate` existent i conserva els controls originals. Si l'entitat no té dispositiu, s'associa directament al dispositiu gestionat sense crear-ne una segona; si ja té dispositiu, aquest no es modifica i es crea un proxy nadiu controlable al dispositiu gestionat. En tots dos casos, l'entitat original continua pertanyent a la integració d'origen. `off` indica aturat i qualsevol altre mode indica activitat, també quan `hvac_action` és inactiu. Potència, energia i interruptor són opcionals i no alteren la font d'activitat. No es creen «pendent de buidar» ni temps restant estimat.
- **Termòstat per entitat `climate`** (`thermostat_climate`): requereix una entitat `climate` existent. Si l'entitat no té dispositiu, s'associa directament al dispositiu gestionat i no es crea una segona entitat. Si ja té dispositiu, aquest no es modifica i es crea un proxy nadiu al dispositiu gestionat que reflecteix l'estat i els controls estàndard i els reenvia a l'entitat original. En tots dos casos, l'entitat continua pertanyent a la integració d'origen. L'activitat segueix el mode de la climate (`off` versus qualsevol mode actiu), també quan `hvac_action` és inactiu.
- **Pantalla i equip audiovisual** (`screen_switch`, `screen_media_player`, `av_equipment_switch`, `av_equipment_media_player`), **consola** (`console_switch`) i **ordinador** (`computer_switch`): cada perfil declara explícitament el seu interruptor o entitat `media_player` requerida. Potència i energia acumulada són lectures opcionals i no alteren l'activitat. En els perfils `media_player`, si la font no té dispositiu s'associa directament al dispositiu HAM; si ja en té, conserva l'associació i HAM crea un proxy nadiu que reflecteix l'estat i els controls estàndard i reenvia les ordres suportades. L'entitat original continua pertanyent a la integració d'origen.
- **Ventilador per potència** (`fan_power`): requereix un sensor de potència i detecta l'activitat amb els llindars i les histèresis configurables. Pot incloure un sensor d'energia acumulada opcional. Exposa l'estat de funcionament i la durada de l'últim període actiu, sense «Pendent de buidar» ni temps restant estimat.
- **Ventilador per interruptor** (`fan_switch`): requereix un interruptor i detecta activitat amb el seu estat (`on` inicia i `off` finalitza). Potència i energia són lectures auxiliars opcionals i no alteren la font d'activitat. Exposa l’interruptor controlable, l'estat de funcionament i la durada de l'últim període actiu.
- **Nevera per potència** (`refrigerator`): requereix sensor de potència i contacte de porta. La potència detecta activitat del compressor i el contacte detecta l'obertura. Pot incloure opcionalment un interruptor controlable, que no canvia la detecció per potència ni genera alarmes si s'apaga. Les accions d'inici/final segueixen l'activitat del compressor. No s'hi creen «pendent de buidar» ni temps restant estimat. Només s'ofereix l'alarma configurable de porta oberta.
- **Nevera per interruptor** (`refrigerator_switch`): requereix un interruptor que controla l'alimentació i és la font binària d'activitat; també requereix un contacte separat de porta. `on` inicia i `off` finalitza el període actiu i executa les accions corresponents. La potència i l'energia són opcionals; no es creen temps restant ni alarmes d'interruptor apagat o compressor inactiu. Manté l'alarma configurable de porta oberta.
- **Aquari** (`aquarium_plug`, `aquarium_power`): l'interruptor o el sensor de potència seleccionat determina l'activitat. Els sensors opcionals de lluminositat, temperatura de l'aigua, pH i nivell d'aigua només proporcionen lectures i no alteren la detecció.
- **Sistema d'alarma** (`alarm_switch`, `alarm_control_panel`): el primer perfil segueix `on`/`off` de l'interruptor i el segon segueix els estats del panell. Els estats `armed_*` indiquen armat, `triggered` manté actiu el període però no indica que continuï armat, i `disarmed` finalitza el període. Els estats transitoris, desconeguts o no disponibles no forcen transicions. Tots dos perfils exposen l'estat binari «Armada» i la durada de l'últim període armat; el perfil de panell també exposa l'estat de l'alarma amb valors canònics, traduïts a la interfície per a la visualització. No hi ha lectures d'energia. Les accions d'armat i desarmat són comunes; només el perfil de panell admet l'acció d'alarma disparada.
- **Bústia amb moviment** (`mailbox_motion`): el moviment interior detecta l'arribada de correu. La porta principal, opcional, és independent del sensor d'arribada i neteja l'estat pendent quan s'obre.
- **Bústia amb portella** (`mailbox_slot`): un sensor de contacte/obertura de la portella d'entrada detecta l'arribada de correu. La porta principal, opcional, és independent d'aquest sensor i neteja l'estat pendent quan s'obre.
- En tots dos perfils de bústia, una arribada posa «pendent de recollir» a `on`, reinicia el recompte i activa les accions d'arribada. Els recordatoris configurats només s'inicien quan hi ha una porta principal configurada i consta tancada; si el correu arriba amb la porta oberta, es programen quan aquesta es tanca. Sense aquesta porta, el botó manual neteja l'estat pendent. El sensor d'arribada no s'interpreta com un inici o final de cicle.
- **Alarma de porta de nevera**: retard per defecte de 120 s; després de l'avís inicial es repeteix cada 900 s fins a 3 repeticions addicionals. Els comptadors de repeticions de totes les alarmes són enters de 0 a 100. Tancar la porta rearma l'alarma.
- Els temporitzadors i recomptes d'alarmes es persisteixen i es restauren sense ràfegues després d'un reinici. Una transició `unknown`/`unavailable` no es considera resolució ni genera una alarma falsa.

### 4.5 Accions

Cada dispositiu pot tenir llistes locals d'accions de Home Assistant configurables i editables, compatibles amb les accions estàndard de Home Assistant. L'usuari ha de poder afegir, eliminar i reordenar diverses accions. Les llistes poden quedar buides sense impedir que el dispositiu detecti i mostri els cicles. A més, cada entrada agrupada pot tenir llistes d'accions compartides pels seus dispositius.

Les accions configurables al nivell d'agrupació són la unió ordenada dels grups d'acció (`action_groups`) dels perfils descendents de `APPLIANCE_GROUPS`. Un hook s'ofereix si almenys un perfil del grup el suporta. En runtime, cada appliance només l'executa si el seu perfil el declara, la capacitat corresponent està configurada i la seva pròpia entitat emet el canvi pertinent; no es tracta d'una difusió de l'acció a tots els membres. Això permet oferir pany bloquejat/desbloquejat i persiana oberta/tancada al grup `openings` sense executar-los als perfils que no tenen aquests inputs. Els hooks particulars continuen configurant-se localment a l'appliance, amb camps condicionats a la capacitat configurada. Les opcions globals obsoletes o no suportades no s'han d'executar.

Quan es produeix un hook per a un appliance, s'executen primer les accions compartides del grup i després les accions locals d'aquell appliance. Les accions compartides s'executen per cada appliance i el seu propi esdeveniment, no una única vegada coordinada per a tot el grup. Una llista local buida no desactiva les accions globals. Les opcions globals s'han de conservar en editar o eliminar un dispositiu membre mentre l'entrada de grup continuï existint.

Les accions compartides no defineixen un calendari ni un recompte de repeticions globals. Cada hook es desencadena segons la font d'activitat pròpia del dispositiu i els paràmetres aplicables. Quan un hook depèn de temporitzadors o recomptes, cada dispositiu aporta els seus: les accions de temps màxim només s'activen si aquell dispositiu té un temps màxim configurat; els recordatoris pendents fan servir el seu retard, interval i màxim de repeticions; les alarmes de porta i compressor fan servir els retards, intervals i límits propis del dispositiu; l'alarma d'interruptor s'activa immediatament i fa servir el seu interval i límit de repeticions. Aquests valors es configuren als paràmetres del dispositiu, no a les opcions d'accions de l'agrupació. El recompte indica repeticions addicionals després de l'execució inicial i ha de ser un enter de 0 a 100; amb 3 repeticions addicionals es permeten fins a 4 execucions totals per dispositiu. La UI i el README han d'explicar aquest comportament per als hooks corresponents.

Les plantilles de les accions compartides reben `ham_device_name`, el nom del dispositiu gestionat, `ham_device_area_name`, la seva àrea assignada o `None` si no n'hi ha, i `ham_source_class`, la classe configurada de l'aparell traduïda a l'idioma de Home Assistant. Aquests valors descriuen l'aparell de l'acció, no l'entitat que l'ha desencadenada. Quan una entitat d'entrada configurada provoca l'acció, `ham_source_entity_id` conté l'ID d'aquesta entitat original, no el del wrapper de la integració. Les accions iniciades per temporitzador reben `ham_source_class`, però no defineixen `ham_source_entity_id`. Per exemple, `{{ ham_device_area_name or ham_device_name }}` mostra l'àrea i, si no n'hi ha, el nom del dispositiu; `{{ ham_source_entity_id | default('temporitzador', true) }}` mostra l'entitat d'origen o «temporitzador». Els noms anteriors `ham_appliance_name` i `ham_area_name` continuen disponibles com a àlies. Aquestes variables s'han de passar a cada execució, diferenciades per appliance.

- **Accions en finalitzar l'activitat**: s'executen quan la font de detecció confirma que l'activitat s'ha aturat. En neveres per potència, això correspon a l'aturada del compressor; en neveres per interruptor, a passar l’interruptor a `off`.
- **Accions en iniciar l'activitat**: s'executen quan la font de detecció confirma que l'activitat ha començat. En neveres per potència, això correspon a l'inici del compressor; en neveres per interruptor, a passar l’interruptor a `on`. Exemples: enviar una notificació, anunciar un missatge de veu o iniciar un temporitzador.
- **Accions d'alarma**: als perfils `alarm_switch` i `alarm_control_panel`, les accions d'armat i desarmat s'executen en les transicions confirmades corresponents. `alarm_control_panel` també admet una acció en entrar a `triggered`. Els estats inicials durant la configuració o la restauració no executen accions d'armat/desarmat; canviar entre modes `armed_*` no reinicia el període ni torna a executar l'acció d'armat.
- **Accions en superar el temps màxim**: s'executen una sola vegada quan un cicle actiu supera el temps màxim configurat. Exemple: enviar una notificació. Aquest grup és independent de les accions de finalització.
- **Accions mentre està pendent de buidar**: grup opcional disponible quan s'ha configurat un sensor de porta. En finalitzar el cicle, si «pendent de buidar» continua `on`, s'espera l'interval configurat abans de la primera execució. Després es repeteixen cada X segons mentre la porta continuï tancada i no s'hagi assolit el màxim; cada interval de repetició es compta des que acaba l'execució anterior. L'interval X ha de ser un nombre enter positiu i el nombre màxim de repeticions un enter entre 0 i 100; els valors per defecte són 900 segons (15 minuts) i 3 repeticions. El límit compta només les execucions posteriors a la inicial; amb 3 repeticions, hi ha com a màxim 4 execucions en total. En obrir-se la porta, l'estat es neteja i les accions pendents es cancel·len immediatament. En assolir el màxim, les repeticions s'aturen encara que la porta continuï tancada i «pendent de buidar» es manté `on` fins que s'obri.
- **Alarma d'interruptor apagat**: disponible només en perfils que declarin aquesta capacitat. Les neveres no ofereixen aquesta alarma; l'interruptor de la nevera per potència és únicament un control opcional.
- **Alarma de porta de nevera**: acció pròpia del tipus nevera, disponible amb contacte configurat; s'executa després del retard de porta oberta i repeteix segons els paràmetres del perfil fins al màxim. Tancar la porta rearma el grup.
- **Arribada de correu**: acció pròpia dels perfils de bústia, executada en detectar una arribada. Les accions de «pendent de recollir» segueixen el retard, interval i màxim de repeticions configurats, i es cancel·len en obrir-se la porta principal.

Les accions locals són configuració de cada dispositiu i les globals són configuració explícita de l'agrupació; no s'han de codificar com a scripts fixos ni compartir implícitament. La integració les ha d'executar directament en l'ordre configurat quan detecti els canvis de cicle o de porta, sense dependre d'una automatització o blueprint extern. No s'han de solapar dues execucions del mateix hook per appliance. Es poden invocar scripts existents si l'usuari els selecciona, però no són obligatoris. Els errors d'una acció s'han de registrar sense interrompre la resta d'accions ni la detecció de cicles, i sense exposar dades sensibles.

## 5. Entitats i associació amb el dispositiu

- Cada electrodomèstic configurat ha d'aparèixer com un dispositiu propi al registre de dispositius de Home Assistant.
- Els dispositius comparteixen un dispositiu pare per categoria general, no per perfil concret. El pare no conté entitats pròpies; cada aparell continua tenint el seu dispositiu independent com a fill. Només es registren categories amb aparells configurats i desapareixen en eliminar l'últim aparell de cada categoria.
- Totes les entitats de sortida creades per la integració han d'estar associades al dispositiu de l'electrodomèstic i ser visibles des de la seva pàgina.
- **Definició de HAM Proxy**: un HAM Proxy és una còpia creada perquè Home Assistant no pot associar una entitat font al dispositiu de l'aparell, sigui perquè ja pertany a un altre dispositiu o perquè no té `unique_id` i no disposa d'una entrada al registre d'entitats. La font conserva la seva associació o estat original i HAM crea una entitat separada al dispositiu de l'aparell. Una font amb entrada al registre però sense dispositiu pare es pot associar directament al dispositiu HAM sense duplicar-la, excepte la potència i l'energia, que sempre tenen wrappers propis HAM. Un wrapper que HAM crea per aplicar-hi comportament propi no és un HAM Proxy, encara que es basi en una font externa. La potència sempre es representa amb «Potència actual» i mai no porta el marcador de proxy. Un proxy `cover` per a una persiana associada s'anomena segons el seu rol com a «Persiana (HAM Proxy)», independentment de la classe de dispositiu de la font. Només els HAM Proxies porten el sufix traduït ` (HAM Proxy)`; el domini o el sufix no converteixen per si sols una sortida en proxy. Els proxies s'han de nomenar com les altres entitats segons les recomanacions de Home Assistant: `has_entity_name=True`, nom propi curt i traduït mitjançant `translation_key`; no han d'heretar el nom de l'entitat font. Totes les entitats creades per HAM assignen un entity ID llegible amb el nom configurat de l'aparell i la clau anglesa de la capacitat (per exemple, un aparell anomenat «Peixera» rep `button.peixera_energy_reset`), independentment de l'idioma de la interfície i de l'UUID intern de l'aparell. Si no hi ha nom configurat, s'utilitza la classe o l'identificador del perfil. Home Assistant resol possibles conflictes i conserva les personalitzacions de l'usuari. Les actualitzacions no canvien els IDs ja registrats i no es fan migracions ni renombraments automàtics. La identitat pròpia i estable és el `unique_id` de HAM, basat en l'aparell i la capacitat representada, mai en l'ID de la font. Substituir la font conserva el mateix `unique_id` i el registre manté l'`entity_id` existent.
- **Regla d'associació i duplicació de fonts visibles**: per a cada input que el perfil declara representable a la UI, excepte la potència i l'energia externa acumulada, si l'entitat font té una entrada al registre però no dispositiu pare, s'associa directament al dispositiu HAM i no se'n crea una còpia. Si ja pertany a un altre dispositiu, o no té `unique_id` i no es pot associar al dispositiu HAM, la font es manté intacta i HAM crea un proxy visible al dispositiu de l'aparell. L'excepció és el contacte principal d'una finestra (`opening` amb classe `window`): sempre es representa amb un proxy HAM de classe `window`, i la font no s'associa ni es modifica. La potència sempre es mostra amb un wrapper HAM «Potència actual», sense associar directament ni canviar la font, i sense afegir mai el marcador «(HAM Proxy)». Si una versió anterior l'havia associat directament a aquest dispositiu HAM, es desfà aquesta associació antiga. La regla general inclou interruptors, contactes i entitats natives `climate`, `media_player`, `cover`, `lock`, `fan` i `vacuum`, i sensors no relacionats amb potència; la font continua pertanyent a la seva integració d'origen. L'excepció d'energia acumulada és el sensor extern, que es manté intacte i sense reassignar perquè HAM necessita un wrapper per aplicar-hi la base de reinici. Una entrada que el perfil usa només per a càlculs interns i no mostra a la UI no s'associa ni genera proxy. Les sortides calculades per HAM, com «En funcionament», durades, estats pendents, botons i energia acumulada local, no són proxies.
- **Wrapper d'energia acumulada externa**: quan se selecciona un sensor extern d'energia acumulada, HAM crea sempre un wrapper per mostrar el valor en kWh ajustat amb la base de reinici local. El wrapper existeix per proporcionar el reinici sense modificar ni reassignar la font, no per resoldre una limitació d'associació de dispositius; per tant, no és un HAM Proxy i s'anomena «Energia consumida». L'energia calculada localment a partir de potència també s'anomena «Energia consumida» i no és un proxy. En actualitzar, es conserva l'`entity_id` registrat; els IDs antics poden mantenir `_ham_proxy` fins que l'usuari els regeneri manualment des del dispositiu i revisi les referències.
- **Cicle de vida i representació**: les fonts originals mai no s'esborren. En descarregar o retirar la configuració, HAM desfà només les associacions directes que encara apunten al dispositiu HAM i retira els proxies obsolets propis. Els proxies visibles per defecte respecten les preferències d'ocultació de l'usuari. Les còpies font-backed reflecteixen canvis, `unknown`, `unavailable`, desaparició i recuperació; les entitats de control reenvien les ordres suportades a la font. L'AC per contacte es representa amb l'estat «En funcionament» i no duplica el seu sensor d'entrada; el moviment de bústia només s'utilitza internament. Les sortides «Porta», «Portella» i altres sortides declarades conserven la semàntica del perfil i només són proxy quan realment dupliquen una font per mantenir-la al dispositiu original.
- **Actualització dels wrappers**: cada wrapper declarat pel perfil ha d'actualitzar el valor quan canvia la seva font, incloent-hi `unknown`, `unavailable`, desaparició i recuperació. Una font `unknown` es representa com a desconeguda; una font `unavailable` o absent, com a no disponible. Els valors de potència i energia es normalitzen a W i kWh. L'última potència vàlida pot conservar-se internament, però no s'ha de mostrar com a lectura actual mentre la font és desconeguda o no disponible. La detecció i la persistència del cicle continuen independents d'aquesta representació.
- **Potència actual** i **Energia consumida**: es creen segons les entrades configurades, independentment de la modalitat. L'energia es mostra en kWh, des d'un wrapper d'un sensor extern o calculada i persistent a partir de potència; en tots dos casos s'anomena «Energia consumida». La potència sempre es representa amb un wrapper HAM «Potència actual», independentment de l'associació de la font i sense el marcador «(HAM Proxy)». El botó es diu «Reinicia “Energia consumida”».
- **Energia consumida en l'últim cicle**: cada perfil amb cicles detectables exposa aquesta entitat quan té configurat un sensor de potència o d'energia acumulada. Abans del primer cicle mesurable és desconeguda; en acabar un cicle, publica el seu consum i manté aquest resultat durant el següent cicle. Si hi ha sensor acumulat, calcula la diferència entre l'inici i el final del cicle; si no n'hi ha, integra la potència durant l'activitat confirmada. Si el sensor acumulat seleccionat no proporciona una diferència vàlida, no hi ha resultat per aquell cicle ni canvi automàtic a potència. El valor es persisteix i és independent del total acumulat i del seu reinici.
- **Reinici de l'energia exposada**: si el perfil exposa energia consumida i hi ha un sensor de potència configurat, es crea el botó «Reinicia “Energia consumida”» per posar a zero el total visible de la integració. Amb energia local, reinicia l'acumulació calculada. Amb un sensor extern seleccionat, fixa una base a la lectura actual i mostra els increments posteriors; no modifica ni escriu a l'entitat externa. La base es conserva després de reiniciar Home Assistant i s'aplica només a la mateixa entitat font.
- **Durada de l'últim període actiu**: sensor de sortida amb la durada del període d'activitat més recent detectat.
- **Durada de l'últim període armat**: als dos perfils d'alarma, el sensor de durada mostra l'últim període complet des que es va armar fins que es va desarmar. Els canvis entre estats `armed_*` no el reinicien; `triggered` el manté actiu fins que el panell passa a `disarmed`. El valor completat es restaura després de reiniciar Home Assistant.
- **Estat d'alarma**: només per a `alarm_control_panel`, sensor que reflecteix l'estat canònic actual de la font seleccionada i en segueix la disponibilitat. Home Assistant tradueix a la interfície els estats estàndard (`armed_away`, `armed_home`, `disarmed`, etc.) sense canviar els valors interns.
- **Durada d'obertura**: les etiquetes dels sensors indiquen explícitament el temps durant el qual cada element ha romàs obert. Mesuren l'interval en estat estable obert, no el temps que ha trigat el motor a obrir.
- **Durada d'obertura**: les etiquetes dels sensors indiquen explícitament que mesuren l'últim període complet en què cada element ha estat obert. Mentre l'element continua obert, es conserva el valor del període completat anterior; abans del primer tancament, el valor és desconegut. Mesuren l'interval en estat estable obert, no el temps que ha trigat el motor a obrir.
- **Durada del desbloqueig**: quan un perfil d'obertura té un pany opcional configurat, exposa un sensor amb la durada de l'últim període complet en què el pany ha estat desbloquejat. Mentre continua desbloquejat es conserva el valor completat anterior; abans del primer bloqueig posterior, el valor és desconegut. Els estats transitoris no acaben l'interval i el valor es restaura després de reiniciar Home Assistant. Sense pany configurat, no es crea l'entitat.
- **Estat del pany**: quan un perfil d'obertura té un pany configurat, exposa un sensor binari amb classe `lock`; segons la semàntica de Home Assistant, `on` indica desbloquejat i `off` bloquejat. Els estats transitoris conserven l'últim estat estable; els estats `unknown` i `unavailable` es representen com a desconeguts/no disponibles. No es crea l'entitat si no hi ha pany configurat.
- **Temps restant estimat**: només es crea per perfils de cicle que en poden oferir una estimació útil. No es crea per AC ni nevera.
- **Estat (funcionament)**: cada aparell elèctric té una entitat binària pròpia que indica si hi ha activitat segons l'estratègia declarada pel perfil, separada dels wrappers d'entrada i amb identificador estable.
- **Classe de dispositiu de les obertures**: les entitats binàries creades per HAM fan servir `door` per a portes i corredissos, `window` per a finestres i `opening` per a Access i les posicions de protecció solar. El contacte principal de finestra sempre té un proxy HAM per exposar la classe `window`; les altres fonts associades directament conserven la classe assignada per la integració d'origen.
- **Estat i durada (obert/tancat)**: les entitats binàries de porta, corredís, finestra, Access i tendal han d'identificar la classe: «Estat de la porta», «Estat del corredís», «Estat de la finestra», «Estat de l'accés» i «Estat del tendal», respectivament. Una persiana associada s'ha d'anomenar «Estat de la persiana», separada de l'estat principal. Aquests noms han d'estar traduïts a tots els idiomes de la interfície. Cada capa té la seva durada d'obertura independent, mesurada entre estats estables `open` i `closed`; `opening` i `closing` conserven l'estat anterior. La durada d'Access amb cover és el temps que l'obertura roman oberta, no el temps de funcionament del motor. La durada de persiana només s'exposa si hi ha una font de persiana associada i es restaura després de reiniciar Home Assistant.
- **Porta**: si el perfil usa un contacte de porta configurat, entitat binària de sortida que en reflecteix l'estat.
- **Portella de bústia**: només per a `mailbox_slot`, entitat binària de sortida que reflecteix si el contacte de la portella d'arribada és obert o tancat. És diferent de l'entitat Porta, que representa l'obertura de la porta principal per recollir el correu.
- **Pendent de buidar**: per als perfils de bugaderia amb sensor de porta i per als perfils de bústia; mai per AC o nevera. A les bústies indica correu pendent de recollir, independent de l'estat obert/tancat de la portella i de la porta principal.
- **Neteja manual de l'estat pendent**: quan un dispositiu té un estat «pendent de buidar», la integració ha de crear-hi també un botó propi per posar-lo manualment a `off`, independentment dels sensors. Aquesta acció de recuperació ha de funcionar encara que el sensor associat falli o no estigui disponible, i ha de cancel·lar els recordatoris pendents i reiniciar-ne el recompte.
- **Interruptor**: si el perfil admet un interruptor i se n'ha seleccionat un, entitat de switch associada que en reflecteix l'estat i permet activar-lo o desactivar-lo. Al perfil `refrigerator`, és opcional i no substitueix la detecció per potència; al perfil `refrigerator_switch`, és obligatori i també és la font de detecció d'activitat.
- **Entitats d'alarma**: les alarmes de nevera es representen amb els grups d'acció i els sensors d'estat declarats pel perfil; els perfils d'alarma exposen «Armada», la durada de l'últim període armat i, quan s'utilitza un panell, «Estat de l'alarma». No es creen entitats de bugaderia per reaprofitar-les.
- Quan hi ha sensor d'obertura, «Pendent de buidar» passa a `on` en iniciar un cicle i es manté en acabar-lo, fins que el sensor físic indiqui que la porta s'ha obert; llavors passa a `off`. Si la porta s'obre durant un cicle de bugaderia, no s'executa l'acció «buidat»; si es tanca mentre el cicle continua i aquest acaba amb la porta confirmada tancada, l'estat torna a `on` perquè una obertura intermèdia per afegir càrrega no suprimeixi els avisos posteriors. Una porta oberta o no disponible en acabar el cicle no activa l'estat. En una bústia, «Pendent de buidar» passa a `on` en detectar correu i a `off` en obrir la porta principal o prémer el botó manual. Sense contacte de porta no es crea l'entitat Porta; en bugaderia tampoc es crea «Pendent de buidar», però la bústia manté aquesta entitat i el botó manual.
- Un switch auxiliar a `off` no finalitza el període actiu; només ho fa quan l’interruptor és la font d'activitat seleccionada.
- En iniciar un cicle, el temps restant estimat és la durada de l'últim cicle completat menys el temps transcorregut des de l'inici del cicle actual. S'ha d'actualitzar durant el cicle i no pot baixar de zero.
- Si encara no s'ha completat cap cicle, el temps restant estimat ha de ser desconegut/no disponible, no un valor inventat. L'estimació es basa només en l'últim cicle completat i s'ha d'identificar com a estimació, no com a mesura garantida.
- El sensor de potència i el sensor d'obertura seleccionats continuen sent les fonts de dades originals; les entitats de sortida i la gestió del cicle queden centralitzades al dispositiu de l'electrodomèstic.
- No s'han de crear helpers, scripts ni automatitzacions externes per representar estats o fer funcionar la lògica essencial de la integració.
- El nom i el tipus de cada aparell han de ser visibles i distingibles quan hi ha més d'un dispositiu configurat.
- Els identificadors d'entitat han de ser estables davant de canvis de llindars, accions o altres opcions.

## 6. Persistència i actualitzacions

- La configuració de dispositius, entitats vinculades, llindars, histèresis i accions s'ha de desar a les entrades de configuració de Home Assistant.
- Les entrades de configuració fan servir el mecanisme de versions i el hook `async_migrate_entry` de Home Assistant. La versió 14 accepta el format actual d'entrada agrupada desat amb versió 1 o 13 amb una actualització de versió sense canviar-ne les dades ni les opcions. Els formats antics previs a les entrades agrupades no s'adapten automàticament. Les migracions futures s'afegiran quan un canvi del format desat ho requereixi.
- La integració ha de persistir l'estat actiu del cicle, les marques temporals d'inici i dels temporitzadors d'histèresi, l'energia acumulada, la durada de l'últim cicle completat (inclòs el període armat d'una alarma), l'estat «pendent de buidar», el nombre de repeticions ja executades i la data/hora prevista del proper avís.
- En reiniciar Home Assistant, s'ha de restaurar aquest estat i calcular els temps transcorreguts a partir de les marques temporals guardades; no s'han de reiniciar el cicle, el temps màxim, l'estimació de temps restant ni els intervals d'avís. Les accions d'inici del cicle ja executades no s'han de repetir.
- Després de restaurar, la integració ha de tornar a subscriure's a les entitats d'entrada i comprovar-ne l'estat actual. Si la porta és oberta, ha de netejar «pendent de buidar» i cancel·lar els avisos pendents. Si una entitat encara no està disponible, ha de conservar l'estat restaurat i esperar que torni a estar disponible, sense inferir una finalització.
- Si un avís de «pendent de buidar» ha vençut mentre Home Assistant era aturat i la porta continua tancada, es pot executar un únic avís de recuperació immediat; s'han d'ometre altres intervals vençuts sense enviar una ràfega i reprendre la cadència a partir del proper venciment futur. L'avís de recuperació compta dins del màxim configurat.
- El temps màxim configurat i l'estat d'avís ja executat del cicle actual s'han de conservar després d'un reinici, per evitar perdre el límit o repetir l'acció d'avís.
- Modificar una opció ha d'actualitzar només el dispositiu afectat i les seves entitats.
- La integració ha d'actualitzar-se davant de canvis de les entitats d'entrada sense fer sondeig de xarxa innecessari.
- Si una entitat seleccionada desapareix o queda no disponible, el dispositiu ha de continuar carregat i crear un issue de Repairs per a l'entitat. Si diversos dispositius comparteixen la mateixa entitat, només es crea un issue per entitat. Durant l'arrencada de Home Assistant, els estats inicials no disponibles no han de generar avisos transitoris; les fonts es reavaluen quan Home Assistant acaba d'arrencar. En recuperar-se, l'issue s'ha d'eliminar.

## 7. Seguretat i privadesa

- No es recullen ni s'envien dades a serveis externs.
- No es demanen credencials.
- Les accions només s'executen en resposta als canvis de cicle del dispositiu i segons la configuració de l'usuari.
- Els errors i registres no han d'incloure dades personals innecessàries.

## 8. Criteris d'acceptació

1. Es poden crear dos o més electrodomèstics i cadascun té dispositiu, valors i accions independents.
2. Es poden modificar i eliminar dispositius des de Home Assistant sense perdre ni esborrar entitats externes seleccionades.
3. Amb els valors inicials dels perfils de potència, l'activitat comença quan se supera 4 W durant 15 segons i acaba quan baixa d'1 W durant 60 segons; un interruptor auxiliar no altera el cicle.
4. Els valors de llindar i histèresi es poden editar per dispositiu i persisteixen després de reiniciar Home Assistant.
5. Tots els perfils amb cicle exposen les mateixes accions d'inici i de final del cicle, sense etiquetar-les segons l'entitat o font que detecta l'activitat. S'executen separadament, en l'ordre configurat, i poden incloure notificacions, missatges de veu i operacions de temporitzador.
6. Els selectors d'entrada obligatòria i opcional corresponen al perfil triat; es pot crear un AC per contacte sense potència ni un AC per potència sense contacte.
7. El dispositiu exposa potència i energia segons les entrades seleccionades; no hi ha «Pendent de buidar» ni «Temps restant estimat» en AC o nevera.
8. En rentadora, rentaplats i assecadora, quan hi ha sensor de porta, «Pendent de buidar» passa a `on` en iniciar el cicle i només torna a `off` quan s'obre la porta. Si la porta s'obre durant el cicle, es tanca i el cicle acaba amb la porta tancada, torna a `on` al final; si acaba amb la porta oberta o no disponible, no s'activa.
9. Cada dispositiu que tingui «Pendent de buidar» exposa un botó propi per posar l'estat a `off` manualment i cancel·lar els avisos; en una bústia, aquesta acció també acaba el cicle i executa les accions de final.
10. L'energia calculada s'acumula durant la vida del dispositiu i es conserva després de reiniciar Home Assistant. Amb sensor de potència, el botó de reinici existeix tant si hi ha un sensor extern seleccionat com si no i posa a zero el total exposat. Amb una font externa, aquesta no canvia: es guarda la lectura existent com a base i només es mostren els increments posteriors. La base es restaura després d'un reinici i no es reutilitza si canvia la font.
11. En iniciar un nou cicle després d'haver-ne completat un, el temps restant comença a partir de la durada de l'últim cicle i es redueix segons el temps transcorregut del cicle actual.
12. Abans de disposar d'un cicle completat, el temps restant és desconegut/no disponible; no es mostra una estimació fictícia.
13. Si Home Assistant es reinicia durant un cicle, l'estat de funcionament continua actiu, la durada i el temps restant es calculen des de les marques temporals originals i no es repeteixen les accions d'inici ja executades.
14. Una lectura de potència invàlida no provoca una fallada de la integració. Si una entitat d'entrada configurada falta o és `unknown`/`unavailable`, la integració continua carregada i crea un avís de Repairs per a aquella entitat; quan torna a estar disponible, elimina l'avís.
15. Els canvis breus de potència no generen inicis o finalitzacions falsos si no es compleix la histèresi corresponent.
16. Quan s'ha configurat un temps màxim, en superar-lo s'executen una sola vegada les accions específiques d'avís; el cicle no es dona per acabat ni l'interruptor s'apaga automàticament.
17. Si hi ha accions de «pendent de buidar», la primera s'executa 900 segons (15 minuts) després de finalitzar el cicle, només si l'estat continua actiu; després es repeteixen cada X segons fins al màxim o fins que s'obre la porta.
18. El nombre màxim compta les repeticions posteriors a l'execució immediata inicial; amb el valor per defecte de 3, les accions s'executen com a màxim 4 vegades.
19. El retard inicial per defecte i l'interval per defecte entre repeticions són de 900 segons (15 minuts), modificables per dispositiu.
20. En assolir el màxim, les repeticions s'aturen però «pendent de buidar» continua actiu fins que s'obre la porta.
21. Si una acció periòdica dura més que l'interval configurat, no se solapa una segona execució del mateix grup; el següent interval comença quan acaba l'execució anterior. La finalització d'una acció de recordatori o alarma obsoleta no modifica l'estat ni els venciments d'una condició posterior.
22. Si Home Assistant es reinicia mentre «pendent de buidar» és actiu, l'estat i el nombre de repeticions es restauren; es respecta el proper venciment i, si ja ha passat, s'executa com a màxim un avís de recuperació sense superar el límit ni crear una ràfega.
23. Es pot completar la configuració amb nom, tipus i sensor de potència, sense sensor de porta ni switch, deixant el temps màxim i les accions buits i mantenint els llindars per defecte.
24. La creació mostra cinc passos: tipus/nom, modalitat, sensors, paràmetres i accions. En editar es mostren tipus i modalitat fixos amb el nom, seguits de sensors, paràmetres i accions.
25. Si es configura un interruptor, el seu estat es reflecteix i es pot controlar des de la pàgina del dispositiu; si no se'n configura cap, la integració funciona igualment sense crear aquesta entitat.
26. Un dispositiu funciona amb la seva configuració pròpia sense que l'usuari hagi de crear automatitzacions, blueprints o helpers externs per detectar cicles, representar-ne l'estat o executar les accions.
27. Una acció fallida no impedeix executar les accions posteriors ni altera la detecció del cicle.
28. Tots els textos visibles de la interfície tenen traducció completa en anglès, castellà i català.
29. Es conserva la icona de marca actual; no cal substituir-la per cap de les propostes `docs/home_activity_manager_icon_option_1.svg` o `docs/home_activity_manager_icon_option_2.svg`.
30. Les modalitats de climatització requereixen la font seleccionada i només mostren les entrades declarades al perfil: el contacte/obertura és obligatori a `air_conditioner_contact` i no apareix als perfils `air_conditioner_climate`, `thermostat_climate` ni `air_conditioner_power`; `air_conditioner_climate` i `thermostat_climate` requereixen una entitat `climate`.
31. Els perfils d'AC no creen «Pendent de buidar» ni «Temps restant estimat»; potència i energia depenen de les entrades seleccionades.
32. La nevera per potència (`refrigerator`) exigeix potència i contacte de porta, admet un interruptor de control opcional sense substituir la detecció per potència, crea estat de funcionament i porta, executa les accions comunes d'inici/final quan comença i s'atura el cicle del compressor, no crea «Pendent de buidar» ni temps restant, i només ofereix l'alarma de porta oberta.
33. L'alarma de porta de nevera permet un avís inicial més N repeticions addicionals; tancar la porta rearma l'alarma.
34. Rentadora, rentaplats i assecadora tenen perfils separats encara que comparteixin capacitats. Un perfil futur pot declarar paràmetres i accions diferents sense afegir condicions duplicades a cada capa.
35. Es poden configurar els perfils `mailbox_motion` i `mailbox_slot` amb el seu sensor d'arribada sense seleccionar una porta principal; quan es configura, el contacte de porta és separat del sensor d'arribada.
36. Després d'observar el sensor d'arribada apagat, cada transició a `on` inicia el cicle de bústia, executa les accions comunes d'inici i activa «Pendent de buidar»; l'estat inicial `on` o un estat no disponible no genera una arribada falsa.
37. El cicle de bústia dura mentre hi ha correu pendent. Obrir la porta principal configurada o prémer el botó de buidatge acaba el cicle, executa les accions comunes de final, neteja «Pendent de buidar» i cancel·la recordatoris. Sense porta configurada, el botó és la via per acabar el cicle i no hi ha recordatoris dependents de la porta. Si arriba correu amb la porta oberta, l'estat queda pendent però els recordatoris esperen que la porta es tanqui.
38. La nevera per interruptor (`refrigerator_switch`) exigeix switch i contacte de porta; l’interruptor determina l'activitat del cicle i les accions comunes d'inici/final s'executen quan passa a `on` i `off`. Pot mostrar potència i energia auxiliars i ofereix només l'alarma de porta oberta; ni l’interruptor ni l'interruptor opcional de `refrigerator` generen alarmes d'apagat.
39. En editar una entrada existent, el tipus i la modalitat es mostren però no es poden canviar; el nom, les fonts, els paràmetres i les accions es poden editar. Per canviar-los cal crear una entrada nova.
40. En crear o editar un perfil de bústia, si s'ha seleccionat el contacte opcional de la porta principal, aquest i el sensor d'arribada han de ser entitats diferents; si se selecciona la mateixa entitat, el flux mostra un error i no desa la configuració.
41. El perfil `mailbox_slot` exposa l'estat obert/tancat del sensor de contacte/obertura de portella com una entitat «Portella» separada de «Porta». El perfil `mailbox_motion` no crea aquesta entitat.
42. Tots els perfils que admeten un interruptor exposen, quan n'hi ha un de seleccionat, un grup d'accions i paràmetres independents per a l'interruptor apagat. El primer avís és immediat, se'n poden configurar N repeticions addicionals, no s'envien repeticions després de `on` i l'estat, recompte i venciment es restauren després d'un reinici.
43. Cada categoria té un pas de modalitat i opcions de traducció propis; cada perfil té identificadors de pas, formularis de sensors, paràmetres i accions, i labels de traducció independents. Les proves han de recórrer totes les categories i perfils i confirmar que els formularis i les claus de traducció estan aïllats, inclosa la indicació explícita «(optional)» o «(opcional)» als camps opcionals.
44. Cada input es representa amb la sortida pròpia del perfil quan n'hi ha; no s'han de crear wrappers visibles per al sensor de pala de l'AC ni per als sensors d'entrada de la bústia. Cada aparell elèctric conserva «En funcionament»; cada bústia conserva «Pendent de buidar» i les sortides «Porta»/«Portella» aplicables.
45. Les proves comproven que només es creen els wrappers declarats pel perfil i que els wrappers obsolets de l'AC i la bústia s'eliminen del registre. Les sortides derivades segueixen les seves fonts; les lectures `unknown`, `unavailable`, la desaparició i la recuperació no han de finalitzar falsament el cicle ni mostrar valors antics com a actuals.
46. Rentadora, rentaplats, assecadora i bústia ofereixen una acció opcional quan es buida la càrrega o es recull el correu. S'executa una sola vegada quan l'estat pendent passa a net per l'obertura de la porta o pel botó de buidatge, i no s'executa si no hi havia res pendent. En bugaderia, obrir la porta mentre el cicle continua no es considera un buidatge i no executa aquesta acció; si la porta es tanca, el pendent es reactiva en acabar el cicle.
47. La jerarquia d'agrupació → classe d'aparell → modalitat/perfil és la mateixa al flux, a `APPLIANCE_GROUPS`, al README i a aquest document; no hi ha arbres contradictoris.
48. Les opcions d'accions de grup mostren la unió ordenada dels hooks suportats per almenys un perfil descendent. Cada appliance només executa hooks del seu perfil quan la capacitat i la font corresponents estan configurades; els hooks globals obsolets o incompatibles no s'executen.
49. Per a cada esdeveniment d'un appliance, les accions globals s'executen abans que les accions locals. La mateixa configuració global executada per dos appliances rep variables pròpies de cadascun; `ham_device_area_name` pot ser `None`, `ham_source_class` conté la classe traduïda de l'aparell, i `ham_source_entity_id` només es passa quan hi ha una entitat d'origen.
50. La unió d'accions de `large_appliances` inclou els hooks de bugaderia i refrigeració, inclosos «pendent de buidar» i «buidat»; cada perfil només executa els hooks que declara.
51. L'aquari es configura a `animal_care` amb `aquarium_plug` o `aquarium_power`, pot exposar les lectures opcionals de lluminositat, temperatura de l'aigua, pH i nivell d'aigua, i no ofereix classes de petits electrodomèstics sense classe definida.
50. La configuració de grup es pot editar sense esborrar-la en editar o retirar un membre. El flux explica visualment, amb ajudes natives localitzades, la jerarquia, la unió de hooks, l'ordre i les variables de plantilla en anglès, castellà i català.

51. Per a qualsevol input visible que el perfil declara representable, llevat del sensor extern d'energia acumulada i de potència, una font amb entrada al registre però sense dispositiu pare s'associa directament al dispositiu HAM sense duplicar-la; una font ja assignada o sense `unique_id` conserva el seu estat/associació i rep un HAM Proxy quan Home Assistant no permet associar-la directament. Els inputs només interns no tenen entitat visible ni associació directa. Un sensor de potència sempre es representa amb un wrapper HAM propi anomenat «Potència actual», sense associar directament ni modificar la font i sense portar mai el marcador «(HAM Proxy)»; si una versió anterior l'havia associat directament al dispositiu HAM, se'n desfà aquesta associació antiga. Un sensor extern d'energia acumulada sempre rep un wrapper amb base de reinici, encara que no tingui pare; el wrapper s'anomena «Energia consumida» i no és un HAM Proxy. L'energia calculada localment tampoc no és un proxy. Cada HAM Proxy visible té un nom propi curt i traduït acabat en ` (HAM Proxy)`. Totes les entitats creades per HAM assignen IDs en anglès basats en el `unique_id` estable, independentment de l'idioma de la interfície i de les etiquetes traduïdes; Home Assistant resol possibles conflictes. Els IDs d'entitat ja registrats, inclosos els personalitzats o creats amb versions anteriors, no es canvien en actualitzar i no es migren automàticament. El `unique_id` de HAM es basa en l'aparell i la capacitat representada, no en l'ID de la font; substituir la font conserva aquesta identitat i Home Assistant manté l'`entity_id` registrat. Les sortides calculades i els wrappers no porten el marcador de proxy. Les fonts mantenen la propietat d'integració i HAM desfà les associacions directes només si encara apunten al seu dispositiu.
52. La categoria Climatització inclou la classe Ventilador amb els perfils `fan_power` i `fan_switch`. El primer requereix un sensor de potència i fa servir la histèresi; el segon requereix un interruptor i segueix `on`/`off`. Les lectures auxiliars no poden substituir la font triada, i tots dos perfils ofereixen estat de funcionament, durada de l'últim període i accions d'inici/final.
53. Cada perfil amb cicles detectables exposa «Energia consumida en l'últim cicle» quan té configurat potència o energia acumulada. El valor no s'actualitza durant un cicle actiu, és desconegut fins al primer cicle mesurable i es restaura després d'un reinici. Amb sensor acumulat es calcula el delta entre les fronteres confirmades del cicle; altrament s'integra la potència mentre l'activitat és confirmada. Un sensor acumulat invàlid no provoca fallback a potència. L'entitat usa kWh i no altera l'energia total ni el seu reinici.
54. `electronics` ofereix les classes `screen`, `av_equipment`, `console` i `computer`; pantalla i equip audiovisual admeten `switch` o `media_player`, mentre consola i ordinador (PC/NAS, visible com «Ordinador» en català) només admeten `switch`. Les fonts d'activitat són obligatòries, potència i energia acumulada són lectures opcionals i no substitueixen la font. `off` acaba l'activitat de `media_player`, qualsevol altre estat disponible l'inicia o la manté i `unknown`/`unavailable` no provoca una transició. Fonts sense dispositiu s'associen directament; fonts ja associades conserven el dispositiu i reben un proxy nadiu amb controls estàndard reenviats. Cada perfil completa el cicle CRUD i té claus de traducció en anglès, castellà i català.
55. `climate → fan` ofereix `fan_power`, `fan_switch` i `fan_entity`. `fan_entity` requereix una entitat registrada del domini `fan`; `on` inicia l'activitat, `off` l'acaba i els canvis de velocitat no reinicien el cicle. Els estats `unknown`/`unavailable` no provoquen transicions. La font conserva els controls i segueix la regla d'associació directa o proxy controlable; les proves cobreixen la validació del domini, l'associació directa i el reenviament dels controls estàndard.
56. `small_appliances` ofereix `generic_switch` i `robot_vacuum_vacuum`. El primer requereix un interruptor i permet potència/energia auxiliars opcionals; el segon requereix una entitat `vacuum`. Tots dos tenen les accions comunes d'inici/final i completen les proves CRUD amb traduccions en anglès, castellà i català.
57. El cicle de `robot_vacuum_vacuum` tracta `cleaning`, `returning` i `paused` com a actius, `idle` i `docked` com a inactius, i `error`, `unknown` i `unavailable` no causen transicions. El flux rebutja entitats registrades d'un domini incorrecte. L'entitat `vacuum` queda representada i controlable al dispositiu HAM: associació directa si no té dispositiu pare, o proxy amb controls compatibles si ja pertany a un altre dispositiu. Les proves de proxy verifiquen l'estat i la bateria, llistes de velocitat i el reenviament d'inici, pausa, aturada, retorn a la base, neteja puntual, localització, velocitat del ventilador i ordre del fabricant.
58. En crear el primer aparell o afegir-ne un a una agrupació existent, l'àrea és opcional i s'aplica només al dispositiu nou; ometre-la el deixa sense àrea i no modifica els dispositius existents.
59. Els llindars de potència accepten de 0 a 20.000 W i el d'inici ha de ser superior al de finalització; les histèresis, els temps màxims, els retards i els intervals accepten fins a 86.400 segons, amb valors positius per als camps obligatoris; els comptadors de repeticions accepten enters de 0 a 100. Els formularis i la validació rebutgen valors fora d'aquests límits.
60. `security` ofereix `alarm_switch` i `alarm_control_panel`, tots dos sense entrades de potència/energia i amb accions d'armat i desarmat; només el perfil de panell té acció de dispar. Els estats `armed_*` indiquen armat, `triggered` manté actiu el període, `disarmed` el finalitza, i els estats transitoris o no disponibles no el finalitzen. «Armada» només és cert en estats armats; el sensor d'estat conserva el valor canònic i Home Assistant en mostra traduïts els estats estàndard. La durada de l'últim període complet es restaura després de reiniciar. El panell original es representa directament si no té dispositiu pare o amb un proxy controlable si ja pertany a un altre dispositiu. Les transicions entre modes armats no reinicien el període ni repeteixen l'acció d'armat. Les proves cobreixen configuració CRUD, transicions, durada, control reenviat i accions.
## 9. Qualitat i proves

### 9.1 Guia de proves per afegir un perfil o aparell

Abans d'integrar un tipus o perfil nou, cal completar aquesta checklist. Les proves parametritzades existents han de cobrir automàticament el perfil nou quan el seu identificador s'afegeix a `APPLIANCE_PROFILES`; si el perfil introdueix un comportament o una capacitat nova, cal afegir també proves específiques d'aquest comportament.

1. **Registre i contracte del perfil**: comprovar que el perfil apareix exactament una vegada a la categoria/modalitat corresponent, té el nom de model visible i declara correctament les fonts, obligatorietat, domini, capacitats, grups de paràmetres i accions, i entitats de sortida. Executar les proves de `tests/unit/test_config_flow.py`, especialment `test_categories_map_each_profile_to_one_compatible_mode`, `test_device_models_cover_and_distinguish_all_profiles` i `test_each_profile_schema_matches_its_declared_contract`.
2. **Formularis i opcions**: verificar selectors i filtres, camps obligatoris i opcionals, valors per defecte, paràmetres i accions que es mostren només quan pertoquen. Comprovar que editar conserva els valors seleccionats i que treure un sensor opcional elimina el valor desat. Les opcions, els formularis i les traduccions han de correspondre al perfil, sense mostrar camps d'altres perfils.
3. **Traduccions**: afegir les cadenes del perfil a `strings.json` i a les traduccions anglesa, castellana i catalana. Executar les proves de cobertura de claus, etiquetes d'accions i indicació explícita d'obligatorietat/opcionalitat de `tests/unit/test_config_flow.py`.
4. **Cicle CRUD a Home Assistant**: executar `test_every_profile_supports_config_entry_crud` a `tests/component/test_config_flow.py`. Ha de completar la creació, lectura de les dades desades, edició de fonts i opcions, i eliminació de l'entrada per al perfil nou. Si una capacitat opcional es pot afegir o treure durant l'edició, comprovar també que els valors i les entitats dependents s'actualitzen correctament.
5. **Detecció i persistència**: per a una estratègia existent, afegir o ampliar una prova de component que demostri que només la font seleccionada inicia i finalitza l'activitat. Si s'introdueix una estratègia nova, afegir proves unitàries del detector a `tests/unit/test_appliance.py` i proves de component del seu comportament a `tests/component/test_runtime.py`. Cobrir lectures invàlides o no disponibles i restauració després de reiniciar quan siguin aplicables.
6. **Entitats i comportaments declarats**: comprovar a nivell de component que cada input visible, excepte potència i energia externa acumulada, segueix la regla d'associar directament una font registrada sense pare i crear un HAM Proxy quan cal preservar l'associació d'una font ja assignada o quan la font no té `unique_id` i no es pot associar; verificar també que els inputs només interns no es mostren ni es reassignen. La potència ha de tenir sempre un wrapper HAM amb el nom traduït «Potència actual», conservar intacta la font i la seva associació externa i no portar mai el marcador `(HAM Proxy)`; si hi ha una associació directa antiga al dispositiu HAM, la prova n'ha de comprovar l'alliberament. L'energia externa acumulada ha de crear un wrapper amb base de reinici, conservar intacta la font i mostrar «Energia consumida» sense el marcador. Assertar el sufix traduït als noms visibles dels proxies reals i comprovar que els IDs nous són llegibles, invariants entre anglès, castellà i català, basats en el nom configurat i la clau anglesa de capacitat (per exemple, `button.peixera_energy_reset`), sense prefixos d'UUID. Verificar que les sortides calculades i els wrappers no porten el marcador de proxy, que els IDs registrats i personalitzats sobreviuen a substitucions i actualitzacions sense migracions, i que es verifiquen actualització/indisponibilitat, accions reenviades i neteja. Afegir proves específiques per a cada grup nou d'accions, alarma, recordatori o botó, incloent-hi cancel·lació, límits i persistència quan correspongui.
7. **Aïllament i neteja**: verificar que el perfil no altera altres dispositius ni altres modalitats i que, en eliminar l'entrada o retirar una capacitat, es netegen només les entitats pròpies obsoletes; les entitats d'entrada externes de l'usuari es conserven.
8. **Execució final**: executar `pytest -q tests/unit/test_config_flow.py tests/unit/test_appliance.py`, després `pytest -q tests/component/test_config_flow.py tests/component/test_runtime.py` i finalment `pytest -q`. Abans d'integrar o publicar, també han de passar el check de cobertura agregada i la resta de checks obligatoris de CI descrits en aquesta secció.

- La suite ha d'incloure proves unitàries i proves de component de Home Assistant, amb fixtures i dades de prova deterministes. Les proves no han de dependre de dispositius reals ni de serveis externs.
- La cobertura combinada de codi de la integració, calculada a partir de les proves unitàries i de component juntes, ha de ser **com a mínim del 95%**. Un únic check de cobertura agregada ha d'executar o combinar ambdues suites i aplicar `--cov-fail-under=95`; no s'exigeix que cada suite individual assoleixi el 95%. Una cobertura combinada inferior ha de fer fallar el check.
- Les proves han de cobrir com a mínim els passos de creació i edició, cada perfil, fonts i selectors condicionals, límits numèrics i valors fora de rang, estratègies d'activitat, grups d'accions específics, alarmes de nevera, arribades de bústia, entitats condicionals i els casos de cicle, recordatoris, energia i edició.
- Cada perfil ha de tenir proves unitàries dels seus selectors, paràmetres, accions i entitats declarades, i proves de component que completin el cicle CRUD de l'entrada: crear, llegir, editar i eliminar.
- Abans d'integrar canvis a `main` o publicar una versió, tots els checks obligatoris han de passar. Els checks s'han de configurar com a requerits per a les branques protegides de GitHub.

## 10. GitHub Actions i compatibilitat

El repositori ha de tenir workflows independents per als tests unitaris, els tests de component, la validació HACS, la validació Hassfest i la compatibilitat diària:

- **Tests unitaris**: executar la suite unitària i publicar-ne les dades de cobertura per a l'agregador.
- **Tests de component**: executar la integració dins de Home Assistant i publicar-ne les dades de cobertura per a l'agregador.
- **Cobertura agregada**: combinar els resultats unitaris i de component i exigir un mínim del 95% sobre el codi de la integració.
- **Validació HACS**: executar `hacs/action` amb la categoria `integration`.
- **Validació Hassfest**: executar l'acció oficial `home-assistant/actions/hassfest`.
- **Compatibilitat diària**: cada dia a les 06:00 UTC, instal·lar la darrera versió estable disponible de Home Assistant i executar-hi els tests de component. No s'ha de fixar aquesta execució diària a una versió antiga concreta. El workflow també ha de permetre execució manual.
- Els workflows de tests i validació s'han d'executar en `push` a `main`, en `pull_request` cap a `main` i amb `workflow_dispatch`. El workflow diari ha de tenir el disparador `schedule` i `workflow_dispatch`.
- Els errors de validació, tests o cobertura han de deixar el check de GitHub en fallada i impedir la integració o publicació fins que es resolguin.

## 11. GitHub, Home Assistant Marketplace i publicacions

- El repositori de codi ha de ser públic i tenir documentació d'instal·lació, configuració, entitats, ús, limitacions i suport.
- L'estructura ha de seguir el format d'integració HACS: `custom_components/home_activity_manager/`, manifest vàlid, configuració HACS de categoria `integration`, fitxers de traducció i metadades necessaris per a Home Assistant.
- Abans de cada publicació, han de passar HACS validation, Hassfest, tests i cobertura. El README ha d'incloure badges d'estat dels workflows i de cobertura.
- Les versions han de seguir Semantic Versioning. Els tags Git i els noms de les releases de GitHub han de fer servir el format `vX.Y.Z` (per exemple, `v1.2.3`); la versió numèrica del manifest ha de coincidir amb el tag i la release. Cada release ha d'actualitzar el changelog amb el mateix format.
- La sol·licitud d'inclusió al catàleg per defecte del Home Assistant Marketplace, mantingut a `hacs/default`, és un pas separat: enviar-la quan el repositori i una release compleixin els requisits de publicació.

## 12. Idiomes i marca

- L'anglès és l'idioma font per a les cadenes de la interfície i la documentació principal del projecte.
- Tots els textos visibles a Home Assistant han de fer servir claus de traducció; no s'han de codificar directament dins la lògica de la integració.
- La interfície ha de tenir traduccions completes en anglès, castellà (`es`) i català (`ca`), inclosos els passos de configuració, tipus, modalitats, noms i estats de les entitats, opcions, validacions i errors.
- Les traduccions han de mantenir el mateix conjunt de claus i significat. Les proves o validacions han de detectar claus absents o sobrants.
- Es conserva la icona de marca actual. `docs/appliance_cycle_monitor_icon.svg` és una referència de la marca antiga, i `docs/home_activity_manager_icon_option_1.svg` (casa i òrbita d'activitat) i `docs/home_activity_manager_icon_option_2.svg` (casa i pols d'activitat) són propostes que no cal adoptar.
- Si en el futur es proposa substituir la icona de marca, la nova icona ha de ser llegible a mida petita i sobre fons clars i foscos, i representar activitat domèstica de manera genèrica sense identificar-se només amb un tipus de dispositiu.

## 13. Estat del model i evolució futura

### Tipus generals, modalitats i capacitats

**Estat: implementat a la versió 0.8.0 per als tipus i modalitats actuals.** No s'afegeix, de moment, un tipus de dispositiu personalitzat.

El tipus general, la modalitat que determina l'activitat i les capacitats opcionals són conceptes separats. Els perfils interns fan servir els detectors existents sense perdre les funcions específiques de cada aparell.

El tipus general i la modalitat són fixos després de la creació i han de ser identificables a la interfície. Es pot substituir l'entitat font per una altra compatible amb la mateixa modalitat; una font `climate` no es pot deixar buida en desar, i cal substituir-la o eliminar l'aparell.

La creació segueix cinc passos:

1. **Tipus i nom**: seleccionar el tipus general i donar nom a l'aparell.
2. **Modalitat d'activitat**: triar una modalitat obligatòria entre les compatibles amb el tipus seleccionat.
3. **Fonts i controls**: seleccionar obligatòriament l'entitat corresponent a la modalitat i, opcionalment, les altres fonts i controls compatibles. Si el tipus necessita altres entrades per a una funció concreta, cal definir-ne l'obligatorietat per separat.
4. **Paràmetres**: mostrar només els llindars, temporitzacions i opcions aplicables a les fonts i funcions configurades.
5. **Accions**: mostrar les accions disponibles per a les funcions configurades.

- La modalitat escollida determina quina font mana sobre l'activitat. Els altres sensors poden proporcionar mesures, estats, alarmes o control, però no han d'alterar l'activitat. No s'intenta endevinar si l'usuari ha triat el sensor físic correcte.
- Exemple d'AC: cada modalitat mostra les entrades declarades al seu perfil. El contacte/obertura només és disponible en la modalitat de contacte; potència, energia i interruptor poden coexistir segons la modalitat. Només la font seleccionada determina l'activitat. Una entitat `climate` conserva els controls originals.
- Si la modalitat és l'interruptor, el seu estat determina l'activitat encara que la potència indiqui un altre valor. Si la modalitat és potència, l'interruptor auxiliar no finalitza ni impedeix un cicle.
- En aparells endollats, el control per interruptor, la potència instantània i l'energia acumulada són capacitats independents de la modalitat. L'energia existent es mostra en kWh; si no se selecciona, es calcula a partir de la potència quan n'hi ha. El botó de reinici està disponible quan hi ha potència i reinicia el total de la integració: amb energia externa, fixa una base sense alterar la font i mostra el consum acumulat des d'aquesta base.
- Si la font obligatòria queda `unknown` o `unavailable`, no se substitueix automàticament per una altra ni es provoca una transició falsa. Cada modalitat té una sola font d'activitat seleccionada; no es combinen fonts per decidir l'estat.

### Modalitats i capacitats implementades

| Tipus general | Modalitats actuals que es poden agrupar | Funcions i límits a conservar |
| --- | --- | --- |
| Grans electrodomèstics | Rentadora, assecadora i rentaplats per potència; nevera i congelador per potència o interruptor | Cicle i funcions segons cada perfil: bugaderia pot admetre temps màxim, estimació i pendent de buidar; refrigeració admet contacte i alarma de porta. Les accions compartides són la unió dels perfils i es filtren per capacitat. |
| Cura d'animals | Aquari per interruptor o potència | Cicle amb lectures opcionals de lluminositat, temperatura de l'aigua, pH i nivell d'aigua; sense pendent de buidar. |
| Aire condicionat | Sensor de contacte/obertura, potència o `climate` | Una sola font d'activitat; el contacte/obertura només existeix en el perfil de contacte. Potència, energia i interruptor es declaren segons cada perfil. La `climate` original conserva associació i controls, sense wrapper. |
| Ventilador | Potència, interruptor o entitat `fan` | Potència aplica els llindars i la histèresi; en mode interruptor o `fan`, `on`/`off` determina l'activitat. Les lectures auxiliars no alteren la font seleccionada. |
| Petits electrodomèstics | Genèric per interruptor; aspirador robòtic per entitat `vacuum` | El perfil genèric segueix `on`/`off`. L'aspirador considera `cleaning`, `returning` i `paused` actius, `idle` i `docked` inactius; estats d'error o no disponibles no tanquen el cicle. Les fonts natives es representen al dispositiu HAM i els controls compatibles s'hi reenvien. |
| Seguretat | Sistema d'alarma per interruptor o `alarm_control_panel` | Exposa «Armada» i la durada de l'últim període armat; el panell també exposa l'estat canònic amb etiquetes traduïdes a la interfície. `armed_*` inicia o manté el període, `triggered` el manté actiu i `disarmed` el finalitza. No hi ha lectures de potència ni energia. |
| Nevera | Potència o interruptor | Accions d'inici/final d'activitat en totes dues modalitats; contacte i alarma de porta; potència i energia auxiliars són compatibles amb la modalitat d'interruptor. No hi ha alarmes de compressor inactiu o interruptor apagat. |
| Electrònica | Interruptor o `media_player` segons classe | Pantalla i equip audiovisual admeten totes dues modalitats; consola i ordinador només interruptor. Potència i energia són lectures auxiliars; `unknown`/`unavailable` de `media_player` no canvien l'activitat. |
| Bústia | Moviment interior o sensor de contacte/obertura de portella | La modalitat detecta una arribada com a esdeveniment, no un estat de funcionament continu. Cal mantenir la porta principal separada, el pendent de recollir, les accions i els recordatoris. |
| Access | Contacte o cover principal | Estat obert/tancat, durada de l'interval obert i pany opcional; una coberta en moviment no canvia l'últim estat estable. |
| Protecció solar (tendal) | Contacte o cover | Estat/posició obert/tancat i durada; no s'ha de presentar com a funcionament del motor. |

Els detectors i les sortides no són intercanviables: cal conservar la semàntica de cada modalitat. La compatibilitat de dispositius futurs requerirà definir-ne els estats, esdeveniments i controls; també caldrà estudiar si un dispositiu que només agrupa entitats necessita una modalitat d'activitat obligatòria.

### Decisions aplicades

- La potència es mesura independentment de l'activitat. L'energia externa mostra el total original; el total calculat es manté separat. Canviar de font pot canviar el total visible i un sensor extern indisponible no provoca una substitució automàtica.
- Els llindars de potència són de 0 a 20.000 W i el d'inici ha de superar el de finalització. Les histèresis, els temps màxims, els retards i els intervals són de 0 a 86.400 segons, amb un mínim d'1 segon per als camps obligatoris; els recomptes són enters de 0 a 100.
- Cada tipus declara les modalitats permeses, les entrades obligatòries i opcionals, les capacitats, les alarmes i les accions. En modalitat d'interruptor, aquest determina l'activitat; no hi ha cap alarma separada d'inactivitat del compressor.
- En substituir la font durant un cicle, se'n conserva l'inici i es finalitza quan la nova font confirma que està aturada; la potència respecta la histèresi i una font indisponible no força una transició. En substituir una `climate`, s'allibera l'anterior sense modificar altres associacions.

### Altres decisions pendents

- Documentar i revisar les versions mínimes de Home Assistant i Python suportades.
- Investigar l'ampliació de l'abast a dispositius com tendalls i persianes, i a altres dispositius no intel·ligents que es vulguin automatitzar o simplement agrupar sota un únic dispositiu de Home Assistant. Valorar com una sola integració podria reunir-ne diverses funcionalitats i facilitar la descoberta, configuració i ús de les entitats a Home Assistant.

**Data d'actualització**: 2026-12-09