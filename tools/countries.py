# Content for the country pages. Edit this file, then run:
#   python3 tools/build_pages.py
#
# experts: list one or more planners per country. Leave the list empty to show
#   the "planner coming soon" placeholder card. A planner can have a photo:
#   put the file in images/planners/ and set "photo": "images/planners/chris.jpg".
# images: the first image is the page's hero; the rest form the gallery.
#   "file" is the exact Wikimedia Commons file name (hot-linked for now).
#   To use your own photo instead, set "src": "images/countries/greece-1.jpg"
#   and drop "file", "author", "license" and "license_url".

LICENSES = {
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY-SA 3.0 AT": "https://creativecommons.org/licenses/by-sa/3.0/at/deed.en",
    "CC BY-SA 3.0 DE": "https://creativecommons.org/licenses/by-sa/3.0/de/deed.en",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "Free Art License": "https://artlibre.org/licence/lal/en/",
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "Public domain": "",
}

# Planners. "short" is the name used to sign itinerary notes; "face" is a square
# close-up for the small round badges (falls back to "photo").
CHRIS = {"name": "Christos", "short": "Chris", "initials": "C", "color": "p1", "region": "Greece · the mainland & the islands",
         "photo": "images/planners/chris.jpg", "face": "images/planners/chris-face.jpg",
         "card_bio": "Family roots below Mount Olympus and near Delphi. Planning tailor-made Greece trips for over 15 years.",
         # Christos's own words (light punctuation fixes only). Blank lines split paragraphs.
         "bio": "My family’s roots can be traced centuries back to two beautiful mountain villages in Greece. "
                "One side from a village in the shadow of Mount Olympus, and one very near Ancient Delphi on Mount Parnassos.\n\n"
                "I’ve been employed in various aspects of the travel and hospitality industry since I was a teen, "
                "and I’ve been planning tailor-made trips for over 15 years.\n\n"
                "I specialize in all things Greek! Whether it is for a romantic honeymoon, culinary delights, outdoor adventure, "
                "some lazy fun in the sun, and especially for those who want to dig beneath the surface, and uncover the many "
                "layers of this timeless and beautiful country, I will be delighted to show you Greece!"}
MARCO = {"name": "Marco", "initials": "MR", "color": "p2", "region": "Amalfi Coast & Sicily",
         "bio": "A Neapolitan who knows which lemon grove serves lunch and which boatman to call at dawn.",
         "secret": "Skip Positano's beach — take the path to Fornillo."}
# Real planners. "photo" lives in images/planners/. "card_bio" is the one line shown
# when a visitor hovers the country's card on the homepage ("card_photo" optionally
# replaces "photo" there); a country card shows
# its planner only once that planner has a photo.
ROBI = {"name": "Robi", "initials": "R", "color": "p3", "region": "Dubrovnik & the Dalmatian Coast",
        "photo": "images/planners/robi.jpg",
        "card_bio": "Born in Dubrovnik, raised on Pelješac. Licensed guide, skipper and mountain rescuer.",
        "bio": "Born in Dubrovnik and raised on Pelješac, Robi turned a childhood love of nature into a career "
               "guiding rafting and multi-sport tours after studying law and engineering. With licenses as a tour "
               "guide, mountain rescuer, bike guide and skipper, plus experience with companies like REI "
               "(Top Guide 2012), he and his wife are our local travel specialists. He treats travellers as "
               "friends, and delivers authentic, open-hearted Croatian experiences that support the local economy."}
CLEMENS = {"name": "Clemens", "initials": "C", "color": "p3", "region": "Austria, Hungary & Slovakia · based in Vienna",
           "photo": "images/planners/clemens.jpg", "face": "images/planners/clemens-face.jpg",
           "card_photo": "images/planners/clemens-card.jpg",  # square crop framed like Robi's for the homepage card hover
           "card_bio": "Lives and breathes Vienna. Over 12 years planning tailor-made trips in Austria, Hungary and Slovakia.",
           # Clemens's bio as sent by Nik. Blank lines split paragraphs.
           "bio": "Clemens lives and breathes the city of Vienna!\n\n"
                  "With over 12 years of experience in the travel industry, he tailors every trip to each traveler's unique "
                  "interests and style. He specializes in Austria, Hungary, and Slovakia.\n\n"
                  "Everything from multi-destination trips and cultural tours to culinary journeys, winter magic and luxury "
                  "travel with private drivers and insider access."}
INES = {"name": "Inês", "initials": "IS", "color": "p4", "region": "Portugal & Andalusia",
        "bio": "Lisbon-born, Alentejo at heart — wine country, cork forests and the Atlantic wild coast.",
        "secret": "Comporta's rice fields at golden hour, then fish on the grill."}

def _p(file, alt, caption, author=None, license=None):
    d = {"file": file, "alt": alt, "caption": caption}
    if author:
        d["author"], d["license"] = author, license
    return d

# Hungary photos, checked on Commons (subject, photographer, licence) on 2026-12-10.
HU_PARLIAMENT = _p("Parliament Building, Budapest, outside.jpg", "The Hungarian Parliament lit up at dusk on the bank of the Danube",
                   "The Parliament on the Danube, Budapest", "Epistola8", "CC BY-SA 4.0")
HU_BATHS = _p("Széchenyi Thermal Bath.jpg", "Bathers in the steaming outdoor pool of the Széchenyi Baths at night",
              "The Széchenyi Baths, Budapest", "miketnorton", "CC BY 2.0")
HU_DANUBE_BEND = _p("Views from Visegrád Castle, 2006 (01).jpg", "The Danube curving between wooded hills, seen from Visegrád Castle",
                    "The Danube Bend from Visegrád", "Bahnfrend", "CC BY-SA 4.0")

COUNTRIES = [
  {
    "slug": "greece", "name": "Greece", "adjective": "Greek",
    "title": "Greece Tailor-Made Trips & Island Itineraries | Travel Personally",
    "description": "Private, tailor-made Greece trips planned by a local expert: Athens, the Cyclades, Crete and the Peloponnese. See an example itinerary and start planning yours.",
    "h1": "Greece, <em>A Country That Has Never Quite Learned to Be Ordinary</em>", "h1_long": True,
    "lede": "Island-hopping without the queues, ruins before the crowds and tavernas with no website. A Greece trip written from scratch by someone who lives it.",
    # Greece's intro and "story" are Christos's own text, word for word (see STORIES below).
    "intro": [
      "There are countries that you visit, countries that you admire, and countries that somehow contrive to get under your skin. Greece belongs firmly in the third category. It is a place where history is not confined to museums, where mythology occasionally seems more plausible than the evening news, and where a meal can become an event of such proportions that one begins to wonder whether the original purpose of eating was ever simply to satisfy hunger.",
      "Greece is, after all, an extraordinary country. It has given the world democracy, philosophy, theatre, mathematics, the Olympic Games and, perhaps more importantly, the idea that a perfectly respectable afternoon can be spent discussing absolutely nothing over a glass of wine. Its contribution to civilization has been considerable, although the Greeks themselves might argue that the invention of the leisurely lunch was an achievement of equal importance.",
    ],
    "glance": [
      ("Best time to go", "Greece is amazing all year round for cultural and historical exploration. But for sea and sun fun, mid May to late September are best.\nSeptember and October are great for more laid back and serene getaways."),
      ("Ideal length", "8 to 14 days for Athens plus two or three islands."),
      ("Getting around", "Ferries and short flights between islands, private drivers on land."),
      ("Perfect for", "Honeymoons, families, food lovers and history buffs."),
    ],
    "regions": [
      ("Athens", "The Acropolis at opening time, rooftop dinners in Plaka and day trips to Sounion."),
      ("The Cyclades", "Milos, Folegandros, Naxos, Paros and Santorini, each with its own rhythm."),
      ("Crete", "Gorges, Minoan palaces, Chania's old harbour and the best food in Greece."),
      ("The Peloponnese", "Nafplio, Mycenae, Olympia and the wild Mani peninsula."),
    ],
    "experts": [CHRIS],
    "itinerary": {
      "title": "The Cyclades, slowly", "meta": "Example · 10 days · Athens, Milos, Folegandros, Santorini",
      "days": [
        ("Athens before the heat", "Athens", [
          ("08:00", "The Acropolis at opening time", "Beat the tour groups and the midday sun; your guide meets you at the gate."),
          ("13:00", "Lunch in Koukaki", "Simple, seasonal Greek cooking a few streets from the museum."),
          ("19:30", "Sunset on a rooftop in Plaka", "The Parthenon lit up across the rooftops."),
        ], "Book the Acropolis Museum for the afternoon: it's air-conditioned and the views back to the rock are superb.", None),
        ("Arrive, exhale, <em>swim</em>", "Piraeus → Milos", [
          ("07:15", "Fast ferry from Piraeus", "Seats reserved, driver waiting at Adamas port."),
          ("13:30", "Lunch by the harbour", "Order whatever the fishing boats brought in that morning."),
          ("19:20", "Sunset at Sarakiniko", "The moon-white rocks turn pink. Arrive early for the best ledge."),
        ], "Bring a light layer for Sarakiniko: the rocks hold the wind after dark.", None),
        ("Sea caves &amp; <em>salt hair</em>", "Around Milos by boat", [
          ("09:30", "Private boat to Kleftiko", "Before the day boats arrive, so the arches are almost yours."),
          ("12:00", "Swim stop at Gerakas", "Only reachable by sea. Snorkels on board."),
          ("20:30", "Evening wander in Plaka", "Follow the lanes up to the castle for the lights."),
        ], None, "If the meltemi picks up, the boat switches to the sheltered south coast."),
        ("Santorini, <em>the quiet way</em>", "Folegandros → Santorini", [
          ("10:00", "Ferry to Santorini, driver waiting", "Straight past the port queues to your hotel in Imerovigli."),
          ("15:00", "Volcanic wine tasting", "A small family estate where the vines are woven into baskets against the wind."),
          ("19:40", "Sunset dinner in Imerovigli", "The same caldera view as Oia, a fraction of the crowd."),
        ], "Walk to Skaros Rock at dawn. You'll have it to yourselves.", "Ferry strike? A private speedboat is on standby."),
      ],
    },
    "images": [
      {"file": "Panoramic view of Oia, Santorini island (Thira), Greece.jpg", "alt": "Panoramic view of Oia's white houses on the Santorini caldera", "caption": "Oia, Santorini", "author": "Mstyslav Chernov", "license": "CC BY-SA 3.0"},
      {"file": "Sunset of Mykonos.jpg", "alt": "Sunset over the sea and windmills of Mykonos", "caption": "Sunset on Mykonos", "author": "Roberto Faccenda", "license": "CC BY-SA 2.0"},
      {"file": "Meteora Agios Triadas IMG 7632.jpg", "alt": "Holy Trinity Monastery perched on a rock pillar at Meteora", "caption": "Holy Trinity Monastery, Meteora", "author": "Dido3", "license": "CC BY-SA 3.0"},
    ],
  },
  {
    "slug": "italy", "name": "Italy", "adjective": "Italian",
    "title": "Italy Tailor-Made Trips: Amalfi, Tuscany & Sicily | Travel Personally",
    "description": "Bespoke Italy itineraries from a local planner: the Amalfi Coast, Tuscany, Sicily and the lakes. See an example trip and start planning yours.",
    "h1": "Italy, <em>con calma</em>",
    # Hero video (see build_pages.py hero_media): files live in videos/<slug>.mp4,
    # <slug>-portrait.mp4 (9:16 crop for phones) and matching .jpg first frames.
    "hero_video": True,
    "lede": "Lemon groves above the sea, long lunches among the vines and the art you came for without the queue. Italy, planned by someone who knows which door to knock on.",
    "intro": [
      "Italy rewards the traveller who slows down. Rush from Rome to Florence to Venice and you see the queues; give each place room and you find the family trattoria, the hill town at dusk and the boat that takes you to a cove no road reaches.",
      "Our Italy trips are built around that pace. We time the Amalfi Coast for the early boats, book the Uffizi and the Vatican at the quiet hours, and find the agriturismo in the Val d'Orcia where dinner comes from the garden.",
      "From a first visit to a return to the Sicilian baroque, your planner writes each day for you, and stays a message away while you travel.",
    ],
    "glance": [
      ("Best time to go", "April to June and September to October. August is hot and many Italians are on holiday too."),
      ("Ideal length", "10 to 14 days for two regions without rushing."),
      ("Getting around", "Fast trains between cities, private drivers and boats on the coast."),
      ("Perfect for", "Food and wine lovers, art lovers and couples."),
    ],
    "regions": [
      ("The Amalfi Coast", "Positano, Ravello and Amalfi, plus boat days to Capri."),
      ("Tuscany", "Florence, Siena and the cypress-lined Val d'Orcia."),
      ("Sicily", "Taormina, Etna's vineyards and the baroque towns of the south-east."),
      ("The Lakes", "Como and Garda: villas, gardens and slow boat rides."),
    ],
    "experts": [MARCO],
    "itinerary": {
      "title": "Amalfi to the Val d'Orcia", "meta": "Example · 9 days · Amalfi Coast, Tuscany",
      "days": [
        ("Arrive on the <em>coast</em>", "Naples → Ravello", [
          ("11:00", "Private driver from Naples", "Along the coast road with a stop for the first view of Positano."),
          ("16:00", "Villa gardens in Ravello", "Villa Cimbrone's Terrace of Infinity, quieter in the late afternoon."),
          ("20:00", "Dinner above the sea", "Local pasta with lemons grown on the same hillside."),
        ], "Ravello is calmer than Positano and the views are even better. Sleep up here.", None),
        ("A day on the <em>water</em>", "Amalfi Coast by boat", [
          ("09:30", "Private boat from Amalfi", "Grottoes, coves and a swim stop below the cliffs."),
          ("13:00", "Lunch at a beach club", "Reachable by boat, with your table on the water."),
          ("18:00", "Aperitivo in Positano", "Arrive by sea and skip the traffic entirely."),
        ], None, "If the sea is rough, we switch to the Path of the Gods walk with a guide."),
        ("Into <em>Tuscany</em>", "Naples → Florence → Val d'Orcia", [
          ("09:00", "Fast train to Florence", "First-class seats, driver waiting at the station."),
          ("15:00", "Check in at an agriturismo", "A working farm among the cypress trees near Pienza."),
          ("19:30", "Pecorino tasting at sunset", "Pienza's cheese is the town's pride. Try it aged in walnut leaves."),
        ], "Ask for a room facing west. The light over the valley at dusk is the whole point.", None),
        ("Wine, stone &amp; <em>slow lunches</em>", "Montalcino &amp; Montepulciano", [
          ("10:30", "Brunello tasting in Montalcino", "A small family cellar, not a tour bus stop."),
          ("13:30", "Long lunch in the hills", "Pici pasta and the wine you just tasted."),
          ("17:00", "Golden hour in the Val d'Orcia", "Your driver knows the viewpoints from the postcards."),
        ], None, "Too hot for the hills? A thermal pool afternoon in Bagno Vignoni instead."),
      ],
    },
    "images": [
      {"file": "Atrani (Costiera Amalfitana, 23-8-2011).jpg", "alt": "The village of Atrani tumbling down to the sea on the Amalfi Coast", "caption": "Atrani, Amalfi Coast", "author": "Paolo Costa Baldi", "license": "CC BY 3.0"},
      {"file": "AmalfiCoast.jpg", "alt": "Panorama of the Amalfi Coast cliffs and towns", "caption": "The Amalfi Coast", "author": "Michael Gimelfarb", "license": "CC BY-SA 4.0"},
      {"file": "In Val d'Orcia.jpg", "alt": "Rolling hills and a hay bale in the Val d'Orcia, Tuscany", "caption": "Val d'Orcia, Tuscany", "author": "JP Vets", "license": "CC BY-SA 4.0"},
    ],
  },
  {
    "slug": "spain", "name": "Spain", "adjective": "Spanish",
    "title": "Spain Tailor-Made Trips: Andalusia & Beyond | Travel Personally",
    "description": "Private Spain trips designed by a local planner: Seville, Granada, Córdoba, the Basque Country and the Balearics. See an example itinerary and plan yours.",
    "h1": "Spain, <em>after dark</em> and before noon",
    "lede": "Flamenco in a Seville courtyard, the Alhambra in the cool of the morning and dinner at ten. Spain, planned to its own clock.",
    "intro": [
      "Spain runs on its own timetable, and the best trips follow it. Mornings for the Moorish palaces before the heat, long lunches, a siesta, and then the cities come alive after dark.",
      "We plan Andalusia around that rhythm: the Alhambra at opening time with a guide who tells its stories, the white villages by car, and tapas in Seville with someone who knows which bar does what best.",
      "Further north, the Basque Country offers some of the best eating in Europe, and the Balearics give you calm coves and quiet villages away from the party towns. Your planner fits them together around you.",
    ],
    "glance": [
      ("Best time to go", "March to May and late September to November. Andalusia is very hot in July and August."),
      ("Ideal length", "8 to 12 days for Andalusia; add 4 days for the Basque Country."),
      ("Getting around", "High-speed trains between cities, a car or driver for the villages."),
      ("Perfect for", "Food lovers, culture seekers and night owls."),
    ],
    "regions": [
      ("Seville", "Plaza de España, the Alcázar, tapas and flamenco."),
      ("Granada & Córdoba", "The Alhambra, the Albaicín and the Mezquita."),
      ("The Basque Country", "San Sebastián's pintxos bars and Bilbao's Guggenheim."),
      ("The Balearics", "Mallorca's mountain villages and Menorca's quiet coves."),
    ],
    "experts": [INES],
    "itinerary": {
      "title": "Andalusia in spring", "meta": "Example · 8 days · Seville, Córdoba, Granada",
      "days": [
        ("Orange blossom &amp; <em>tiles</em>", "Seville", [
          ("09:30", "The Real Alcázar with a guide", "Royal palaces and gardens before the day warms up."),
          ("14:00", "Long lunch in Triana", "The ceramics quarter across the river."),
          ("21:30", "Flamenco in a small venue", "An intimate show, not a dinner theatre."),
        ], "Plaza de España is at its best in the late afternoon light. Go after siesta.", None),
        ("The great <em>mosque</em>", "Seville → Córdoba", [
          ("09:00", "Train to Córdoba", "Just 45 minutes on the high-speed line."),
          ("10:30", "The Mezquita, guided", "A forest of striped arches with a cathedral in the middle."),
          ("13:30", "Salmorejo in the Jewish quarter", "Córdoba's cold tomato soup, the original."),
        ], None, "In May, swap the afternoon for the Patios Festival's flower-filled courtyards."),
        ("Palaces of the <em>Nasrids</em>", "Granada", [
          ("08:30", "The Alhambra at opening time", "Timed tickets for the Nasrid Palaces, booked months ahead."),
          ("13:30", "Lunch in the Realejo quarter", "Tapas come free with every drink in Granada."),
          ("19:30", "Sunset at Mirador de San Nicolás", "The Alhambra glowing red across the valley."),
        ], "Alhambra tickets sell out early. We book them as soon as your dates are set.", None),
        ("White villages &amp; <em>mountains</em>", "Las Alpujarras", [
          ("10:00", "Drive into the Sierra Nevada", "Whitewashed villages clinging to the hillside."),
          ("13:00", "Mountain lunch with a view", "Cured ham from the high villages, local wine."),
          ("17:00", "Walk between villages", "An easy trail between Pampaneira and Bubión."),
        ], None, "If the mountain roads close, a hammam afternoon back in Granada."),
      ],
    },
    "images": [
      {"file": "Plaza de España (Sevilla) - 01.jpg", "alt": "The curved, tiled Plaza de España in Seville", "caption": "Plaza de España, Seville", "author": "Carlos Delgado", "license": "CC BY-SA 4.0"},
      {"file": "Alhambra in the evening.jpg", "alt": "The Alhambra palace at dusk seen from the Albaicín", "caption": "The Alhambra, Granada", "author": "Jebulon", "license": "Public domain"},
      {"file": "Alhambra evening panorama Mirador San Nicolas sRGB-1.jpg", "alt": "Evening panorama of the Alhambra with the Sierra Nevada behind", "caption": "The Alhambra from Mirador de San Nicolás", "author": "Kim Hansen", "license": "CC BY-SA 3.0"},
    ],
  },
  {
    "slug": "croatia", "name": "Croatia", "adjective": "Croatian",
    "title": "Croatia Tailor-Made Trips & Island Hopping | Travel Personally",
    "description": "Bespoke Croatia itineraries from a local planner: Dubrovnik, Split, Hvar, Vis and Plitvice Lakes. See an example trip and start planning yours.",
    "h1": "Croatia, <em>island by island</em>",
    "lede": "Medieval walls, a thousand islands and coves you can only reach by boat. The Dalmatian Coast, planned by someone who sails it every season.",
    "intro": [
      "Croatia's coast is made for exploring by sea. More than a thousand islands sit off the Dalmatian Coast, and the best of them still have fishing villages, family wineries and coves with no road.",
      "We plan the coast around the boats: a private skipper between Split, Hvar and Vis, Dubrovnik's walls early in the morning before the cruise ships arrive, and dinners at konobas where the menu is whatever came in that day.",
      "Inland, the waterfalls of Plitvice and the hill towns of Istria are worth the detour. Your planner fits them in without turning the trip into a road race.",
    ],
    "glance": [
      ("Best time to go", "May, June and September: warm sea, calmer towns. July and August are busy."),
      ("Ideal length", "7 to 12 days along the coast; add 2 days for Plitvice."),
      ("Getting around", "Catamarans and private boats on the coast, drivers inland."),
      ("Perfect for", "Sailors, swimmers, families and wine lovers."),
    ],
    "regions": [
      ("Dubrovnik", "The old town walls, Lokrum island and the Pelješac wine coast."),
      ("Split & Hvar", "Diocletian's Palace, lavender fields and Hvar's harbour."),
      ("Vis & the outer islands", "Quiet villages, the Blue Cave and Stiniva cove."),
      ("Plitvice & Istria", "Waterfall lakes, truffle hills and Rovinj."),
    ],
    "experts": [ROBI],
    "itinerary": {
      "title": "The Dalmatian Coast by boat", "meta": "Example · 8 days · Split, Hvar, Vis, Dubrovnik",
      "days": [
        ("An emperor's <em>palace</em>", "Split", [
          ("10:00", "Diocletian's Palace with a guide", "A Roman palace that people still live in."),
          ("13:30", "Lunch in the old town", "Black risotto and a glass of Pošip."),
          ("19:00", "Sunset on Marjan hill", "A short walk above the city and the islands."),
        ], "Climb the bell tower early. The steps get crowded by 11.", None),
        ("Lavender &amp; <em>harbour lights</em>", "Split → Hvar", [
          ("09:00", "Catamaran to Hvar", "An hour across, with your bags taken to the hotel."),
          ("11:30", "Pakleni islands by boat", "Pine-fringed coves just off Hvar town."),
          ("20:00", "Dinner above the harbour", "Look down on the boats coming in."),
        ], None, "If the bora blows, we swap the boat for an inland drive through the lavender villages."),
        ("The island <em>that time forgot</em>", "Hvar → Vis", [
          ("09:30", "Private skipper to Vis", "Stop at the Blue Cave on Biševo on the way."),
          ("13:00", "Swim at Stiniva", "A cove inside a ring of cliffs. Best before the day boats."),
          ("20:00", "Konoba dinner in Komiža", "Fish baked under the peka, ordered in advance."),
        ], "Order the peka a day ahead. It takes hours, and it's worth it.", None),
        ("Walls of <em>Dubrovnik</em>", "Dubrovnik", [
          ("08:00", "Walk the city walls at opening", "Two kilometres of walls before the heat and the crowds."),
          ("12:00", "Kayak to Lokrum", "Swim off the rocks of the island across the bay."),
          ("19:30", "Cable car at sunset", "The old town and the islands from Mount Srđ."),
        ], None, "Cruise ships in port? Your planner checks the schedule and moves the walls to the evening."),
      ],
    },
    "images": [
      {"file": "Dubrovnik centre fortificat.JPG", "alt": "Dubrovnik's walled old town and harbour on the Adriatic", "caption": "Dubrovnik's old town", "author": "Fajardoalacant", "license": "CC BY-SA 3.0"},
      {"file": "Water flowing through a narrow passage at Plitvice Lakes National Park in Croatia (DSC 0348).jpg", "alt": "Clear water flowing between lakes at Plitvice Lakes National Park", "caption": "Plitvice Lakes National Park", "author": "Benoit Brummer", "license": "CC BY 4.0"},
      {"file": "Forteresse de Dubrovnik.jpg", "alt": "Dubrovnik's city walls and the Minčeta Tower", "caption": "Dubrovnik's walls and Minčeta Tower", "author": "Romanceor", "license": "CC BY-SA 3.0"},
    ],
  },
  {
    "slug": "portugal", "name": "Portugal", "adjective": "Portuguese",
    "title": "Portugal Tailor-Made Trips: Lisbon, Douro & Algarve | Travel Personally",
    "description": "Private Portugal trips from a local planner: Lisbon, Sintra, Porto and the Douro Valley, the Alentejo and the Algarve. See an example itinerary and plan yours.",
    "h1": "Portugal, <em>slow and golden</em>",
    "lede": "Tiled cities, port lodges on the Douro and the wild Atlantic coast. Portugal, planned by someone who grew up with it.",
    "intro": [
      "Portugal packs a lot into a small country: two of Europe's most charming cities, terraced wine valleys, cork forests and hundreds of kilometres of Atlantic coast.",
      "We like to plan it slowly. Lisbon and Sintra by tram and on foot, the Douro Valley from a quinta among the vines, and the Alentejo's quiet villages and wild beaches instead of the busiest stretch of the Algarve.",
      "Your planner books the tastings, the river cruise and the fish lunch on the beach, and keeps it all at a pace that leaves room for a second glass.",
    ],
    "glance": [
      ("Best time to go", "April to June and September to October. The Atlantic stays cool even in summer."),
      ("Ideal length", "9 to 14 days for Lisbon, Porto and the Douro, plus the coast."),
      ("Getting around", "Trains between Lisbon and Porto, drivers for the valleys and the coast."),
      ("Perfect for", "Wine lovers, families and anyone who likes to slow down."),
    ],
    "regions": [
      ("Lisbon & Sintra", "Hilltop viewpoints, tiled facades and Sintra's fairy-tale palaces."),
      ("Porto & the Douro", "Port lodges, river boats and terraced vineyards."),
      ("The Alentejo", "Cork forests, white villages and Comporta's rice fields."),
      ("The Algarve", "Golden cliffs, sea caves and quiet fishing towns."),
    ],
    "experts": [INES],
    "itinerary": {
      "title": "Lisbon to the Douro", "meta": "Example · 9 days · Lisbon, Sintra, Porto, Douro Valley",
      "days": [
        ("Seven <em>hills</em>", "Lisbon", [
          ("09:30", "Alfama on foot", "Lanes, laundry lines and viewpoints over the river."),
          ("13:00", "Lunch in a tasca", "Grilled sardines in season, or bacalhau."),
          ("21:00", "Fado in a small house", "A few tables, no microphones."),
        ], "Take tram 28 early in the morning. By 10 it's packed.", None),
        ("Palaces in the <em>mist</em>", "Sintra &amp; Cascais", [
          ("09:00", "Pena Palace at opening", "Your driver drops you at the top gate."),
          ("13:00", "Lunch at Cabo da Roca", "The westernmost point of mainland Europe."),
          ("17:00", "Sunset in Cascais", "A stroll on the seafront back towards Lisbon."),
        ], None, "If Sintra is in fog, we start with Quinta da Regaleira's gardens and wells, which suit the mist."),
        ("River of <em>port</em>", "Lisbon → Porto", [
          ("09:00", "Train to Porto", "Three hours in first class."),
          ("15:00", "Port lodge tasting in Gaia", "Old tawnies straight from the cask."),
          ("19:30", "Dinner in Ribeira", "By the river, under the Dom Luís I bridge."),
        ], "Walk across the top deck of the bridge at dusk. The light on Porto is magic.", None),
        ("Terraces &amp; <em>vines</em>", "Douro Valley", [
          ("10:00", "Drive into the valley", "Stop at the Pinhão station tiles on the way."),
          ("12:30", "Lunch at a family quinta", "Among the vines, with their own wines."),
          ("16:00", "Private boat on the river", "The terraces from the water at golden hour."),
        ], None, "Harvest time in September: we can arrange to join the grape stomping."),
      ],
    },
    "images": [
      {"file": "Rabelos en el río Duero, Vila Nova de Gaia, Portugal, 2012-05-09, DD 14.JPG", "alt": "Traditional rabelo boats on the Douro River with Porto behind", "caption": "Rabelo boats on the Douro, Porto", "author": "Diego Delso", "license": "CC BY-SA 3.0"},
      {"file": "Sintra Portugal Palácio da Pena-01.jpg", "alt": "The colourful Pena Palace on a hilltop in Sintra", "caption": "Pena Palace, Sintra", "author": "Uwe Aranas", "license": "CC BY-SA 3.0"},
      {"file": "Cabo Espichel, Portugal, 2012-08-18, DD 08.JPG", "alt": "Sea cliffs at Cabo Espichel on Portugal's Atlantic coast", "caption": "Cabo Espichel, Atlantic coast", "author": "Diego Delso", "license": "CC BY-SA 3.0"},
    ],
  },
  {
    "slug": "france", "name": "France", "adjective": "French",
    "title": "France Tailor-Made Trips: Provence, Riviera & Paris | Travel Personally",
    "description": "Bespoke France itineraries from a local planner: Paris, Provence, the Côte d'Azur and the Loire Valley. See an example trip and start planning yours.",
    "h1": "France, <em>village by village</em>",
    "lede": "Hilltop villages, lavender in July, markets on a Sunday morning and the Riviera at golden hour. France, planned around the good life.",
    "intro": [
      "France is a country of regions, each with its own food, wine and pace. Paris is the classic start, but the trips people remember are often in the countryside: Provence's markets and hill towns, the perched villages above the Riviera, the châteaux of the Loire.",
      "We plan France around the small things that make it: the right market day in each village, a table booked at a family bistro, a driver who knows the back roads through the lavender, and Paris museums at the quiet hours.",
      "Your planner shapes it to you, from a first trip to Paris and Provence to a slow week on the Côte d'Azur.",
    ],
    "glance": [
      ("Best time to go", "May to June and September. Lavender blooms from late June to late July."),
      ("Ideal length", "8 to 12 days for Paris plus one region."),
      ("Getting around", "TGV trains between regions, drivers for the villages."),
      ("Perfect for", "Food and wine lovers, couples and art lovers."),
    ],
    "regions": [
      ("Paris", "Museums at the quiet hours, neighbourhood bistros and the Seine at night."),
      ("Provence", "The Luberon's hill villages, markets and lavender fields."),
      ("The Côte d'Azur", "Nice, Èze, Saint-Paul-de-Vence and the coast to Monaco."),
      ("The Loire Valley", "Châteaux, vineyards and quiet cycling paths."),
    ],
    "experts": [],
    "itinerary": {
      "title": "Provence &amp; the Riviera", "meta": "Example · 8 days · Luberon, Nice, Èze",
      "days": [
        ("Market <em>morning</em>", "The Luberon", [
          ("08:30", "Market day in a hill village", "Cheese, olives and lavender honey, with time for a coffee in the square."),
          ("13:00", "Lunch under the plane trees", "A three-course menu du jour, the French way."),
          ("18:00", "Sunset in Gordes", "The village glowing gold on its hill."),
        ], "Each village has its own market day. We plan your week around them.", None),
        ("Ochre &amp; <em>lavender</em>", "Roussillon &amp; Sénanque", [
          ("09:30", "The ochre trail in Roussillon", "Red and orange cliffs, an easy walk."),
          ("12:30", "Picnic in the vines", "Packed by the village épicerie."),
          ("17:00", "Sénanque Abbey", "Lavender in front of the abbey, in season."),
        ], None, "Out of lavender season? A wine tasting in Châteauneuf-du-Pape instead."),
        ("Down to the <em>sea</em>", "Provence → Nice", [
          ("10:00", "Drive to the coast", "Via the perched village of Saint-Paul-de-Vence."),
          ("16:00", "Old Nice on foot", "The flower market, the old town and the seafront."),
          ("20:00", "Dinner in the old town", "Socca and Niçoise cooking."),
        ], "Climb Castle Hill before dinner. Best view of the bay.", None),
        ("Villages in the <em>sky</em>", "Èze &amp; Cap Ferrat", [
          ("09:30", "Èze village", "A medieval village above the sea, before the crowds."),
          ("13:00", "Lunch on Cap Ferrat", "Then a walk on the coastal path."),
          ("17:30", "Villa Ephrussi gardens", "Nine gardens overlooking both bays."),
        ], None, "If it rains, the Fondation Maeght modern art museum."),
      ],
    },
    "images": [
      {"file": "Èze und Cap Ferrat-Grande Corniche.jpg", "alt": "The hilltop village of Èze above the sea with Cap Ferrat beyond", "caption": "Èze and Cap Ferrat, Côte d'Azur", "author": "Tobi 87", "license": "CC BY-SA 3.0"},
      {"file": "Tour Eiffel Wikimedia Commons.jpg", "alt": "The Eiffel Tower seen from the Champ de Mars, Paris", "caption": "The Eiffel Tower, Paris", "author": "Benh Lieu Song", "license": "CC BY-SA 3.0"},
    ],
  },  {
    "slug": "turkey", "name": "Turkey", "adjective": "Turkish",
    "title": "Turkey Tailor-Made Trips: Istanbul, Cappadocia & Coast | Travel Personally",
    "description": "Private Turkey trips planned by a local expert: Istanbul, Cappadocia's balloons and the Turquoise Coast by gulet. See an example itinerary and plan yours.",
    "h1": "Turkey, <em>two continents</em> in one trip",
    "lede": "Istanbul's bazaars and the Bosphorus, balloons over Cappadocia at dawn and a wooden gulet on the Turquoise Coast.",
    "intro": [
      "Turkey sits where Europe meets Asia, and a good trip shows you both. Istanbul's mosques, bazaars and ferries across the Bosphorus; the fairy chimneys and cave hotels of Cappadocia; and the Turquoise Coast, where ancient ruins sit above clear bays.",
      "The distances are big, so the planning matters. We fly you between regions, book the balloon flight for your first morning so there's a spare day if the wind is wrong, and find a gulet with the right crew for your group.",
      "Your planner handles the timing, the guides and the tables, so you can spend your days on the good parts.",
    ],
    "glance": [
      ("Best time to go", "April to June and September to October. The coast is warm into late October."),
      ("Ideal length", "10 to 14 days for Istanbul, Cappadocia and the coast."),
      ("Getting around", "Short domestic flights between regions, private drivers and gulets."),
      ("Perfect for", "History lovers, foodies and adventurous couples."),
    ],
    "regions": [
      ("Istanbul", "Hagia Sophia, the Grand Bazaar and evenings on the Bosphorus."),
      ("Cappadocia", "Balloons at dawn, cave hotels and valley walks."),
      ("The Turquoise Coast", "Gulet cruises, Kaş, Kalkan and the Lycian Way."),
      ("Ephesus & the Aegean", "One of the best-preserved ancient cities in the world."),
    ],
    "experts": [],
    "itinerary": {
      "title": "Istanbul to Cappadocia", "meta": "Example · 10 days · Istanbul, Cappadocia, Turquoise Coast",
      "days": [
        ("Where two continents <em>meet</em>", "Istanbul", [
          ("09:00", "Hagia Sophia and the Blue Mosque", "With a guide, before the tour groups."),
          ("13:00", "Lunch near the Spice Bazaar", "Kebabs and meze in a family-run lokanta."),
          ("18:00", "Private boat on the Bosphorus", "Palaces and wooden mansions at sunset."),
        ], "Mosques close to visitors at prayer times. We plan your day around them.", None),
        ("Bazaars &amp; <em>bathhouses</em>", "Istanbul", [
          ("10:00", "The Grand Bazaar with a local", "Find the workshops behind the stalls."),
          ("14:00", "A historic hammam", "Steam, scrub and a long rest."),
          ("20:00", "Dinner in Karaköy", "Modern Turkish cooking across the Golden Horn."),
        ], None, "If the bazaar is too busy, a ferry to the Asian side and Kadıköy's food market."),
        ("Balloons at <em>dawn</em>", "Cappadocia", [
          ("05:30", "Hot air balloon flight", "Over the fairy chimneys as the sun comes up."),
          ("11:00", "Rose Valley walk", "Easy trails between rock-cut churches."),
          ("19:30", "Dinner on a cave terrace", "Pottery kebab, broken open at the table."),
        ], "We book your flight for the first morning so there's a spare day if the wind cancels it.", "Wind cancels the balloons? We rebook for the next morning."),
        ("Turquoise <em>bays</em>", "Kaş &amp; the Lycian coast", [
          ("10:00", "Gulet day cruise", "Swim stops in coves only reachable by sea."),
          ("13:00", "Kekova's sunken city", "Ancient ruins under clear water."),
          ("19:00", "Sunset in Kaş", "Dinner in the old town lanes."),
        ], None, None),
      ],
    },
    "images": [
      {"file": "Hot air balloons over Cappadocia 1.jpg", "alt": "Hot air balloons drifting over the rock formations of Cappadocia", "caption": "Balloons over Cappadocia", "author": "Brocken Inaglory", "license": "CC BY-SA 3.0"},
      {"file": "İstanbul 4228.jpg", "alt": "Ortaköy Mosque on the shore of the Bosphorus, Istanbul", "caption": "Ortaköy Mosque on the Bosphorus, Istanbul", "author": "Darwinek", "license": "CC BY-SA 3.0"},
      {"file": "Cappadocia Balloon Inflating Wikimedia Commons.JPG", "alt": "A hot air balloon being inflated before a dawn flight in Cappadocia", "caption": "Getting ready for a dawn flight, Cappadocia", "author": "Benh Lieu Song", "license": "CC BY-SA 3.0"},
    ],
  },
  {
    "slug": "austria", "name": "Austria", "adjective": "Austrian",
    "title": "Austria Tailor-Made Trips: Vienna, Salzburg & the Alps | Travel Personally",
    "description": "Bespoke Austria itineraries from a local planner: Vienna, Salzburg, Hallstatt and the lakes and peaks of the Alps. See an example trip and plan yours.",
    "h1": "Austria, <em>coffee house to alpine lake</em>",
    "lede": "Imperial Vienna, Mozart's Salzburg and lakeside villages under the peaks. Austria, planned with the same care as a good Sachertorte.",
    "intro": [
      "Austria combines grand cities with some of the most beautiful mountain scenery in Europe, and the trains between them are a pleasure in themselves.",
      "We plan Vienna around its coffee houses, palaces and concerts, Salzburg around its old town and music, and the Salzkammergut lakes for slow days on the water. In winter, the Christmas markets and the Alps take over.",
      "Your planner books the concert seats, the lake boats and the mountain huts, and builds in time to simply sit with a coffee and watch the city go by.",
    ],
    "glance": [
      ("Best time to go", "May to September for the lakes and mountains; late November to December for Christmas markets."),
      ("Ideal length", "7 to 10 days for Vienna, Salzburg and the lakes."),
      ("Getting around", "Excellent trains between cities, drivers and boats in the lake district."),
      ("Perfect for", "Music lovers, families, hikers and winter travellers."),
    ],
    "regions": [
      ("Vienna", "Schönbrunn, the Belvedere, coffee houses and the opera."),
      ("Salzburg", "The old town, the fortress and Mozart's birthplace."),
      ("The Salzkammergut", "Hallstatt, Wolfgangsee and lakes under the peaks."),
      ("Tyrol", "Innsbruck, alpine huts and summer hiking or winter skiing."),
    ],
    "experts": [CLEMENS],
    "itinerary": {
      "title": "Vienna to the lakes", "meta": "Example · 7 days · Vienna, Salzburg, Hallstatt",
      "days": [
        ("Imperial <em>Vienna</em>", "Vienna", [
          ("09:00", "Schönbrunn Palace", "The state rooms with a guide, then the gardens up to the Gloriette."),
          ("14:00", "Coffee and cake", "A classic Viennese coffee house. Take your time."),
          ("19:30", "An evening concert", "Seats booked for the opera or a smaller chamber concert."),
        ], "Standing places at the opera are cheap and the view is good. Ask us.", None),
        ("Klimt &amp; the <em>Danube</em>", "Vienna", [
          ("10:00", "The Belvedere", "Klimt's The Kiss, before the groups."),
          ("13:00", "Lunch at the Naschmarkt", "Vienna's food market."),
          ("17:00", "Wine tavern in Grinzing", "New wine among the vineyards at the edge of the city."),
        ], None, "Rainy day? The Kunsthistorisches Museum and its café under the dome."),
        ("The sound of <em>Salzburg</em>", "Vienna → Salzburg", [
          ("09:00", "Train to Salzburg", "Two and a half hours through the countryside."),
          ("14:00", "The old town and fortress", "Funicular up to Hohensalzburg for the view."),
          ("19:30", "Dinner in a historic inn", "Salzburger Nockerl for dessert."),
        ], "Walk the Mönchsberg ridge back down. The best view of the domes.", None),
        ("Lakes &amp; <em>peaks</em>", "Hallstatt", [
          ("08:30", "Drive to Hallstatt", "Arrive early, before the day visitors."),
          ("11:00", "Boat across the lake", "The classic view from the water."),
          ("15:00", "Skywalk viewpoint", "High above the village and the lake."),
        ], None, "Hallstatt crowded? We switch to the quieter Gosau lakes, with the Dachstein glacier as a backdrop."),
      ],
    },
    "images": [
      {"file": "Hallstatt - Gesamtansicht.jpg", "alt": "The lakeside village of Hallstatt under steep Alpine slopes", "caption": "Hallstatt, Salzkammergut", "author": "Taxiarchos228", "license": "Free Art License"},
      {"file": "Salzburg Altstadt Panorama 20170409 02.jpg", "alt": "Panorama of Salzburg's old town and Hohensalzburg Fortress", "caption": "Salzburg's old town and fortress", "author": "Uoaei1", "license": "CC BY-SA 4.0"},
      {"file": "Schloss Schönbrunn Wien 2014 (Zuschnitt 1).jpg", "alt": "The yellow facade of Schönbrunn Palace in Vienna", "caption": "Schönbrunn Palace, Vienna", "author": "Thomas Wolf", "license": "CC BY-SA 3.0 DE"},
    ],
  },
  {
    "slug": "switzerland", "name": "Switzerland", "adjective": "Swiss",
    "title": "Switzerland Tailor-Made Trips: Alps, Lakes & Scenic Trains | Travel Personally",
    "description": "Bespoke Switzerland itineraries from a local planner: Zermatt and the Matterhorn, the Bernese Oberland, Lucerne and the scenic rail routes. See an example trip and plan yours.",
    "h1": "Switzerland, <em>above the clouds</em>",
    "lede": "Glacier trains, lakeside towns and mountain huts with a view of the Matterhorn. Switzerland, planned by someone who knows which cable car to take first.",
    "intro": [
      "Switzerland fits more scenery into a small country than almost anywhere in Europe: waterfalls pouring off cliffs, glacier lakes, car-free mountain villages and cities on the water.",
      "Getting around is famously easy, but the best days still take planning. We time the high summits for clear mornings, book the panoramic trains in the right direction, and find the family-run hotels and mountain restaurants that make a trip feel personal.",
      "Summer hiking, a winter week in the snow or a slow journey by rail from lake to lake: your planner writes it around you, with a plan B for the days the clouds come down.",
    ],
    "glance": [
      ("Best time to go", "June to September for hiking and the lakes; December to March for snow and Christmas markets."),
      ("Ideal length", "7 to 10 days for two or three bases."),
      ("Getting around", "Trains, boats and cable cars on one pass, plus private transfers where it helps."),
      ("Perfect for", "Hikers, families, rail lovers and winter travellers."),
    ],
    "regions": [
      ("Zermatt & the Valais", "The Matterhorn, the Gornergrat railway and a car-free village."),
      ("The Bernese Oberland", "Lauterbrunnen's waterfalls, Grindelwald and the Jungfrau."),
      ("Lucerne & Central Switzerland", "The Chapel Bridge, lake steamers and Mount Pilatus."),
      ("Ticino & the Engadine", "Palm-lined Italian-speaking lakes and St. Moritz's high valley."),
    ],
    "experts": [],
    "itinerary": {
      "title": "Lakes, peaks &amp; panoramic trains", "meta": "Example · 8 days · Lucerne, Lauterbrunnen, Zermatt",
      "days": [
        ("A city on the <em>lake</em>", "Lucerne", [
          ("10:00", "The old town and Chapel Bridge", "Painted bridge panels and frescoed squares with a local guide."),
          ("13:30", "Lake steamer to Vitznau", "Lunch on deck as the mountains close in."),
          ("16:00", "Cogwheel railway up Rigi", "Back down by cable car to Weggis for the evening."),
        ], "Sit on the right-hand side of the steamer going out. That's where the views are.", None),
        ("Valley of <em>waterfalls</em>", "Lucerne → Lauterbrunnen", [
          ("09:00", "Panoramic train over the Brünig Pass", "Reserved seats with big windows."),
          ("13:00", "Lunch in Wengen", "A car-free village above the valley."),
          ("16:00", "Trümmelbach Falls", "Glacier water thundering through the inside of the mountain."),
        ], None, "Low cloud? We swap the high trip for Lake Brienz by boat and Iseltwald's quiet shore."),
        ("The top of <em>Europe</em>", "Jungfraujoch", [
          ("08:00", "Early train to the Jungfraujoch", "The first departure, before the crowds and the cloud."),
          ("12:30", "Lunch at Kleine Scheidegg", "Under the north face of the Eiger."),
          ("16:00", "Walk down to Wengen", "An easy downhill trail through the meadows."),
        ], "Check the summit webcam with us the night before. We'll move the day if it's clouded in.", None),
        ("Face to face with the <em>Matterhorn</em>", "Zermatt", [
          ("08:30", "Gornergrat railway", "Up to 3,089 metres with the Matterhorn in front of you."),
          ("11:00", "Walk past the Riffelsee", "The mountain reflected in the lake on a still morning."),
          ("19:30", "Fondue in a mountain hut", "Then back down by the last train."),
        ], None, "If the Matterhorn hides, the Glacier Paradise cable car often climbs above the cloud."),
      ],
    },
    "images": [
      {"file": "043 Lauterbrunnen Photo by Giles Laurent.jpg", "alt": "The village of Lauterbrunnen in its steep green valley, with a waterfall dropping from the cliffs", "caption": "Lauterbrunnen in spring", "author": "Giles Laurent", "license": "CC BY-SA 4.0"},
      {"file": "Matterhorn Riffelsee 2005-06-11.jpg", "alt": "The Matterhorn reflected in the still water of the Riffelsee", "caption": "The Matterhorn from the Riffelsee, Zermatt", "author": "Dirk Beyer", "license": "CC BY-SA 3.0"},
      {"file": "Luzern asv2022-10 Kapellbrücke img1.jpg", "alt": "Lucerne's wooden Chapel Bridge and water tower lit up at night", "caption": "The Chapel Bridge, Lucerne", "author": "A.Savin", "license": "Free Art License"},
    ],
  },
  {
    "slug": "belgium", "name": "Belgium", "adjective": "Belgian",
    "title": "Belgium Tailor-Made Trips: Bruges, Ghent & Brussels | Travel Personally",
    "description": "Private Belgium trips from a local planner: Brussels, Bruges, Ghent, Antwerp and the Ardennes. Chocolate, beer, art and canals. See an example itinerary and plan yours.",
    "h1": "Belgium, <em>canal by canal</em>",
    "lede": "Medieval squares, Flemish masters, chocolate makers and abbey beer. Belgium, planned by someone who knows where the locals eat.",
    "intro": [
      "Belgium is small enough to cross in a couple of hours and rich enough to fill weeks. Its cities are among the best preserved in Europe, its painters changed the history of art, and its kitchens take chocolate, beer and frites very seriously.",
      "We plan it at an unhurried pace: Bruges early in the morning and after the day-trippers leave, Ghent by boat, Brussels' Grand-Place at night, and tables at the brasseries and estaminets that never make the lists.",
      "Add the Ardennes for forests, castles and river valleys, or the battlefields of Flanders for a quieter, moving day. Your planner fits it all together around you.",
    ],
    "glance": [
      ("Best time to go", "April to June and September; late November to December for Christmas markets."),
      ("Ideal length", "5 to 8 days for Brussels, Bruges and Ghent; add 2 for the Ardennes."),
      ("Getting around", "Fast, frequent trains between cities; a driver for the countryside."),
      ("Perfect for", "Food and beer lovers, art lovers and short city breaks."),
    ],
    "regions": [
      ("Brussels", "The Grand-Place, Art Nouveau houses and the Magritte Museum."),
      ("Bruges", "Canals, almshouses and the Belfry, best before 10am."),
      ("Ghent & Antwerp", "The Ghent Altarpiece, the Graslei and Rubens' house."),
      ("The Ardennes", "Forests, castles and riverside towns like Dinant and Durbuy."),
    ],
    "experts": [],
    "itinerary": {
      "title": "Flanders, slowly", "meta": "Example · 6 days · Brussels, Ghent, Bruges",
      "days": [
        ("The most beautiful <em>square</em>", "Brussels", [
          ("10:00", "The Grand-Place and the Galeries", "Guildhalls, the town hall and Europe's oldest shopping arcade."),
          ("13:00", "Lunch in a classic brasserie", "Moules-frites or carbonnade, with a Belgian beer."),
          ("15:00", "Chocolate workshop", "With a chocolatier in the Sablon, and a box to take home."),
        ], "Come back to the Grand-Place after dark. The lights on the guildhalls are the best part.", None),
        ("Art Nouveau &amp; <em>Magritte</em>", "Brussels", [
          ("10:00", "Art Nouveau walk", "Horta's houses with a guide who opens a few private doors."),
          ("14:00", "The Magritte Museum", "The largest collection of his work in the world."),
          ("19:30", "Dinner in Sainte-Catherine", "The old fish market quarter."),
        ], None, "Monday closures? We swap in the Musical Instruments Museum's rooftop café."),
        ("Mystic <em>Lamb</em>", "Brussels → Ghent", [
          ("09:30", "Train to Ghent", "Half an hour on the express."),
          ("11:00", "The Ghent Altarpiece", "Van Eyck's masterpiece in St Bavo's Cathedral."),
          ("16:00", "Boat on the Leie", "Past the Graslei and Korenlei guild houses."),
        ], "Ghent is livelier and less crowded than Bruges. Many travellers like it more.", None),
        ("Bruges <em>before the crowds</em>", "Bruges", [
          ("08:00", "The Rozenhoedkaai at first light", "The postcard view, with nobody else in it."),
          ("10:00", "Climb the Belfry", "366 steps to the bells and the view over the rooftops."),
          ("15:00", "Beer tasting in a family brewery", "Brewed in the old town since the 1500s."),
        ], None, "Rainy day? The Groeninge Museum's Flemish Primitives and a long lunch."),
      ],
    },
    "images": [
      {"file": "Belgique - Bruxelles - Grand-Place - Côté nord-est.jpg", "alt": "The ornate guildhalls of the Grand-Place in Brussels", "caption": "The Grand-Place, Brussels", "author": "EmDee", "license": "CC BY-SA 3.0"},
      {"file": "Bruegge View from Rozenhoedkaai.jpg", "alt": "Bruges canal at the Rozenhoedkaai with the Belfry tower behind", "caption": "The Rozenhoedkaai, Bruges", "author": "Arcalino", "license": "CC BY-SA 3.0"},
      {"file": "Gent - Graslei (48188680771).jpg", "alt": "Guild houses along the Graslei quay on the river Leie in Ghent", "caption": "The Graslei, Ghent", "author": "Fred Romero", "license": "CC BY 2.0"},
    ],
  },
  {
    "slug": "hungary", "name": "Hungary", "adjective": "Hungarian",
    "title": "Hungary Tailor-Made Trips: Budapest, the Danube & Tokaj | Travel Personally",
    "description": "Private, tailor-made Hungary trips from a local planner: Budapest's thermal baths, the Danube Bend, Lake Balaton and the Tokaj wine region. See an example itinerary and start planning yours.",
    "h1": "Hungary, <em>where the Danube slows down</em>",
    "lede": "Thermal baths under painted domes, coffee houses built like palaces and wine cellars cut into volcanic hills. Hungary, planned by someone who knows its rhythm.",
    "intro": [
      "Hungary is easy to love and surprisingly easy to underestimate. Budapest gets the headlines, with its Parliament on the river, its castle on the hill and its thermal baths, but the country around it is full of quieter pleasures: painted river towns, a lake the size of a small sea, and wine regions that were famous centuries before anyone had heard of Napa.",
      "We plan Hungary around its rhythms: the baths in the early morning when the steam is still rising, coffee and cake in a grand café in the afternoon, a boat up the Danube Bend, and a cellar in Tokaj where the winemaker pours the sweet Aszú himself.",
      "Whether it is a long weekend in Budapest or a week that takes in the river, the lake and the vineyards, your planner writes each day around you.",
    ],
    "glance": [
      ("Best time to go", "April to June and September to October. Summer is hot and lively; December brings the Christmas markets."),
      ("Ideal length", "5 to 9 days for Budapest plus the Danube Bend, Lake Balaton or Tokaj."),
      ("Getting around", "Trains and private drivers between regions; Budapest is best on foot and by tram."),
      ("Perfect for", "Couples, food and wine lovers, spa lovers and city-break travellers."),
    ],
    "regions": [
      ("Budapest", "Castle Hill, the Parliament, the thermal baths and the grand coffee houses."),
      ("The Danube Bend", "Szentendre's painted lanes, Visegrád's citadel and Esztergom's basilica."),
      ("Lake Balaton", "The Tihany peninsula, lakeside villages and the vineyards of the north shore."),
      ("Tokaj", "Volcanic hills, old cellars and the golden Aszú wines."),
    ],
    "experts": [CLEMENS],
    "itinerary": {
      "title": "Budapest &amp; the Danube Bend", "meta": "Example · 7 days · Budapest, Szentendre, Visegrád, Tokaj",
      "days": [
        ("Two cities, <em>one river</em>", "Budapest", [
          ("09:30", "Castle Hill with a local guide", "The Fishermen's Bastion and Matthias Church before the tour groups."),
          ("13:00", "Lunch in the Castle District", "Goulash the way a Hungarian grandmother makes it."),
          ("19:30", "Danube cruise at dusk", "The Parliament and the bridges lighting up as you pass."),
        ], "Walk back across the Chain Bridge after the cruise. The view of the castle is the best in the city.", None),
        ("Baths &amp; <em>coffee houses</em>", "Budapest", [
          ("08:00", "The Széchenyi Baths", "Steaming outdoor pools in a yellow palace, before the crowds."),
          ("12:30", "The Central Market Hall", "Paprika, salami and lángos at the upstairs counters."),
          ("16:00", "Coffee and cake in a grand café", "Gilded ceilings and a slice of Dobos torte."),
        ], "Go to the baths early on a weekday: the pools are steaming and almost empty.", None),
        ("Up the <em>Danube Bend</em>", "Budapest → Szentendre → Visegrád", [
          ("09:30", "Szentendre's painted lanes", "An artists' town of churches, galleries and cobbled streets."),
          ("13:00", "Lunch by the river", "Fish soup and a glass of local white."),
          ("15:30", "The citadel at Visegrád", "The best view of the river's great bend."),
        ], None, "Too windy for the boat back? Your driver takes you home along the river road."),
        ("Golden wine, <em>cool cellars</em>", "Tokaj", [
          ("10:30", "A family cellar in Tokaj", "Tunnels lined with black mould that the winemakers swear by."),
          ("13:00", "Lunch at the winery", "Paired with dry Furmint and the sweet Aszú."),
          ("17:00", "An evening walk in Tokaj town", "Where the Bodrog meets the Tisza."),
        ], "Ask for a taste of the Eszencia. It is rare, and worth it.", None),
      ],
    },
    "images": [HU_PARLIAMENT, HU_BATHS, HU_DANUBE_BEND],
  },
]

# Itinerary day photos: the photo at the top of each sample trip swaps to match the
# selected day. "day_photos" in a country's itinerary lists one entry per day: a number
# picks one of that country's "images" (0 = hero), a dict is a photo of its own.
# Every photo below was checked on Commons (subject, photographer, licence) on 2026-12-10.
# A photo without "author" is credited as "Wikimedia Commons" with a link to its file page.
ATHENS = _p("1029 Acropolis of Athens in Greece at night Photo by Giles Laurent.jpg",
            "The Acropolis of Athens lit up at night", "The Acropolis, Athens", "Giles Laurent", "CC BY-SA 4.0")
SARAKINIKO = _p("Sarakiniko Beach on the island of Milos, Greece.jpg",
                "The white volcanic rocks of Sarakiniko beach on Milos", "Sarakiniko, Milos", "dronepicr", "CC BY 2.0")
KLEFTIKO = _p("Kleftiko, Milos, 152805.jpg", "Sea arches and caves at Kleftiko on Milos",
              "Kleftiko, Milos", "Zde", "CC BY-SA 4.0")
FOLEGANDROS = _p("Panagia of Folegandros, the view from road to Ano Meria, 076085.jpg",
                 "The Panagia church above the cliffs of Folegandros", "Panagia church, Folegandros", "Zde", "CC BY-SA 4.0")

# The homepage sample trip (index.html, panels d1..d4). build_pages.py writes these onto it;
# a photo with "src" is one of our own files (no credit needed).
HOMEPAGE_DAY_PHOTOS = [SARAKINIKO, KLEFTIKO, FOLEGANDROS,
                       {"src": "images/beautiful-view-oia-santorini-lit-up-ocean-background.jpg",
                        "alt": "Oia on Santorini lit up at dusk above the sea", "caption": "Oia, Santorini"}]

# Homepage hero photos that aren't used anywhere else on the site (the rest of the hero's
# rotating photos in index.html are the country pages' photos, already credited there).
HOMEPAGE_HERO_PHOTOS = [
    _p("Tram 28 (5833810313).jpg", "A yellow number 28 tram climbing a narrow street in Lisbon",
       "Tram 28, Lisbon", "Ewan Munro", "CC BY-SA 2.0"),
]

DAY_PHOTOS = {
  "greece": [ATHENS, SARAKINIKO, KLEFTIKO, 0],
  "italy": [0, _p("Positano Sea.JPG", "Positano's houses stacked up the cliffs, seen from the sea", "Positano from the sea", "JeCCo", "CC BY 4.0"), 2, _p("Fortezza-Montalcino-SI-IT.jpg", "The medieval fortress of Montalcino", "The fortress, Montalcino", "Type17", "CC BY 2.5")],
  "spain": [_p("Reales Alcázares de Sevilla - Patio de las Doncellas.jpg", "The Patio de las Doncellas, with its long pool, in the Real Alcázar of Seville", "Patio de las Doncellas, Real Alcázar, Seville", "Kiko León", "CC BY-SA 4.0"),
            _p("Interior de la Mezquita de Córdoba.jpg", "Red and white striped arches inside the Mezquita of Córdoba", "The Mezquita, Córdoba", "Antonio Palacios", "CC BY 2.0"),
            1, _p("Pampaneira general view.jpg", "The white village of Pampaneira on a slope of the Sierra Nevada", "Pampaneira, Las Alpujarras", "Sebb", "CC BY-SA 3.0")],
  "croatia": [_p("Peristyle of Diocletian's Palace - Split - 51387487617.jpg", "The columned Peristyle of Diocletian's Palace in Split", "Diocletian's Palace, Split", "TimeTravelRome", "CC BY 2.0"),
              _p("Hvar grad.JPG", "Hvar town and its harbour, with the Pakleni islands offshore", "Hvar town and the Pakleni islands", "Andres rus", "CC BY-SA 3.0"),
              _p("Stiniva beach, island of Vis, Croatia (2).jpg", "The narrow rock gateway into Stiniva cove on Vis", "Stiniva, Vis", "Ante Perkovic", "CC BY-SA 3.0"),
              2],
  "portugal": [_p("Alfama lisboa.jpg", "Rooftops of the Alfama quarter running down to the Tagus", "Alfama, Lisbon", "Morgan Sand", "CC BY-SA 3.0"),
               1, 0, _p("Terraced vineyards of the Douro.jpg", "Terraced vineyards along the Douro river", "The Douro Valley", "Rosino", "CC BY-SA 2.0")],
  "turkey": [_p("Hagia Sophia Mars 2013.jpg", "Hagia Sophia and its minarets in Istanbul", "Hagia Sophia, Istanbul", "Arild Vågen", "CC BY-SA 3.0"),
             _p("Istanbul.GrandBazaar003.jpg", "Lamps and painted arches in the Grand Bazaar, Istanbul", "The Grand Bazaar, Istanbul", "JoJan", "CC BY 3.0"),
             0, _p("Sunken City Ruins in Kekova.jpg", "Ancient ruins at the water's edge in Simena, Kekova", "Simena, Kekova", "JamesDavidShoots", "CC BY-SA 4.0")],
  "austria": [2, _p("Oberes Belvedere Wien.jpg", "The Upper Belvedere palace in Vienna", "The Upper Belvedere, Vienna", "Belvedere, Wien", "CC BY-SA 3.0 AT"), 1, 0],
  "switzerland": [2, 0, _p("Aletsch Glacier from Jungfraujoch (2).jpg", "The Aletsch Glacier seen from the Jungfraujoch", "The Aletsch Glacier from the Jungfraujoch", "Gzzz", "CC BY-SA 4.0"), 1],
  "hungary": [_p("Fisherman's Bastion, Budapest, Hungary.jpg", "The white turrets and stairways of the Fisherman's Bastion on Castle Hill",
                 "The Fisherman's Bastion, Budapest", "Veronika.szappanos", "CC BY-SA 4.0"), 1, 2,
              _p("Tokaj.jpg", "The town of Tokaj on the river below its vineyard hills", "Tokaj", "Gorcsev1313", "CC0")],
  "belgium": [0, _p("Tassel House stairway.JPG", "Victor Horta's Art Nouveau stairway in the Hôtel Tassel, Brussels", "Hôtel Tassel, Brussels", "Henry Townsend", "Public domain"), 2, 1],
}
for _c in COUNTRIES:
    _c["itinerary"]["day_photos"] = DAY_PHOTOS.get(_c["slug"], [])

# Greece story photos, checked on Commons (subject, photographer, licence) on 2026-12-10.
GR_ATHENS = _p("Attica 06-13 Athens 50 View from Philopappos - Acropolis Hill.jpg",
               "The Acropolis and the Parthenon seen from Philopappos Hill", "The Acropolis from Philopappos Hill, Athens", "A.Savin", "CC BY-SA 3.0")
GR_TABLE = _p("Greek salad and Tzatziki.jpg", "A Greek salad with feta, tzatziki and bread on a wooden taverna table",
              "Greek salad, tzatziki and bread", "Paasikivi", "CC BY-SA 4.0")
GR_WINE = _p("Old vines at Domaine Sigalas in Santorini, Greece.jpg", "Old basket-trained vines growing low in a Santorini vineyard",
             "Old vines at Domaine Sigalas, Santorini", "Treephoto", "CC BY-SA 4.0")
GR_WHO = _p("Balos Lagoon seen from Gramvousa.jpg", "The turquoise water of Balos Lagoon in Crete, seen from Gramvousa",
            "Balos Lagoon, Crete", "Przemek Pietrak", "CC BY-SA 3.0")
GR_MERAKI = _p("Moni Naxos Greece 2018080818570N06177.jpg", "Wooden chairs and stone tables of a village taverna in Moni, Naxos",
               "A village taverna in Moni, Naxos", "Stepanps", "CC BY-SA 4.0")

# Long-form country stories, shown between the intro and the planner card, in
# chapters with a photo each (sides alternate). The first "open" chapters show in
# full; the rest sit behind "Keep reading". "closing" is set in large type at the end.
# Countries without a story just show their short intro.
# (The old "Postcards" gallery under the sample trip was removed in Dec 2026; that
# slot may later hold small-group trips or a row of extra sample trips to browse.)
STORIES = {
  "greece": {
    "open": 2,
    "chapters": [
      {"title": "Athens", "photo": GR_ATHENS, "paras": [
        "To wander through Athens is to walk through the accumulated dreams of Western civilization. The Acropolis presides over the city with the serene authority of an elderly professor who has seen every argument before and remains unconvinced by most of them. Beneath it, the streets of Plaka and Monastiraki offer a delightful mixture of ancient stones, Byzantine churches, neoclassical buildings, lively cafés and shops selling everything from handmade sandals to objects whose original purpose is best left to the imagination.",
      ]},
      {"title": "Beyond Athens", "photo": 2, "paras": [
        "Yet Greece is much more than Athens. Across the mainland, ancient theaters, temples, monasteries and archaeological sites reveal the extraordinary breadth of its past. Delphi, once considered the centre of the known world, still possesses an atmosphere of almost theatrical mysticism. Olympia recalls the origins of the Olympic Games, while Mycenae transports visitors to the heroic age of Agamemnon. At Meteora, monasteries cling to towering rock formations in a landscape that seems to have been designed by an artist with an unusually generous imagination. And in the Peloponnese, medieval castles, ancient cities and picturesque villages provide an endless invitation to explore.",
      ]},
      {"title": "At the table", "photo": GR_TABLE, "paras": [
        "But Greece has never been a country content to live exclusively in its past. Its culture is very much alive, and nowhere is this more evident than around the dinner table.",
        "Greek cuisine is a celebration of simplicity, freshness and ingredients that have not been subjected to unnecessary interference. The olive oil, often referred to as liquid gold, is the foundation of countless dishes. Greek olives, particularly those from Kalamata, are renowned throughout the world. Feta cheese, mountain herbs, wild oregano, thyme honey, capers, sun-dried tomatoes and freshly caught seafood are among the treasures that make their way from local producers to village tavernas.",
        "There is the familiar Greek salad, with its generous slab of feta, ripe tomatoes, cucumber, olives and olive oil; grilled octopus, tender and delicately smoky; freshly baked bread accompanied by tzatziki; slow-cooked lamb, moussaka and delicate little pastries filled with cheese or honey. On Crete, visitors discover a remarkable culinary tradition built around local cheeses, mountain greens, exceptional olive oil and the celebrated Cretan diet. In the Cyclades, seafood takes centre stage, while the Ionian Islands offer their own distinctive influences, reflecting centuries of Venetian and Mediterranean connections.",
      ]},
      {"title": "The wine", "photo": GR_WINE, "paras": [
        "And then there is the wine. Greece has been producing wine for thousands of years, although modern Greek vineyards have only recently begun receiving the international recognition they deserve. Assyrtiko from Santorini, robust reds from the Peloponnese and indigenous varieties from northern Greece offer a fascinating introduction to a wine culture that is both ancient and increasingly sophisticated.",
      ]},
      {"title": "The islands", "photo": 1, "paras": [
        "Of course, no account of Greece would be complete without its islands. They are scattered across the Aegean and Ionian seas like an extravagant collection of jewels, each with its own personality, landscape and particular understanding of the art of doing very little.",
        "Santorini, with its whitewashed villages, blue-domed churches and spectacular sunsets, has become almost synonymous with romance. It is a favourite destination for honeymooners, who arrive in search of breathtaking views, intimate boutique hotels and dinners overlooking the caldera. Mykonos offers a rather different interpretation of paradise, combining beautiful beaches, stylish restaurants, sophisticated nightlife and a cosmopolitan atmosphere.",
        "Crete, the largest Greek island, is practically a country in its own right, with magnificent beaches, ancient Minoan palaces, dramatic gorges, mountain villages and a culinary heritage that deserves serious attention. Corfu charms visitors with its Venetian architecture and lush countryside, while Rhodes combines medieval grandeur with long sandy beaches. Kefalonia, Zakynthos, Paros, Naxos and countless smaller islands offer their own variations on the Greek summer: turquoise waters, hidden coves, fishing harbours and villages where time appears to have misplaced its wristwatch.",
      ]},
      {"title": "Who it's for", "photo": GR_WHO, "paras": [
        "For families, Greece is an especially rewarding destination. Warm hospitality, relatively short distances between many attractions, beautiful beaches and an abundance of outdoor activities make it ideal for holidays shared by several generations. Children can explore ancient ruins, swim in remarkably clear waters, enjoy boat excursions and discover the simple pleasure of eating ice cream in a village square long after sunset. Parents, meanwhile, may discover that a holiday in which nobody is required to hurry is an unexpectedly effective form of therapy.",
        "For couples, the possibilities are equally appealing. A honeymoon might involve a private villa overlooking the Aegean, a sailing excursion to secluded beaches, a candlelit dinner in a traditional taverna or several days spent wandering through picturesque villages. Those with a passion for history and culture can embark on journeys through classical Greece, Byzantine monasteries, archaeological treasures and the remarkable traditions that have shaped the country over thousands of years.",
        "And perhaps this is Greece's greatest attraction: it refuses to be just one thing. It can be a romantic escape, a family adventure, a cultural pilgrimage, a gastronomic journey or simply an opportunity to sit beside the sea and contemplate the extraordinary good fortune of being exactly where you are.",
      ]},
      {"title": "Meraki", "photo": GR_MERAKI, "paras": [
        "The Greeks have a word, meraki, which describes doing something with soul, creativity and love. It is an idea that seems to permeate the country, from the preparation of a traditional meal to the restoration of an old village house, from the warmth of a family-run hotel to the generosity of a stranger who insists that you try just one more local delicacy.",
        "Greece does not particularly concern itself with impressing you. It has been here for a very long time and is perfectly confident that you will eventually understand its charms. It offers its history without solemnity, its beauty without pretension, and its hospitality without keeping count.",
        "You may arrive for the beaches, the sunshine or the ancient monuments. You may leave with photographs, souvenirs and a suitcase containing considerably more olive oil than you had originally intended to purchase.",
      ]},
    ],
    "closing": "But somewhere along the way, Greece will have given you something rather more valuable: the memory of a place where life, for a little while, seemed to be lived at precisely the right pace.",
  },
}
# Story photos for the other countries, checked on Commons (subject, photographer,
# licence) on 2026-12-10. One per chapter: a dict is a photo of its own, a number
# picks one of the country's "images", "d<n>" reuses the sample trip's day-n photo.
STORY_PHOTOS = {
  "italy": [_p("Colosseum in Rome, Italy - April 2007.jpg", "The Colosseum in Rome under a blue sky", "The Colosseum, Rome", "Diliff", "CC BY-SA 2.5"),
            _p("Tagliatelle al ragù.jpg", "A plate of tagliatelle with a rich meat ragù", "Tagliatelle al ragù", "Catia Giaccherini", "CC BY-SA 3.0"),
            "d4", 2, "d2", 1],
  "france": [1,
             _p("Mont-Saint-Michel vu du ciel.jpg", "Mont-Saint-Michel rising from the tidal flats, seen from the air", "Mont-Saint-Michel, Normandy", "Amaustan", "CC BY-SA 4.0"),
             _p("Burgundy vineyards.jpg", "Rows of vines in a Burgundy vineyard", "Vineyards in Burgundy", "Philip Larson", "CC BY-SA 2.0"),
             _p("Calanque de Sormiou.jpg", "The turquoise inlet of the Calanque de Sormiou near Marseille", "Calanque de Sormiou, Provence", "Pumbaa80", "CC BY-SA 2.5"),
             _p("Chambord Castle Northwest facade.jpg", "The Château de Chambord reflected in its moat", "Château de Chambord, Loire Valley", "Benh Lieu Song", "CC BY-SA 3.0"),
             _p("Abbaye de Sénanque.jpg", "Lavender in bloom in front of Sénanque Abbey in Provence", "Sénanque Abbey, Provence", "Guillaume 1995", "Public domain")],
  "croatia": ["d1", 1, "d2",
              _p("Skampi Na Zaru - Konoba Ivan (14929244641).jpg", "Grilled Adriatic scampi served in a Croatian konoba", "Grilled scampi in a konoba", "Haydn Blackey", "CC BY-SA 2.0"),
              "d3",
              _p("Rovinj.jpg", "The red rooftops and harbour of Rovinj in Istria", "Rovinj, Istria")],
  "turkey": ["d1",
             _p("Ephesus Celsus Library Façade.jpg", "The marble façade of the Library of Celsus at Ephesus", "The Library of Celsus, Ephesus", "Benh Lieu Song", "CC BY-SA 3.0"),
             "d4",
             _p("Turkish breakfast.jpg", "A table laid with a Turkish breakfast of breads, cheeses, eggs and spreads", "A Turkish breakfast", "Wimmiden", "CC BY-SA 4.0"),
             2,
             _p("Turkish tea.jpg", "A tulip glass of Turkish tea on a tiled table", "Turkish tea", "Bertilvidet", "CC BY 2.5")],
  "austria": [2,
              _p("Café Central Interior1.jpg", "The vaulted, pillared interior of Café Central in Vienna", "Café Central, Vienna", "rboed", "CC BY 2.0"),
              1,
              _p("Großglockner.jpg", "Alpine peaks rising above the clouds in the Hohe Tauern", "Peaks around the Großglockner", "Anikinearthwalker", "CC0"),
              _p("Sachertorte DSC03027.JPG", "A slice of Sachertorte with whipped cream at the Hotel Sacher", "Sachertorte at the Hotel Sacher, Vienna", "David Monniaux", "CC BY-SA 3.0"),
              _p("Dürnstein.jpg", "Dürnstein and its ruined castle above the Danube in the Wachau", "Dürnstein, the Wachau", "Footyfanatic3000", "CC BY-SA 3.0"),
              "d2"],
  "spain": [1,
            _p("Sagrada Familia 01.jpg", "The spires of the Sagrada Família rising over Barcelona", "The Sagrada Família, Barcelona", "Bernard Gagnon", "CC BY-SA 3.0"),
            _p("Cala Mesquida beach in Mallorca, Spain (47988460597).jpg", "The wide sandy bay and turquoise water of Cala Mesquida, Mallorca", "Cala Mesquida, Mallorca", "dronepicr", "CC BY 2.0"),
            _p("Paella de marisco 01.jpg", "A seafood paella with prawns, mussels and lemon", "Seafood paella", "Manuel M. Vicente", "CC BY 2.0"),
            _p("Flamenco dancer.jpg", "A flamenco dancer in a white dress lit on a dark stage", "Flamenco", "Karnivoros", "CC BY 4.0"),
            "d4", "d1"],
  "portugal": [_p("Mosteiro dos Jeronimos - Cloister - Arcades.jpg", "The carved stone arcades of the Jerónimos Monastery cloister", "Jerónimos Monastery, Lisbon", "Ingo Mehling", "CC BY-SA 4.0"),
               1,
               _p("Praia da Marinha.jpg", "Golden cliffs and sea stacks above Praia da Marinha in the Algarve", "Praia da Marinha, the Algarve", "Had01", "Public domain"),
               _p("Pastel de nata.jpg", "A pastel de nata held up on a Lisbon street", "Pastel de nata, Lisbon", "Fitri Penyalai", "CC BY-SA 4.0"),
               "d4", 2, "d1"],
  "switzerland": [_p("Bern Altstadt.jpg", "The arcaded old town of Bern seen from the Zytglogge clock tower", "Bern's old town from the Zytglogge", "WillYs Fotowerkstatt", "CC BY 3.0"),
                  0,
                  _p("Lavaux.jpg", "Terraced Lavaux vineyards above Lake Geneva", "The Lavaux vineyards above Lake Geneva", "Zacharie Grossen", "CC BY-SA 3.0"),
                  2,
                  _p("Swiss cheese fondue.JPG", "A pot of Swiss cheese fondue with bread on long forks", "Cheese fondue, Geneva", "Brücke-Osteuropa", "CC0"),
                  "d3", 1],
  "belgium": [0, 1, 2,
              _p("Dinant.jpg", "Dinant's collegiate church beneath the citadel on its cliff above the Meuse", "Dinant and its citadel", "Zinneke", "CC BY-SA 3.0"),
              _p("Moules-frites.jpg", "A pot of mussels with a cone of fries in Brussels", "Moules-frites, Brussels", "Bloguer", "CC BY-SA 4.0"),
              "d2"],
  "hungary": ["d1", 1, 2,
              _p("Hungarian State Opera.jpg", "The façade of the Hungarian State Opera on Andrássy Avenue", "The Hungarian State Opera, Budapest", "Mmatwiejszyn", "CC BY-SA 4.0"),
              _p("Gulyásleves.jpg", "A bowl of Hungarian gulyás soup", "Gulyás", "Christo", "CC BY-SA 4.0"),
              _p("Tihany Abbey Balaton panorama at sunset.jpg", "Tihany Abbey above Lake Balaton at sunset", "Tihany Abbey and Lake Balaton", "Lukke", "CC BY-SA 3.0"),
              0, "d4"],
}

# The other countries' stories: text in tools/stories.py, one photo per chapter here
# (a number picks one of the country's "images" or "day_photos" via "d<n>").
from stories import TEXT as _TEXT  # noqa: E402
for _slug, _t in _TEXT.items():
    STORIES[_slug] = {"open": 2, "chapters": [{"title": h, "paras": ps, "photo": None} for h, ps in _t["chapters"]],
                      "closing": _t["closing"]}

for _c in COUNTRIES:
    _t = _TEXT.get(_c["slug"])
    if _t:
        _c["h1"] = f'{_c["name"]}, <em>{_t["title"]}</em>'
        _c["h1_long"] = len(_t["title"]) > 30
        _c["intro"] = _t["intro"]
    _st = STORIES.get(_c["slug"])
    if _st:
        _ph = STORY_PHOTOS.get(_c["slug"])
        for _i, _ch in enumerate(_st["chapters"]):
            if _ph:
                _ch["photo"] = _ph[_i]
            if isinstance(_ch["photo"], int):
                _ch["photo"] = _c["images"][_ch["photo"]]
            elif isinstance(_ch["photo"], str):  # "d2" = the sample trip's day 2 photo
                _ch["photo"] = _c["itinerary"]["day_photos"][int(_ch["photo"][1:]) - 1]
                if isinstance(_ch["photo"], int):
                    _ch["photo"] = _c["images"][_ch["photo"]]
        if isinstance(_st["closing"], str):
            _st["closing"] = [_st["closing"]]
    _c["story"] = _st
