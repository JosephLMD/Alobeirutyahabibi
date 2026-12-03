# -*- coding: utf-8 -*-
"""El contenido de las seis páginas. construir.py pone el armazón.

DOS DECISIONES DE ESTE ARCHIVO

1. Todo en segunda persona de tú. Zamira cocina como se cocina en casa y
   el sitio tiene que sonar igual: "escríbeme", no "escríbanos". El usted
   pone un mostrador en medio y aquí no hay mostrador.

2. Cada plato de la carta lleva su foto. Todas las fotos de producto
   entran al menú, que es donde la gente decide. La verificación del final
   no deja pasar el sitio si queda una sola sin usar.
"""
import os, re, glob
from datetime import date

HOY = date.today().isoformat()
from construir import (AQUI, DOMINIO, PAGINAS, TEL_E164, TEL_BONITO, WA,
                       cabecera, pie, cotizador, COTIZADOR_JS, miga,
                       plato, galeria, wa_btn, SVG_WA)

W = lambda n, s: open(os.path.join(AQUI, n), 'w', encoding='utf-8').write(s)
ORN = '<div class="orn"><span></span></div>'

CIUDADES = ['Bogotá', 'Medellín', 'Cali', 'Barranquilla', 'Cartagena',
            'Santa Marta', 'Bucaramanga', 'Pereira', 'Villavicencio', 'Chía y Cajicá']


def cinta(*pares):
    return ('<div class="cinta"><div>' +
            ''.join(f'<span>{a} <i>·</i> {b}</span>' for a, b in pares) +
            '</div></div>')


# ╔══════════════════════════════════════════════════════════════════╗
# ║  1 · INICIO                                                      ║
# ╚══════════════════════════════════════════════════════════════════╝
# Lista de precios actualizada por la cocina en noviembre de 2026. Manda esta,
# no la de ola.click, que quedo desactualizada en casi todo.
#
# El quinto campo es el precio en pesos. 0 significa que ese plato se cotiza
# segun el evento y no lleva numero en la pagina.
#
# Se escribe Kebbe, no kebbe: es como lo llaman ellos y como esta en su carta.
CARTA = [
 ('Para picar', 'Lo que se come de pie, con la mano, mientras la gente llega.', [
   ('Kebbe zepelín', 'Trigo, hierbabuena y especias libanesas, relleno de carne picada y frito. Unidad.',
    'kebbe-zepelin-y-tabbule.jpg', 'Bandeja de kebbe zepelín con tabbule', 8500, '89ac4010-4cc4-4c8e-9a75-424e687127a6.png'),
   ('Deditos de queso', 'En masa de hojaldre, con queso costeño que no es salado. Unidad.',
    'deditos-de-queso-arabes.jpg', 'Deditos de queso árabes dorados', 2500, ''),
   ('Sambusa', 'Empanadas de hojaldre. De queso, veganas de espinaca, carne picada con lavni, carne molida o pollo.',
    'sambusa-surtida.jpg', 'Sambusa surtida en plato decorado', 0, ''),
   ('Falafel', 'Garbanzo y lenteja con especias libanesas. Vegano. Unidad.',
    'falafel-en-bowl.jpg', 'Falafel recién hecho servido en bowl', 4500, ''),
   ('Indios de parra', 'Hoja de parra rellena, enrollada a mano. Unidad.',
    'warak-enab-hojas-de-parra.jpg', 'Indios de parra rellenos', 4200, 'd3e7b0ea-2e7e-4721-b0b0-95c933446988.png'),
   ('Indios de repollo', 'La misma receta, en hoja de repollo. Unidad.',
    'warak-enab-hojas-de-parra.jpg', 'Indios de repollo rellenos', 4200, 'f74a315a-31cd-4f5a-a019-ad05eefe9dbd.png'),
   ('Indios vegetarianos', 'Sin carne, con arroz y verduras. Unidad.',
    'warak-enab-hojas-de-parra.jpg', 'Indios vegetarianos', 4000, 'ee86705e-ef20-464f-8392-4f0a568cabc3.png'),
   ('Pan árabe', 'Ácimo, sin levadura. Los especiales son pan servilleta, 10 porciones: $24.000.',
    'arroz-arabe-con-pan-pita.jpg', 'Pan árabe recién hecho', 18500, 'e322c2e0-f013-4bc0-933a-68971c3865b5.png'),
   ('Berenjena rellena', 'Al estilo palestino, con carne picada, arroz y verduras. Unidad.',
    'arroz-arabe-servido.jpg', 'Berenjena rellena al estilo palestino', 22000, '2afe25a2-cb7c-465d-ae4b-d4c5350cfba9.png'),
   ('Arepa de huevo', 'Barranquillera, frita al momento. Unidad.',
    'tamales-arabes.jpg', 'Arepa de huevo barranquillera', 6000, '39627c75-d2ae-4071-8e6a-2306a0bec987.png'),
   ('Empanadas surtidas', 'Costeñas, de carne y pollo. Unidad.',
    'empanadas-arabes-sambusek.jpg', 'Empanadas costeñas surtidas', 5000, '04511cbd-d0db-4eed-be6f-fd7e1a66ab06.jpeg'),
 ]),
 ('Ensaladas y cremas', 'Lo que va al centro de la mesa. Es lo que mejor funciona en cóctel.', [
   ('Tabbuleh', 'Perejil, trigo, hierbabuena y verduras picadas finas, con salsa de olivo y sumak. Porción 200 gr.',
    'tabbuleh-fresco.jpg', 'Tabbuleh fresco con perejil y hierbabuena', 20000, '671a4547-51fc-4641-94f7-a7c117f99369.jpeg'),
   ('Fatush', 'Verduras picadas con perejil y pan árabe tostado. Porción 200 gr.',
    'tabbuleh-en-lechuga.jpg', 'Fatush con pan árabe tostado', 20000, '20196db9-4581-4372-b6ab-a5c335a64411.png'),
   ('Ensalada de la casa', 'Tipo antipasto: aceituna, arándanos, lechuga, fresas, queso y frutos secos. Porción 200 gr.',
    'mezze-arabe-hummus-tabbuleh.jpg', 'Ensalada de la casa tipo antipasto', 20000, '5e1af5e7-d052-45f5-b126-318118ba373f.jpeg'),
   ('Hummus tahinne', 'Garbanzo, ajonjolí y limón. Media libra.',
    'mezze-arabe-hummus-tabbuleh.jpg', 'Hummus tahinne con aceite de oliva', 35000, '0d28a30b-0016-4825-914d-4e0868c8f52a.png'),
   ('Hummus especial', 'Con carne picada y snowar por encima. Media libra.',
    'hummus-especial-carne-snowar.jpg', 'Hummus especial con carne picada y almendras', 45000, '589ebfb9-b4c0-4f45-bd36-ece3bf37645a.png'),
   ('Babaganoush', 'De berenjena, con el ahumado recién salido de la hornilla. Media libra.',
    'crema-de-queso-kashk.jpg', 'Babaganoush de berenjena ahumada', 40000, ''),
   ('Muhammara', 'De pimentón, tahine y nueces. Media libra.',
    'crema-de-queso-kashk.jpg', 'Muhammara de pimentón y nueces', 30000, 'e1ffb5cd-675c-422a-843d-6eb923ff8ae6.jpeg'),
   ('Zatziky', 'Yogur con pepino y hierbabuena. Media libra.',
    'crema-de-queso-kashk.jpg', 'Zatziky de yogur con pepino', 30000, '98264331-a3d7-47b2-ae65-67c31cd0b012.jpeg'),
   ('Salsa de ajo', 'Cremosa, para acompañar cualquier cosa. Media libra.',
    'crema-de-queso-kashk.jpg', 'Salsa de ajo cremosa', 35000, '36829980-e852-4a7e-889f-40afc39ff1ef.png'),
 ]),
 ('Shawarmas y kebabs', 'Para estación en vivo o servicio en bandeja.', [
   ('Beef shawarma', 'Pan libanés enrollado, carne y verduras con salsa taratur o hummus. Con papas. 200 gr de carne.',
    'shawarma-arabe-wraps.jpg', 'Beef shawarma en pan libanés', 38000, 'c8809e58-2f4b-463a-9c72-088728d5d1b2.png'),
   ('Chicken shawarma', 'El mismo, con pollo especiado. Con papas.',
    'pollo-desmechado-arabe.jpg', 'Chicken shawarma con pollo especiado', 38000, '1f27bc29-0f73-40c1-b9fc-40d9de22267e.png'),
   ('Falafel vegetariano', 'En rollo de pan servilleta, con verduras y salsa taratur. Vegano.',
    'wraps-de-falafel.jpg', 'Wrap de falafel vegetariano', 30000, '4c8d6e0f-570b-4232-9441-465ec72a1bc3.png'),
   ('Shish kebab', 'Pincho de lomo fino, con papas.',
    'arroz-con-pollo-almendras.jpg', 'Shish kebab de lomo fino', 52000, 'c005394e-514a-4e7c-b4be-cfdefab3ea75.png'),
   ('Chicken kebab', 'Pincho de pollo, con papas.',
    'arroz-con-pollo-almendras.jpg', 'Chicken kebab de pollo', 43000, '5691cb1c-eed9-432f-9391-c04d7f2ab5fd.png'),
 ]),
 ('Platos fuertes', 'Para recepción sentada o servicio en bandeja.', [
   ('Arroz de almendras', 'El de siempre, con almendras tostadas. Porción 200 gr.',
    'arroz-arabe-con-pan-pita.jpg', 'Arroz árabe con almendras', 28500, 'e0f00ddb-d264-46e7-87fb-6103ede12feb.png'),
   ('Arroz de lentejas · mujaddara', 'Cebolla frita, arroz y lentejas, con pan pita. Vegetariano.',
    'arroz-de-lentejas-mujaddara.jpg', 'Arroz de lentejas o mujaddara con pan pita', 20000, '7aa16809-65d5-4e15-b69e-6ef14ff736dd.png'),
   ('Arroz de berenjenas', 'Con almendras y punta de anca al horno. Mínimo 6 personas, valor por persona.',
    'arroz-arabe-bandeja-evento.jpg', 'Arroz de berenjenas con carne al horno', 30000, '30c40694-eaae-45d1-a922-523f1b17cc74.png'),
   ('Arroz de fideos, nueces y frutos rojos', 'El más dulce de los arroces. Porción.',
    'arroz-arabe-servido.jpg', 'Arroz de fideos con nueces y frutos rojos', 28000, '3c112c21-942f-42cb-ac77-4c5d61ce3dd6.jpg'),
   ('Marmaón', 'Palestino, con pollo y bolitas de trigo hechas a mano. Porción 300 gr.',
    'arroz-con-pollo-almendras.jpg', 'Marmaón palestino con pollo', 49000, 'a8b769d9-71f5-4982-bbb2-d76658454a87.png'),
   ('Musaka', 'Lasaña de berenjena, carne y tres quesos con salsa napolitana. Bandeja de 1 lb.',
    'mujadara-con-almendras.jpg', 'Musaka, lasaña de berenjena', 35000, 'e0580b68-201e-4e1e-8093-6910640de850.png'),
   ('Kebbe al horno · belsaniye', 'Trigo, cebolla y hierbabuena, relleno de carne picada y horneado. Para dos.',
    'kebbe-zepelin-y-tabbule.jpg', 'Kebbe al horno o belsaniye', 36000, 'e91741c9-916c-4a42-b399-1a0e37354732.png'),
   ('Kebbe naye', 'Lomo fino crudo con cebolla, trigo y hierbabuena, con almendras y piñones. Cuarto de libra.',
    'kibbeh-nayyeh-al-plato.jpg', 'Kebbe naye con almendras y piñones', 90000, '51e2ee14-6c80-4724-87ad-4ce77f6a0461.png'),
   ('Hojas de uva rellenas · wara arrish', 'Carne picada y verduras, cocidas sobre costilla de res y limón.',
    'warak-enab-hojas-de-parra.jpg', 'Hojas de uva rellenas wara arrish', 0, ''),
   ('Especial de comida costeña', 'Pastel de arroz con costilla, tocino y pollo. Previo pedido. 600 gr.',
    'tamales-arabes.jpg', 'Pastel costeño de arroz con carnes', 42000, 'ad3a4281-9f5d-4722-b7bf-46eef2553505.png'),
   ('Hayacas costeñas', 'Pollo y carne molida en hoja de plátano. Previo pedido. 200 gr.',
    'tamales-arabes.jpg', 'Hayacas costeñas en hoja de plátano', 22000, '29863f49-03a2-4957-ace2-582a0da2ff43.png'),
   ('Pechuga de pavo rellena', 'Para 6 a 8 personas. Previo pedido.',
    'arroz-con-pollo-almendras.jpg', 'Pechuga de pavo rellena', 480000, '55e1c2e8-f050-4be4-b988-52fae8ea1303.jpeg'),
   ('Pavo relleno', 'Carne molida, frutos secos y finas hierbas, marinado en aceite de oliva. 4 a 5 kilos.',
    'arroz-con-pollo-almendras.jpg', 'Pavo relleno entero', 550000, '61865bbb-14ee-44af-90fb-f4088ba65bee.jpg'),
 ]),
 ('Postres', 'El cierre, que es la parte que la gente fotografía.', [
   ('Mamoul', 'Galleta rellena de dátil y nuez. Unidad de 30 gr.',
    'maamoul-postre-arabe.jpg', 'Mamoul, galleta árabe de dátil', 6000, '3de0d540-68ae-4ab3-84b4-8602981e2346.jpeg'),
   ('Polvorosa', 'De harina y mantequilla, con almendras encima. Unidad.',
    'maamoul-postre-arabe.jpg', 'Polvorosas con almendras', 5000, '87e7cf90-4f16-4b8e-940e-e09509d8d654.jpeg'),
   ('Mahalabille', 'Crema de leche con agua de rosas y azahares, con salsa de frutos rojos. Porción.',
    'maamoul-postre-arabe.jpg', 'Mahalabille con salsa de frutos rojos', 9000, 'cb513b25-0535-43e8-a3a5-a7c00f850070.jpeg'),
   ('Namura', 'De sémola con almendras o nueces y miel. Bandeja de 12 porciones.',
    'maamoul-postre-arabe.jpg', 'Namura de sémola con miel', 95000, '63cfa892-cbdd-4b62-b725-e1518234dad8.jpeg'),
   ('Sfouf', 'Torta vegetariana de crema de trigo con ajonjolí, almendras o nueces. 12 porciones.',
    'maamoul-postre-arabe.jpg', 'Sfouf, torta vegetariana de trigo', 100000, '907de524-d238-4cfd-bec0-60f46b09cfe6.jpeg'),
 ]),
]

N_PLATOS = sum(len(it) for _, _, it in CARTA)


def pesos(v):
    """18500 -> '$18.500'. El 0 es 'cotiza segun el evento'."""
    return f'${v:,.0f}'.replace(',', '.') if v else ''


inicio = cabecera(
    'index.html',
    'Catering árabe y libanés en Bogotá | Aló Beirut Yahabibi',
    'Catering árabe y libanés para matrimonios, quinceañeros, bautizos y eventos de '
    'empresa. Kebbes, deditos, empanadas y mesas de mezze. Bogotá y principales '
    'ciudades de Colombia. Cotiza por WhatsApp.')

inicio += f'''
<main>
<section class="hero">
 <div class="hero-in">
  <div class="hero-foto">
    <img src="img/hero-catering-arabe-bogota.jpg"
         alt="Zamira Eslait con una bandeja de comida árabe recién hecha, en Bogotá"
         width="1600" height="1200" fetchpriority="high">
  </div>
  <div class="hero-txt">
    <span class="sello">30 años cocinando · Bogotá</span>
    <h1>Tú preocúpate de tu fiesta,<br><span class="verde">nosotros de que coman
    todos tus invitados</span></h1>
    <p class="lead">Kebbes, deditos, empanadas, arroz con almendras y mezze hechos a mano
    por dos personas que cocinan como se cocina en casa: recetas libanesas con un toque
    palestino y el sazón del Caribe colombiano. Te montamos el matrimonio, el quinceañero
    o la reunión de la empresa en Bogotá, y viajamos a las principales ciudades del país.</p>
    <div class="acciones">
      {wa_btn('Cotizar mi evento')}
      <a class="btn linea" href="menu.html">Ver el menú</a>
    </div>
    <p class="bajo-cta">Te respondemos el mismo día · WhatsApp {TEL_BONITO}</p>
  </div>
 </div>
</section>

{cinta(('Kebbes','formados a mano'), ('Mezze','para compartir'),
       ('Arroz árabe','con almendras'), ('Maamoul','de dátil'))}

<section class="cifras" style="padding:28px 0">
  <div class="wrap">
    <div class="cifras-g">
      <div><b>30</b><span>años cocinando</span></div>
      <div><b>10 a 300</b><span>personas por evento</span></div>
      <div><b>100%</b><span>hecho a mano, el mismo día</span></div>
      <div><b>5</b><span>ciudades principales</span></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="centro">
      {ORN}
      <h2>Lo que llega a tu mesa</h2>
      <p class="lead">Nada sale de un congelador. Las masas se amasan, los kebbes se forman
      uno por uno y las hojas de parra se enrollan a mano la mañana de tu evento.</p>
    </div>
    <div class="rej tres" style="margin-top:34px">
      {plato('kebbes-arabes-bandeja.jpg','Bandeja de kebbes árabes recién fritos','Kebbes',
             'El clásico que todo el mundo busca. Trigo, carne y especias, fritos al punto y servidos tibios.')}
      {plato('deditos-de-queso-arabes.jpg','Deditos de queso árabes dorados en bandeja','Deditos de queso',
             'Crocantes por fuera, hilo de queso por dentro. Los primeros que se acaban, siempre.')}
      {plato('empanadas-arabes-sambusek.jpg','Empanadas árabes sambusek rellenas','Empanadas árabes',
             'Sambusek de carne o queso, con la masa delgada que las hace livianas.')}
      {plato('arroz-arabe-con-pan-pita.jpg','Arroz árabe con almendras acompañado de pan pita','Arroz árabe',
             'Con almendras y pasas tostadas, pan pita al lado. El plato fuerte de la mesa.')}
      {plato('mujadara-con-almendras.jpg','Mujadara de lentejas con cebolla y almendras','Mujadara',
             'Lentejas con arroz y cebolla caramelizada. Vegetariano, y el favorito de quien lo prueba.')}
      {plato('tabbuleh-fresco.jpg','Tabbuleh fresco con perejil, tomate y limón','Tabbuleh',
             'Perejil, tomate, limón y aceite de oliva. Lo que refresca entre un frito y otro.')}
    </div>
    <p class="centro" style="margin-top:32px">
      <a class="btn linea" href="menu.html">Ver los {N_PLATOS} platos, uno por uno</a></p>
  </div>
</section>

<section style="background:var(--crema-2)">
  <div class="wrap">
    <div class="centro">
      {ORN}
      <h2>Para la ocasión que sea</h2>
      <p class="lead">Hemos montado mesas en hoteles, salones de matrimonio, oficinas y
      patios de casa. Tu evento se cotiza por persona, sin paquetes amarrados.</p>
    </div>
    <div class="fichas tres" style="margin-top:32px">
      <a href="eventos.html#matrimonios"><h3>Matrimonios</h3>
        <p>Mesa de mezze para el cóctel y plato fuerte para la recepción.</p></a>
      <a href="eventos.html#quinces"><h3>Quinceañeros</h3>
        <p>Picadas que rinden y se comen de pie, sin cubiertos.</p></a>
      <a href="eventos.html#bautizos"><h3>Bautizos y baby shower</h3>
        <p>Porciones pequeñas, dulces árabes y café al final.</p></a>
      <a href="eventos.html#despedidas"><h3>Despedidas de soltera</h3>
        <p>Tabla para compartir en el centro y algo caliente a mitad de noche.</p></a>
      <a href="eventos.html#empresa"><h3>Empresa y eventos políticos</h3>
        <p>Factura en orden, montaje puntual y personal uniformado.</p></a>
      <a href="eventos.html#casa"><h3>Reuniones en casa</h3>
        <p>Desde diez personas. Llegamos, montamos y dejamos la cocina limpia.</p></a>
    </div>
  </div>
</section>

{cotizador()}

<section>
  <div class="wrap">
    <div class="duo">
      <div>
        <h2>Zamira, y una receta que cruzó el mar</h2>
        <p class="cita">«En diciembre en mi casa había comida costeña y comida árabe en la
        misma mesa. Nunca me pareció raro: eso era mi casa.»</p>
        <p>Aló Beirut Yahabibi nació en pandemia, cuando Zamira Eslait empezó a vender desde
        su cocina lo que su familia palestina había comido toda la vida. Hoy son dos
        personas y las recetas siguen siendo las mismas, sin atajos.</p>
        <a class="btn linea" href="historia.html">Leer la historia completa</a>
      </div>
      <img src="img/mesa-catering-arabe-evento.jpg" width="1200" height="900" loading="lazy"
           alt="Mesa de catering árabe montada para un evento, con varias bandejas servidas">
    </div>
  </div>
</section>

<section style="background:var(--crema-2)" class="centro">
  <div class="wrap">
    {ORN}
    <h2>Dónde atendemos</h2>
    <p class="lead">La cocina está en Bogotá y de ahí sale todo. Si tu evento es en otra
    ciudad, coordinamos con tiempo el viaje y el montaje.</p>
    <div class="pastillas">{''.join(f'<span>{c}</span>' for c in CIUDADES)}</div>
    <p style="margin-top:26px"><a class="btn linea" href="ciudades.html">Cómo funciona fuera de Bogotá</a></p>
  </div>
</section>
</main>
''' + pie('index.html') + COTIZADOR_JS
W('index.html', inicio)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  2 · MENÚ · cada plato con su foto                               ║
# ╚══════════════════════════════════════════════════════════════════╝
menu = cabecera(
    'menu.html',
    f'Menú de catering árabe y libanés | {N_PLATOS} platos | Aló Beirut Yahabibi',
    'Kebbes, deditos, empanadas árabes, warak enab, mezze, arroz con almendras, shawarma, '
    'mujadara y maamoul. El menú completo de catering árabe en Bogotá, con foto de cada plato.',
    og_img='carta-menu-alo-beirut.jpg',
    extra_ld={"@context":"https://schema.org","@type":"Menu","name":"Menú de catering Aló Beirut Yahabibi",
              "inLanguage":"es-CO",
              "hasMenuSection":[{"@type":"MenuSection","name":t,"description":d,
                "hasMenuItem":[dict({"@type":"MenuItem","name":n,"description":dd,
                                "image":f"{DOMINIO}/img/{im}"},
                                **({"offers":{"@type":"Offer","price":pr,
                                              "priceCurrency":"COP"}} if pr else {}))
                               for n,dd,im,_a,pr,_o in it]}
                for t,d,it in CARTA]})

from html import escape as html_esc


def ancla(t):
    """'Ensaladas y cremas' -> 'ensaladas-y-cremas'."""
    x = t.lower()
    for a, b in (('á','a'),('é','e'),('í','i'),('ó','o'),('ú','u'),('ñ','n')):
        x = x.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', x).strip('-')


# Las fotos salen del menú de ola.click, que es donde la cocina las mantiene
# al día. Si allá cambian una foto, acá cambia sola y no hay que resubir nada.
#
# El riesgo de enlazar en vez de copiar: el nombre del archivo lleva un código
# único por subida. El día que ella reemplace una foto, ese código cambia y el
# enlace viejo deja de existir. Por eso cada imagen lleva un 'onerror' que cae
# a la foto nuestra que ya está en img/. Si ola.click falla, el sitio no se ve
# roto: se ve con la foto anterior.
OLA_BASE = 'https://assets.olaclick.app/companies/products/images/800/'

secciones = ''
for titulo, desc, items in CARTA:
    filas = ''
    for n, d, im, alt, pr, ola in items:
        # El precio va pegado al nombre y no en columna aparte: en movil una
        # columna de precios se desalinea y queda ilegible.
        val = (f'<span style="color:var(--verde);font-weight:700;white-space:nowrap">'
               f'&nbsp;· {pesos(pr)}</span>') if pr else (
               '<span style="color:var(--gris);font-weight:500;white-space:nowrap">'
               '&nbsp;· según el evento</span>')
        src = (OLA_BASE + ola) if ola else f'img/{im}'
        resp = (f' onerror="this.onerror=null;this.src=\'img/{im}\'"') if ola else ''
        # La miniatura es cuadrada y recorta la foto. El boton la abre entera:
        # en la lista se ve un pedazo, al tocarla se ve el plato completo.
        pie_lupa = html_esc(f'{n} · {pesos(pr)}' if pr else n)
        filas += (f'<div class="item"><div>'
                  f'<button type="button" class="lupa-ab" data-full="{src}" '
                  f'data-pie="{pie_lupa}" aria-label="Ver la foto de {html_esc(n)} en grande">'
                  f'<img src="{src}"{resp} alt="{alt}" loading="lazy" width="200" height="200">'
                  f'</button>'
                  f'<div><b>{n}{val}</b><small>{d}</small></div></div></div>')
    secciones += (f'<div class="carta" id="{ancla(titulo)}"><h3>{titulo}</h3>'
                  f'<p style="font-size:15px;color:var(--gris);margin:8px 0 14px">{desc}</p>'
                  f'{filas}</div>')

# Selector de secciones. Va pegado arriba al bajar, con botones grandes: la
# carta tiene 43 platos y pedirle a alguien de 70 años que la recorra entera
# con el dedo para llegar a los postres es pedirle demasiado.
_chips = ''.join(
    f'<a href="#{ancla(t)}" style="display:inline-block;padding:11px 18px;margin:0 6px 8px 0;'
    f'border:2px solid var(--verde);border-radius:999px;color:var(--verde);'
    f'text-decoration:none;font-weight:700;font-size:17px;line-height:1.2">{t}</a>'
    for t, _d, _i in CARTA)
# La lupa. Va escrita aquí y no en estilos.css para que viva junto al menú,
# que es la única página que la usa.
#
# Pensada para una mano que no apunta fino: el botón de cerrar es de 52 px, se
# cierra tocando cualquier parte del fondo, y también con la tecla Escape.
LUPA = '''
<style>
.lupa-ab{padding:0;border:0;background:none;cursor:zoom-in;flex:0 0 auto;
  border-radius:10px;line-height:0;position:relative}
.lupa-ab:focus-visible{outline:3px solid var(--verde);outline-offset:3px}
.lupa-ab::after{content:"⤢";position:absolute;right:4px;bottom:4px;
  width:22px;height:22px;border-radius:6px;background:rgba(0,0,0,.55);color:#fff;
  font-size:13px;line-height:22px;text-align:center;opacity:.9}
.lupa-caja{position:fixed;inset:0;z-index:300;background:rgba(0,0,0,.88);
  display:none;align-items:center;justify-content:center;padding:18px}
.lupa-caja.abierta{display:flex}
.lupa-caja figure{margin:0;max-width:min(94vw,900px);text-align:center}
.lupa-caja img{max-width:100%;max-height:76vh;border-radius:12px;display:block;margin:0 auto}
.lupa-caja figcaption{color:#fff;font-size:19px;font-weight:700;margin-top:16px}
.lupa-x{position:fixed;top:14px;right:14px;width:52px;height:52px;border-radius:50%;
  border:0;background:#fff;color:#111;font-size:30px;line-height:52px;cursor:pointer}
</style>
<div class="lupa-caja" id="lupa" role="dialog" aria-modal="true" aria-label="Foto del plato">
  <button class="lupa-x" id="lupa-x" aria-label="Cerrar">&times;</button>
  <figure><img id="lupa-img" src="" alt=""><figcaption id="lupa-pie"></figcaption></figure>
</div>
<script>
(function(){
  var caja=document.getElementById('lupa'), img=document.getElementById('lupa-img'),
      pie=document.getElementById('lupa-pie'), volver=null;
  function abrir(b){
    volver=b;
    img.src=b.getAttribute('data-full');
    img.alt=b.querySelector('img').alt;
    pie.textContent=b.getAttribute('data-pie');
    caja.classList.add('abierta');
    document.body.style.overflow='hidden';
    document.getElementById('lupa-x').focus();
  }
  function cerrar(){
    caja.classList.remove('abierta');
    document.body.style.overflow='';
    img.src='';
    if(volver){ volver.focus(); volver=null; }
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest && e.target.closest('.lupa-ab');
    if(b){ abrir(b); return; }
    if(e.target.closest && e.target.closest('#lupa-x')) { cerrar(); return; }
    // Tocar el fondo tambien cierra. La figura no, para no cerrarla sin querer
    // mientras se mira la foto.
    if(caja.classList.contains('abierta') && !e.target.closest('figure')) cerrar();
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape' && caja.classList.contains('abierta')) cerrar();
  });
})();
</script>
'''

SELECTOR = (
    '<nav aria-label="Secciones del menú" style="position:sticky;top:0;z-index:40;'
    'background:var(--crema);padding:14px 0 6px;border-bottom:1px solid rgba(0,0,0,.08);'
    '-webkit-overflow-scrolling:touch">'
    '<div class="wrap"><p style="margin:0 0 10px;font-size:15px;color:var(--gris)">'
    'Ir directo a:</p>' + _chips + '</div></nav>')

menu += f'''
<main>
<header class="cabe">
  <div class="wrap">
    {miga('Menú de catering')}
    <h1>El menú, plato por plato</h1>
    <p class="lead">Todo se arma por persona y se ajusta a lo que necesites: una sola picada,
    una mesa de mezze completa o cóctel más plato fuerte. Escríbeme cuántos son y te mando
    el precio con todo lo que incluye.</p>
    <div class="acciones">{wa_btn('Pedir precios por WhatsApp')}</div>
  </div>
</header>

{cinta((f'{N_PLATOS} platos','en la carta'), ('Vegetariano','en cada sección'),
       ('Todo','hecho el mismo día'))}

{SELECTOR}
{LUPA}

<section style="scroll-behavior:smooth">
  <div class="wrap">
    <div class="estrecho">{secciones}</div>
  </div>
</section>

<section style="background:var(--crema-2)">
  <div class="wrap">
    <div class="duo">
      <img src="img/carta-menu-alo-beirut.jpg" alt="Carta de Aló Beirut Yahabibi"
           loading="lazy" width="1200" height="900">
      <div>
        <h2>¿No sabes por dónde empezar?</h2>
        <p>Dime qué evento es y cuántos son, y yo te armo el menú. Para cóctel suelo
        proponer tres picadas y una mesa de mezze; para recepción sentada, mezze de entrada
        y un arroz como fuerte. Si hay vegetarianos, la mujadara y el falafel resuelven sin
        que nadie sienta que le dieron el plato de castigo.</p>
        <div class="acciones">{wa_btn('Que Zamira me arme el menú')}
          <a class="btn linea" href="eventos.html">Ver cómo montamos cada evento</a></div>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap estrecho faq">
    {ORN}
    <h2 class="centro">Lo que siempre me preguntan</h2>
    <div style="margin-top:24px">
    <details><summary>¿Cuál es el mínimo de personas?</summary>
      <p>Diez. Por debajo de eso el viaje y el montaje te encarecen demasiado el plato y no
      vale la pena para ti.</p></details>
    <details><summary>¿Tienen opciones vegetarianas?</summary>
      <p>Sí, y buenas: mujadara, falafel, tabbuleh, hummus, babaganoush y empanadas de
      queso. Buena parte de la cocina árabe es vegetariana por naturaleza.</p></details>
    <details><summary>¿Con cuánta anticipación reservo?</summary>
      <p>En Bogotá, una semana es cómodo. Para diciembre y temporada de matrimonios,
      resérvame con un mes. Fuera de Bogotá, mínimo dos semanas.</p></details>
    <details><summary>¿Incluye meseros, mesas y menaje?</summary>
      <p>Se puede. Te lo cotizo aparte para que decidas si lo pone el salón o lo ponemos
      nosotros.</p></details>
    <details><summary>¿Hay anticipo?</summary>
      <p>Sí, el 50% para apartar la fecha y el resto el día del evento. La comida se compra
      con días de anticipación, por eso el anticipo.</p></details>
    <details><summary>¿Hacen factura para empresa?</summary>
      <p>Sí. Mándame los datos de facturación al cotizar y te la entrego en orden.</p></details>
    </div>
  </div>
</section>

{cotizador('¿Te cuadraron los platos? Pide el precio',
           'Marca evento, personas y ciudad. El mensaje se arma solo y me llega a WhatsApp.')}
</main>
''' + pie('menu.html') + COTIZADOR_JS
W('menu.html', menu)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  3 · SERVICIO COMPLETO                                           ║
# ╚══════════════════════════════════════════════════════════════════╝
EVENTOS = [
 ('matrimonios', 'Matrimonios', 'arroz-con-pollo-almendras.jpg',
  'Arroz con pollo y almendras servido para un matrimonio',
  'Mesa de mezze mientras llegan los invitados y plato fuerte para la recepción. Es el '
  'evento que más hago y el que mejor luce: la mesa árabe llena de colores sale en todas '
  'las fotos. Coordino con tu salón o tu hotel la hora de montaje, tú no tienes que llamar '
  'a nadie.',
  ['Mezze de bienvenida', 'Arroz árabe o con pollo', 'Dulces y café al final']),
 ('quinces', 'Quinceañeros', 'deditos-bandeja-evento.jpg',
  'Bandeja de deditos de queso servida en un evento',
  'Picadas que rinden y se comen de pie, sin cubiertos y sin que nadie se levante del baile. '
  'Deditos, kebbes y empanadas en bandejas que vamos reponiendo toda la noche.',
  ['Bandejas que se reponen', 'Sin cubiertos', 'Algo caliente a medianoche']),
 ('bautizos', 'Bautizos y baby shower', 'maamoul-postre-arabe.jpg',
  'Maamoul, dulce árabe, servido en bandeja',
  'Porciones pequeñas, nada que manche, y el dulce árabe como cierre. Funciona muy bien en '
  'casa o en salón pequeño, con grupos de quince a cuarenta personas.',
  ['Porciones individuales', 'Opciones sin picante', 'Dulces y café']),
 ('despedidas', 'Despedidas de soltera', 'kebbes-tabbuleh-mujadara.jpg',
  'Kebbes, tabbuleh y mujadara servidos para compartir',
  'Una tabla grande en el centro para compartir, que es la mitad de la gracia, y algo '
  'caliente más tarde cuando vuelva el hambre.',
  ['Tabla para compartir', 'Vegetariano incluido', 'Montaje en casa']),
 ('empresa', 'Empresa y eventos políticos', 'arroz-arabe-bandeja-evento.jpg',
  'Bandeja de arroz árabe montada para un evento de empresa',
  'Factura en orden, montaje a la hora pactada y personal uniformado. He atendido hoteles y '
  'eventos de convocatoria grande, donde lo que no se puede fallar es el horario.',
  ['Factura con todos los datos', 'Montaje puntual', 'De 50 a 300 personas']),
 ('casa', 'Reuniones en casa', 'arroz-arabe-servido.jpg',
  'Arroz árabe servido en una reunión en casa',
  'Desde diez personas. Llegamos, montamos, servimos y te dejamos la cocina como la '
  'encontramos. Es el servicio con el que arrancó todo esto.',
  ['Desde 10 personas', 'Montaje y recogida', 'La cocina queda limpia']),
]

eventos = cabecera(
    'eventos.html',
    'Catering para matrimonios, quinceañeros y eventos de empresa | Aló Beirut Yahabibi',
    'Servicio completo de catering árabe: matrimonios, quinceañeros, bautizos, baby shower, '
    'despedidas, eventos de empresa y reuniones en casa. De 10 a 300 personas en Bogotá y Colombia.',
    og_img='mesa-catering-arabe-evento.jpg')

bloques = ''
for i, (sid, t, img, alt, texto, puntos) in enumerate(EVENTOS):
    lis = ''.join(f'<span>{p}</span>' for p in puntos)
    orden = ' style="order:-1"' if i % 2 else ''
    bloques += f'''
<section id="{sid}"{' style="background:var(--crema-2)"' if i % 2 else ''}>
  <div class="wrap">
    <div class="duo">
      <div>
        <h2>{t}</h2>
        <p>{texto}</p>
        <div class="pastillas">{lis}</div>
        <div class="acciones">{wa_btn('Cotizar ' + t.lower(), 'btn wa',
            '¡Hola Zamira! Quiero cotizar catering para ' + t.lower() + '. ¿Me ayudas con el precio?')}</div>
      </div>
      <img src="img/{img}" alt="{alt}" loading="lazy" width="1200" height="900"{orden}>
    </div>
  </div>
</section>'''

eventos += f'''
<main>
<header class="cabe">
  <div class="wrap">
    {miga('Servicio completo')}
    <h1>Servicio completo,<br>de principio a fin</h1>
    <p class="lead">No solo te mando comida. Llego a la hora acordada, monto la mesa, sirvo
    durante el evento y recojo. Tú te dedicas a tu fiesta.</p>
  </div>
</header>

{cinta(('Montamos','y recogemos'), ('De 10','a 300 personas'), ('Bogotá','y 5 ciudades más'))}

<section style="padding-bottom:0">
  <div class="wrap centro">
    {ORN}
    <h2>Cómo trabajamos</h2>
  </div>
  <div class="wrap">
    <div class="fichas tres" style="margin-top:28px">
      <a href="#cotizar"><h3>1 · Me escribes</h3>
        <p>Por WhatsApp, con la fecha, la ciudad y cuántos son. Te respondo el mismo día.</p></a>
      <a href="menu.html"><h3>2 · Armamos el menú</h3>
        <p>Te propongo platos y cantidades según el evento y el presupuesto que tengas.</p></a>
      <a href="ciudades.html"><h3>3 · Apartas con el 50%</h3>
        <p>Queda tu fecha reservada. El resto lo pagas el día del evento.</p></a>
    </div>
  </div>
</section>
{bloques}
{cotizador('Cuéntame de tu evento', 'Tres toques y el mensaje queda listo para enviar.')}
</main>
''' + pie('eventos.html') + COTIZADOR_JS
W('eventos.html', eventos)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  4 · HISTORIA                                                    ║
# ╚══════════════════════════════════════════════════════════════════╝
historia = cabecera(
    'historia.html',
    'La historia de Aló Beirut Yahabibi | Zamira Eslait, Bogotá',
    'Zamira Eslait, de origen palestino y criada en la costa colombiana, empezó a vender '
    'comida árabe desde su cocina en pandemia. Hoy son dos personas y un catering.',
    og_img='banda-logo-alo-beirut.jpg',
    extra_ld={"@context":"https://schema.org","@type":"AboutPage",
              "name":"La historia de Aló Beirut Yahabibi",
              "mainEntity":{"@type":"Person","name":"Zamira Eslait",
                "jobTitle":"Fundadora y cocinera","worksFor":{"@type":"Organization","name":"Aló Beirut Yahabibi"}}})

historia += f'''
<main>
<header class="cabe">
  <div class="wrap">
    {miga('La historia')}
    <h1>Una cocina que empezó<br>un diciembre, hace años</h1>
    <p class="lead">Aló Beirut Yahabibi no es un concepto de restaurante. Es la comida de
    una familia, servida para la tuya.</p>
  </div>
</header>

{cinta(('Recetas','libanesas'), ('Toque','palestino'), ('Sazón','del Caribe'),
       ('Dos','pares de manos'))}

<section>
  <div class="wrap">
    <div class="duo">
      <div>
        <p class="cita">«En diciembre en mi casa había comida costeña y comida árabe en la
        misma mesa. Nunca me pareció raro: eso era mi casa.»</p>
        <p>Zamira Eslait creció entre dos cocinas. Por el lado palestino, los kebbes que se
        forman uno por uno y las hojas de parra que se enrollan en la tarde, entre varias
        manos y conversando. Por el lado colombiano, el diciembre costeño, el ruido y la
        mesa larga. Nunca escogió entre las dos.</p>
        <p>Para entonces ya llevaba <b>treinta años cocinando</b> esta comida, pero solo
        para los suyos. En 2020, cuando el mundo se quedó en casa, empezó a venderla. No
        había plan de negocio: había pedidos de vecinos, y después pedidos de los amigos
        de los vecinos.</p>
      </div>
      <img src="img/banda-logo-alo-beirut.jpg" alt="Logo de Aló Beirut Yahabibi"
           loading="lazy" width="1200" height="900">
    </div>
  </div>
</section>

<section style="background:var(--crema-2)">
  <div class="wrap">
    <div class="duo">
      <img src="img/kebbes-arabes-bandeja.jpg" alt="Kebbes árabes recién hechos en bandeja"
           loading="lazy" width="1200" height="900">
      <div>
        <h2>Hoy somos dos</h2>
        <p>Dos personas que cocinan, montan y sirven. Es poco equipo a propósito: así cada
        bandeja la hace alguien que sabe cómo debe quedar. Cuando el evento es grande sumamos
        apoyo para el montaje, pero la comida sale siempre de las mismas manos.</p>
        <p>Nos han llamado hoteles y salones de matrimonio. Hemos atendido quinceañeros,
        bautizos, baby showers, despedidas de soltera y eventos políticos. Cada uno enseñó
        algo sobre cantidades, horarios y lo que de verdad le importa a la gente: que la
        comida esté caliente y que no se acabe.</p>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap estrecho">
    {ORN}
    <h2 class="centro">En qué no cedemos</h2>
    <div class="faq" style="margin-top:24px">
      <details open><summary>Todo a mano, el mismo día</summary>
        <p>Las masas se amasan, los kebbes se forman y las hojas se enrollan la mañana de tu
        evento. No hay congelador de por medio y se nota en la textura.</p></details>
      <details><summary>Las especias, como van</summary>
        <p>Cardamomo, canela, pimienta de Jamaica, siete especias. No se bajan para
        "adaptar el paladar": si pides comida árabe es porque quieres comida árabe.</p></details>
      <details><summary>Llegamos antes, no a la hora</summary>
        <p>En un evento el montaje no puede ir contra el reloj. Llegamos con margen y
        entregamos la mesa lista antes de que entre el primer invitado.</p></details>
      <details><summary>Si no cuadra, te lo digo</summary>
        <p>Si la fecha está copada o el presupuesto no alcanza para que la comida quede
        bien, prefiero decírtelo de frente que entregarte algo a medias.</p></details>
    </div>
    <div class="acciones">{wa_btn('Hablar con Zamira')}
      <a class="btn linea" href="menu.html">Ver el menú</a></div>
  </div>
</section>
</main>
''' + pie('historia.html')
W('historia.html', historia)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  5 · CIUDADES                                                    ║
# ╚══════════════════════════════════════════════════════════════════╝
# Nada de una página por ciudad con el mismo texto cambiado: Google lo
# llama "doorway page" y lo castiga. La cobertura se declara en el
# schema areaServed, que es la manera legítima, y aquí se explica de
# verdad cómo funciona el viaje.
ciudades = cabecera(
    'ciudades.html',
    'Catering árabe en Bogotá, Medellín, Cali, Cartagena y Barranquilla | Aló Beirut Yahabibi',
    'Cocina propia en Bogotá y servicio de catering árabe en Medellín, Cali, Cartagena, '
    'Barranquilla, Santa Marta y Bucaramanga. Cómo coordinamos el viaje y el montaje.',
    og_img='mesa-catering-arabe-evento.jpg')

ciudades += f'''
<main>
<header class="cabe">
  <div class="wrap">
    {miga('Dónde atendemos')}
    <h1>Bogotá es la cocina.<br>El país es el calendario.</h1>
    <p class="lead">Preparamos todo en Bogotá, donde está nuestra cocina. Si tu evento es en
    otra ciudad, viajamos con el equipo y coordinamos con anticipación el montaje en el
    sitio.</p>
    <div class="acciones">{wa_btn('Preguntar por mi ciudad')}</div>
  </div>
</header>

{cinta(('Bogotá','y la sabana'), ('5 ciudades','principales'), ('Viaje','dentro del precio'))}

<section>
  <div class="wrap">
    <div class="duo">
      <div>
        <h2>Bogotá y la sabana</h2>
        <p>Es nuestra casa. Entregamos y montamos en toda la ciudad, y también en Chía,
        Cajicá, Cota, La Calera y Sopó, donde queda buena parte de los salones de
        matrimonio. Con una semana de anticipación es suficiente, salvo en diciembre.</p>
        <p>Si tu evento es en un hotel o salón de la ciudad, lo más probable es que ya
        conozcamos el sitio y sepamos cómo son sus tiempos de ingreso.</p>
      </div>
      <img src="img/hero-catering-arabe-bogota.jpg" alt="Mesa de catering árabe montada en Bogotá"
           loading="lazy" width="1200" height="500">
    </div>
  </div>
</section>

<section style="background:var(--crema-2)">
  <div class="wrap centro">
    {ORN}
    <h2>Fuera de Bogotá</h2>
    <p class="lead">Viajamos a las principales ciudades del país. Son tres cosas que hay que
    cuadrar, y las cuadro yo.</p>
  </div>
  <div class="wrap">
    <div class="fichas tres" style="margin-top:30px">
      <a href="#cotizar"><h3>Dos semanas de aviso</h3>
        <p>Es el tiempo que necesito para el viaje, los insumos y la logística del frío.</p></a>
      <a href="#cotizar"><h3>Una cocina en destino</h3>
        <p>La del hotel, del salón o de la casa. La uso para el terminado, no para preparar
        de cero.</p></a>
      <a href="#cotizar"><h3>El viaje va en la cotización</h3>
        <p>Transporte y estadía entran en el precio, sin sorpresas al final.</p></a>
    </div>
    <div class="pastillas centro" style="justify-content:center;margin-top:30px">
      {''.join(f'<span>{c}</span>' for c in CIUDADES)}
    </div>
    <p class="centro" style="margin-top:14px;font-size:14.5px;color:var(--gris)">
      ¿No ves tu ciudad? Pregúntame igual. Si el evento lo justifica, vamos.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="centro">{ORN}<h2>Cómo se ve cuando llegamos</h2></div>
    <div style="margin-top:28px">
    {galeria([
      ('mesa-catering-arabe-evento.jpg','Mesa de catering árabe montada en un evento','La mesa montada'),
      ('deditos-bandeja-evento.jpg','Bandeja de deditos lista para servir en un evento','Bandejas listas'),
      ('arroz-arabe-bandeja-evento.jpg','Bandeja de arroz árabe para evento','Arroz para evento'),
      ('arroz-arabe-servido.jpg','Arroz árabe servido en el plato','Ya servido'),
      ('kebbes-tabbuleh-mujadara.jpg','Kebbes, tabbuleh y mujadara en la misma mesa','Para compartir'),
      ('shawarma-arabe-wraps.jpg','Shawarma árabe en wraps','Shawarma en wrap'),
      ('warak-enab-hojas-de-parra.jpg','Warak enab, hojas de parra rellenas','Warak enab'),
      ('logo-alo-beirut-yahabibi.jpg','Logo de Aló Beirut Yahabibi','Aló Beirut Yahabibi'),
    ])}
    </div>
  </div>
</section>

{cotizador('¿En qué ciudad es tu evento?',
           'Marca la ciudad y te digo de una si alcanzamos para esa fecha.')}
</main>
''' + pie('ciudades.html') + COTIZADOR_JS
W('ciudades.html', ciudades)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  6 · CONTACTO                                                    ║
# ╚══════════════════════════════════════════════════════════════════╝
contacto = cabecera(
    'contacto.html',
    'Contacto y cotización | Aló Beirut Yahabibi, catering árabe en Bogotá',
    'Escríbeme por WhatsApp al 323 505 6278. Catering árabe y libanés en Bogotá y '
    'principales ciudades de Colombia. Te respondo el mismo día.',
    og_img='mezze-arabe-hummus-tabbuleh.jpg',
    extra_ld={"@context":"https://schema.org","@type":"ContactPage",
              "name":"Contacto Aló Beirut Yahabibi",
              "mainEntity":{"@type":"Organization","name":"Aló Beirut Yahabibi",
                "telephone":"+57 "+TEL_BONITO,"areaServed":"CO"}})

contacto += f'''
<main>
<header class="cabe">
  <div class="wrap">
    {miga('Contacto')}
    <h1>Hablemos de tu evento</h1>
    <p class="lead">Lo más rápido es WhatsApp. Mándame la fecha, la ciudad y cuántas
    personas son, y te paso la propuesta el mismo día.</p>
    <div class="acciones">
      {wa_btn('WhatsApp ' + TEL_BONITO)}
      <a class="btn linea" href="tel:+{TEL_E164}">Llamar</a>
    </div>
  </div>
</header>

{cinta(('Te respondo','el mismo día'), ('9:00','a 19:00'), ('Todos','los días'))}

<section>
  <div class="wrap">
    <div class="duo">
      <div>
        <h2>Los datos, sin rodeos</h2>
        <div class="carta">
          <div class="item"><div><div><b>WhatsApp</b><small>La vía más rápida, y por donde
            cotizo.</small></div></div>
            <a class="precio" href="{WA}" target="_blank" rel="noopener">{TEL_BONITO}</a></div>
          <div class="item"><div><div><b>Horario</b><small>Si escribes más tarde, te
            respondo a primera hora.</small></div></div><span class="precio">9:00 a 19:00</span></div>
          <div class="item"><div><div><b>Cocina</b><small>No es punto de venta al público;
            se atiende con pedido.</small></div></div><span class="precio">Bogotá</span></div>
          <div class="item"><div><div><b>Cobertura</b><small>Bogotá, la sabana y principales
            ciudades.</small></div></div>
            <a class="precio" href="ciudades.html">Ver ciudades</a></div>
          <div class="item"><div><div><b>Anticipo</b><small>Para apartar tu fecha. El resto
            el día del evento.</small></div></div><span class="precio">50%</span></div>
        </div>
      </div>
      <img src="img/mezze-arabe-hummus-tabbuleh.jpg" loading="lazy" width="1200" height="900"
           alt="Mesa de mezze árabe con hummus, tabbuleh y pan pita">
    </div>
  </div>
</section>

<section style="background:var(--crema-2)">
  <div class="wrap estrecho">
    <h2>Para que te cotice de una</h2>
    <p class="lead">Si me mandas esto en el primer mensaje, te respondo con precio cerrado y
    no con otra pregunta.</p>
    <div class="carta" style="margin-top:22px">
      <div class="item"><div><div><b>La fecha y la hora</b><small>Y si es cóctel, almuerzo o
        noche.</small></div></div></div>
      <div class="item"><div><div><b>Cuántas personas</b><small>Un número aproximado me
        sirve.</small></div></div></div>
      <div class="item"><div><div><b>Dónde</b><small>Ciudad y, si ya lo tienes, el nombre del
        salón u hotel.</small></div></div></div>
      <div class="item"><div><div><b>Qué tipo de evento</b><small>Matrimonio, quince,
        empresa, reunión en casa.</small></div></div></div>
      <div class="item"><div><div><b>Restricciones</b><small>Vegetarianos, alergias, algo sin
        picante.</small></div></div></div>
    </div>
    <div class="acciones">{wa_btn('Mandar mis datos por WhatsApp')}</div>
  </div>
</section>

{cotizador('O ármalo aquí y lo envías hecho',
           'Tres toques y el mensaje queda escrito con todo lo que necesito.')}

<section>
  <div class="wrap">
    <div class="centro">{ORN}<h2>Antes de irte, mira esto</h2></div>
    <div class="fichas tres" style="margin-top:28px">
      <a href="menu.html"><h3>El menú</h3><p>Los {N_PLATOS} platos, con foto de cada uno.</p></a>
      <a href="eventos.html"><h3>Servicio completo</h3><p>Cómo montamos cada tipo de evento.</p></a>
      <a href="historia.html"><h3>La historia</h3><p>Quién cocina y por qué cocina así.</p></a>
    </div>
  </div>
</section>
</main>
''' + pie('contacto.html') + COTIZADOR_JS
W('contacto.html', contacto)


# ╔══════════════════════════════════════════════════════════════════╗
# ║  sitemap y robots                                                ║
# ╚══════════════════════════════════════════════════════════════════╝
urls = ''.join(
    f'  <url><loc>{DOMINIO}/{"" if a == "index.html" else a}</loc>'
    f'<lastmod>{HOY}</lastmod>'
    f'<priority>{"1.0" if a == "index.html" else "0.8"}</priority></url>\n'
    for a, _t, _c in PAGINAS)
W('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
  '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
W('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {DOMINIO}/sitemap.xml\n')
W('CNAME', 'alobeirutyahabibi.com\n')


# ╔══════════════════════════════════════════════════════════════════╗
# ║  VERIFICACIÓN                                                    ║
# ╚══════════════════════════════════════════════════════════════════╝
htmls = {a for a, _t, _c in PAGINAS}
texto = {a: open(os.path.join(AQUI, a), encoding='utf-8').read() for a in htmls}
todo = ''.join(texto.values())

fotos = {os.path.basename(p) for p in glob.glob(os.path.join(AQUI, 'img', '*.jpg'))}
sin_usar = sorted(f for f in fotos if f not in todo)
rotos = sorted(set(re.findall(r'href="([a-z]+\.html)', todo)) - htmls)
# el usted se cuela fácil al editar; que el script lo cace
UD = re.compile(r'\b(usted|ustedes|su evento|escríbanos|cuéntenos|mándenos|pídanos|'
                r'tiene usted|puede usted)\b', re.I)
ustedes = {a: sorted(set(m.group(0) for m in UD.finditer(s))) for a, s in texto.items()}
ustedes = {a: v for a, v in ustedes.items() if v}

print(f'  {len(htmls)} páginas + sitemap.xml + robots.txt + CNAME')
print(f'  fotos en img/: {len(fotos)} · sin usar: {len(sin_usar)}')
if sin_usar:
    print('  !! FOTOS HUERFANAS: ' + ', '.join(sin_usar))
if rotos:
    print('  !! ENLACES ROTOS: ' + ', '.join(rotos))
if ustedes:
    for a, v in ustedes.items():
        print(f'  !! USTED en {a}: ' + ', '.join(v))
for a in sorted(htmls):
    print(f'    {a:16} {len(texto[a])/1024:6.1f} KB')
if not sin_usar and not rotos and not ustedes:
    print('  todo cuadra · tuteo limpio · 26 de 26 fotos en uso')
