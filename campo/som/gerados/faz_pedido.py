import json
base='Ultra realistic close field recording, dry, no music, no voice, no ambience. '
P=[('turbo-alivio',1.5,5,'Turbocharger blow-off valve release on a small turbo petrol car, short sharp air whoosh with flutter, heard from outside'),
('boxer-lenta',6,3,'Air-cooled flat-four Volkswagen Beetle engine idling, uneven clattery exhaust note, metallic fan whirr, heard two metres behind the car',True),
('boxer-acelera',5,3,'Air-cooled flat-four Volkswagen Beetle engine revving up from idle to high rpm and falling back, raspy exhaust, parked car'),
('cambio-engata',.8,5,'Manual gearbox lever sliding into gear inside an old small car, soft mechanical clunk, muffled cabin'),
('ambulancia',8,3,'Ambulance electronic siren, slow wail rising and falling, recorded on a city street from ten metres, slight street reflection',True),
('radio-chiado',2.5,4,'Police two-way radio squelch: click, burst of static, short beep and click off. No words'),
('parachoque-raspa',3,3,'Plastic car bumper dragging and scraping on asphalt, hollow rattling plastic, no metal'),
('semaforo-pedestre',3,3,'Audible pedestrian crossing signal for the blind, small street speaker, regular short electronic ticking tones, outdoors'),
('pistola-ferrolho',1,5,'Semi-automatic pistol slide being racked by hand, heavy steel, crisp two-part metallic action, close microphone'),
('pistola-pente',1,5,'Loaded pistol magazine being pushed into the grip and locking with a solid steel and polymer click, close microphone'),
('calibre12-bombeia',1.2,5,'Pump-action shotgun being pumped once, back and forward, heavy metal and polymer clack, close microphone'),
('corpo-cai',1.5,5,'Human body collapsing onto asphalt, clothes and limbs, dull heavy thud, no voice'),
('bala-passa',.8,5,'Supersonic rifle bullet cracking past the listener, very short sharp snap with a tiny air tail, no gunshot'),
('correia-chia',5,3,'Slipping worn serpentine belt squealing on a small car engine at idle, high rubbery chirping squeal that follows the pulley rotation, bonnet open',True),
('pneu-estoura',2,4,'Car tyre bursting from heat, single violent deep bang followed by a short rush of air and falling rubber, outdoors, five metres away'),
('pneu-murcho',5,3,'Car driving slowly on a completely flat tyre, rubber flapping and slapping on asphalt with every wheel turn, heard from outside',True),
('para-brisa-trinca',1.5,4,'Laminated car windshield being hit and cracking without falling apart, dull thump with sharp spreading cracks, no falling shards'),
('escape-estouro',1,4,'Old car exhaust backfire, two quick hollow pops from a rusty muffler, heard three metres behind the car')]
L=[dict(id=p[0],segundos=p[1],versoes=p[2],texto=base+p[3],laco=len(p)>4) for p in P];s=sum(a['segundos']*a['versoes'] for a in L)
json.dump(dict(modelo='eleven_text_to_sound_v2',teto_creditos=10000,piso_do_saldo=6200,pior_caso_creditos=round(s*40),segundos=round(s,1),formato='mp3_44100_192',itens=L),open('campo/som/gerados/PEDIDO-EFEITOS.json','w'),ensure_ascii=False,indent=1);print(len(L),'efeitos',sum(a['versoes'] for a in L),'arquivos',s,'s, pior caso',s*40)
