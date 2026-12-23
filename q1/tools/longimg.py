import json
S=' Cinematic painterly oil-painting style, muted period colours, dramatic light, historically accurate clothing and setting, no recognisable real person, no readable text or lettering in the image. Horizontal 16:9.'
P={}
P['UL1']='''1|Joyful crowd celebrating at night with lamps and marigolds in a Delhi street, August 1947
1|Silent mud-brick village at a dusty crossroads in Punjab at dawn, villagers standing uncertainly, August 1947
1|Old paper map of northern India on a desk with no border drawn on it, a pen lying across it, lamplight, 1940s
1|Englishman in a linen suit seen from behind packing a trunk in a hot colonial room, ceiling fan, 1947
2|Wood-panelled London barrister's chambers in the rain, a lawyer seen from behind at his desk, 1947
2|1940s propeller airliner landing on a shimmering hot airfield near Delhi, 1947
2|Lone desk piled with maps and files in a hot Delhi bungalow, ceiling fan, closed shutters, July 1947
2|Four judges in 1940s suits, two on each side of a long table, facing each other in silence, British India, 1947
2|Brass balance scale stuck exactly level on a desk between two stacks of papers, dim colonial office, 1947
2|Aerial view of endless Punjab farmland with villages and rivers in golden light, 1940s
3|Great Punjab canal headworks and sluice gates seen from above, water rushing, 1940s
3|Hand moving a pencil line across an old map of rivers and canals, close-up, lamplight, 1947
3|Steam train crossing a long iron bridge over a wide Punjab river, 1940s
3|Census clerk with a ledger questioning a family outside a village house, British India, 1941
3|Towering stacks of petitions tied with string in a government office, British India, 1947
3|Crowded public hearing in a Lahore courtroom with ceiling fans and lawyers standing, July 1947
4|Busy bazaar street of old Lahore at dusk with balconies, tongas and lamps, 1940s
4|Two elderly men talking over tea in a quiet London drawing room, seen from behind, 1970s
4|Ferozepur railway bridge and canal gates across the Sutlej river, soldiers guarding, 1947
4|Two men in a closed room bending over a map at night, faces in shadow, 1947
4|Papers curling to ash in a fireplace, close-up, 1947
4|Green forested hill village in the Chittagong hills with bamboo houses on stilts, people gathered round a flagpole, 1947
5|Sealed envelope lying in an open desk drawer while fireworks light the window behind it, New Delhi, August 1947
5|Grand colonial palace in New Delhi lit up at night for a ceremony, cars arriving, August 1947
5|Printed map being pinned to a public wall as a worried crowd presses close, Punjab, August 1947
5|Small group of soldiers on a truck watching smoke on the horizon over flat fields, Punjab, 1947
5|Endless column of refugees with bullock carts crossing a plain, seen from very far away, dust and sunset, Punjab, 1947
5|Crowded steam train with families sitting on the roof crossing a plain at sunrise, seen from a distance, Punjab, 1947
5|Empty railway platform at dawn with abandoned bundles and a single lamp, Punjab, 1947
6|1940s propeller aircraft climbing away from an airfield at dawn, seen from the ground, India, 1947
6|Hand pushing a cheque back across a polished desk, close-up, 1940s
6|British and Indian politicians in 1940s dress around a conference table seen from behind, calendar on the wall, New Delhi, 1947
6|Surveyor with a theodolite standing alone in a wheat field between two villages, Punjab, 1940s
6|Barbed wire fence running across a green wheat field with a village on each side, evening, Punjab
6|Old neighbours of different faiths sitting together on a village cot under a banyan tree, Punjab, 1940s
6|Dark old map of the Punjab with one thin glowing line running across it'''
P['UL2']='''1|Soviet underground command bunker bathed in red alarm light, officers frozen at consoles, 1983
1|Hand gripping a red telephone receiver beside a glowing control panel, close-up, 1983
1|Soviet city at night seen from above, peaceful, snow on the roofs, 1980s
1|Silhouette of a lone officer standing in front of a huge glowing wall screen, 1983
2|American destroyers in line on a rough grey Atlantic sea, October 1962
2|Soviet diesel submarine gliding through dark blue water seen from the side, 1962
2|Cramped submarine compartment in dim red light, exhausted sailors stripped to vests, sweat and pipes, 1962
2|Underwater explosion bubbles bursting near the dark hull of a submarine, 1962
2|Sealed torpedo hatch with a red-painted wheel in a narrow submarine bow, 1962
2|Two submarine officers arguing in a tight control room lit by dials, faces in shadow, 1962
3|Submarine surfacing at night into blinding searchlights from a ship, spray, 1962
3|Low-flying patrol aircraft roaring over a submarine at night with bright flares, 1962
3|Officers on a submarine bridge shielding their eyes from a dazzling light, 1962
3|Narrow vertical submarine ladder seen from below with a man stuck in the hatch above, light behind him, 1962
3|Signal lamp blinking from the deck of a warship at night across black water, 1962
3|Elderly naval veteran seen from behind speaking to a small audience in a plain Russian hall, 1997
4|Early-warning satellite above sunlit high clouds at the edge of the Earth, 1983
4|Five bright blips on a dark green radar-like screen, close-up, no numbers, 1983
4|Korean-style 1980s jumbo airliner alone in a dark night sky over the ocean, 1983
4|Engineer-officer seen from behind studying long paper printouts under a lamp in a bunker, 1983
4|Wall clock and an empty chair in a silent bunker, soldiers waiting, 1983
4|Sunlight flashing brilliantly off the top of high clouds seen from space
4|Blank open logbook and a pen on a metal desk, 1983
4|Small modest flat with one window and an old armchair in a Russian apartment block, winter
5|Tall research rocket rising into green northern lights over snowy Norwegian mountains, January 1995
5|Norwegian scientists in parkas watching a launch from a snowy hut at dawn, 1995
5|Russian radar operator frozen in front of a glowing screen, 1990s
5|Giant Arctic radar dome in snow at dawn, 1990s
5|Black leather briefcase standing open on a polished Kremlin desk, a hand hovering above it, 1995
5|Unopened letter lying in a wooden tray under a pile of files in a dull office, 1990s
5|Rocket trail curving away over a dark Arctic sea, stars, 1995
6|Three dim rooms side by side in one picture: a submarine control room, a bunker and a radar station
6|Close-up of a mechanical stopwatch in a gloved hand, red light
6|Modern dark server room with rows of blinking lights, a lone chair in the middle
6|Empty bunker chair facing a glowing wall screen, a telephone off its hook, 1983
6|Peaceful sunrise over a quiet city with people walking to work, 1980s'''
P['UL3']='''1|Huge theatrical crowd of soldiers charging across a floodlit square toward a palace at night, stage-like, Petrograd, 1920
1|Old wooden film camera on a tripod pointing at a palace square full of costumed performers, Petrograd, 1920
1|Quiet empty palace square at night with light snow and one lamp, Petrograd, 1917
1|Old school book lying open on a desk showing a painting of a charging crowd, no text visible
2|Man in a wig and cap with a bandage round his face sitting alone on an empty tram at night, face hidden, Petrograd, 1917
2|Patrol of soldiers holding up a lantern to a bandaged man in a dark street, Petrograd, 1917
2|Large columned former girls' school lit up at night with armoured cars and bonfires outside, Petrograd, 1917
2|Armed workers and soldiers walking into a telephone exchange as guards step aside, Petrograd, 1917
2|Soldiers around a brazier on a bridge over the Neva at night, Petrograd, 1917
2|Old map of Petrograd by lamplight with small red counters placed on it, 1917
2|Grey morning over the Neva river with the long Winter Palace on the bank, November 1917
3|Open 1910s motor car speeding past groups of soldiers in a grey street, Petrograd, 1917
3|Tired ministers in dark suits waiting around a long table in a richly decorated palace room, Petrograd, 1917
3|Young military cadets asleep on mattresses in a gilded palace hall, rifles stacked, Petrograd, 1917
3|Women soldiers in greatcoats behind a barricade of logs outside a palace, Petrograd, 1917
3|Hungry soldiers leaving a palace courtyard with their packs at dusk, Petrograd, 1917
3|Man searching for a red lantern in a dark fortress storeroom, Petrograd, 1917
3|Glittering opera house interior with a full audience, Petrograd, 1917
3|Tram passing a lit restaurant on a wet evening street, people dining inside, Petrograd, 1917
4|Three-funnelled cruiser on a dark river firing one bright muzzle flash at night, Petrograd, 1917
4|Shell hole in the wall of an ornate palace room, dust in the air, no people, 1917
4|Palace ballroom turned into a hospital ward with rows of beds and nurses, Petrograd, 1917
4|Small group of armed men creeping through a dark palace corridor with a lantern, Petrograd, 1917
4|Endless maze of gilded palace doors and staircases in the dark, one lantern far away, 1917
4|Door opening on a table of exhausted ministers at two in the morning, lamplight, Petrograd, 1917
4|Clock on a palace mantelpiece in a dim room, dust and broken glass on the floor, 1917
5|Smoky packed hall of soldiers and workers at a mass meeting under chandeliers, Petrograd, 1917
5|Angry delegates standing up and walking out between rows of benches, Petrograd, 1917
5|Rows of empty chairs in a smoky meeting hall, papers on the floor, 1917
5|Forest of raised hands voting in a crowded hall, seen from behind, Petrograd, 1917
5|Lone sentry outside an empty palace gate in falling snow, Petrograd, 1917
6|Director with a megaphone on a tower above thousands of costumed performers in a palace square, Petrograd, 1920
6|Orchestra and searchlights in a palace square during a huge night spectacle, Petrograd, 1920
6|Hand with a fine brush retouching an old photograph under a lamp, close-up, 1920s
6|1920s cinema audience watching a black and white film of a charging crowd, seen from behind
6|Long table with empty chairs and burnt-down candles in a grand palace room, dawn light, 1917'''
L=[]
for v,t in P.items():
    n={}
    for l in t.split('\n'):
        s,p=l.split('|',1); n[s]=n.get(s,0)+1; L.append([f'{v}_{s}_{n[s]}',p+'.'+S])
json.dump(L,open('/home/claude/media/q1/flow_long.json','w'),ensure_ascii=False); print(len(L),{v:sum(x[0].startswith(v) for x in L) for v in P})
