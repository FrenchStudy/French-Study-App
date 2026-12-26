// Tâche 2 picture scenes (Speaking → Questions, past-exam role-plays).
// One illustrated scene per exam theme of js/exam-themes.js (logement, hotel, loisirs, transports,
// evenements, emploi, canada), with numbered pins on the picture and the words of the theme.
// Moved here from the standalone page « Imagier TCF Canada · Tâche 2 » (5 Dec 2026).
// Word: [French, English, gender m|f|pl|adj|v|adv, tags, example question, pin x, pin y] (x, y in an 800×480 picture; null = no pin)
(function () {
const T=[
{id:'logement',n:'Logement / Maison',en:'Housing',ad:'<b>Annonce type :</b> « Appartement à louer — 2 pièces de 58 m², 8e étage avec ascenseur, chauffage et eau chaude collectifs. Dépôt de garantie 1 450 €. Loyer 1 630 €. »',
svg:`<rect width="800" height="480" class="sky"/>
<polygon class="beam" points="100,88 122,58 218,192 176,232"/>
<g stroke="#f5c344" stroke-width="4" stroke-linecap="round"><path d="M90 26V14M90 126V114M46 70H34M146 70H134M59 39l-8-8M121 101l8 8M59 101l-8 8M121 39l8-8"/></g>
<circle cx="90" cy="70" r="30" class="sun"/>
<rect y="380" width="800" height="100" class="grass"/>
<rect x="150" y="380" width="330" height="72" class="soil o"/>
<rect x="40" y="300" width="110" height="80" class="wall2 o"/><rect x="35" y="292" width="120" height="10" class="roof o"/>
<rect x="56" y="318" width="78" height="62" class="soft o"/><path class="o none" d="M56 333H134M56 348H134M56 363H134"/>
<rect x="150" y="170" width="330" height="210" class="wall o"/>
<polygon points="130,172 315,62 500,172" class="roof o"/>
<circle cx="315" cy="134" r="14" class="sky o"/><rect x="356" y="148" width="28" height="20" class="wood o"/><rect x="262" y="152" width="22" height="16" class="wood o"/>
<path class="o none" d="M150 275H480M330 170V380"/>
<rect x="176" y="190" width="40" height="40" class="sky o"/><path class="o none" d="M196 190V230M176 210H216"/>
<rect x="165" y="232" width="10" height="38" class="wood o"/><rect x="170" y="250" width="95" height="20" rx="4" class="soft o"/><rect x="179" y="243" width="24" height="9" rx="3" class="wt o"/>
<rect x="278" y="192" width="40" height="83" class="wood o"/><path class="o none" d="M298 192V275"/><circle cx="293" cy="232" r="2" class="dark"/><circle cx="303" cy="232" r="2" class="dark"/>
<rect x="338" y="225" width="20" height="40" rx="2" class="wt o"/><path class="o none" d="M343 225V265M348 225V265M353 225V265"/>
<rect x="364" y="248" width="80" height="24" rx="10" class="wt o"/><path class="o none" d="M372 248V236H382"/>
<ellipse cx="458" cy="204" rx="12" ry="16" class="sky o"/><rect x="446" y="226" width="26" height="8" class="wt o"/>
<rect x="200" y="288" width="44" height="32" class="sky o"/><path class="o none" d="M222 288V320"/>
<rect x="163" y="326" width="96" height="18" rx="6" class="blue o"/><rect x="163" y="342" width="96" height="24" rx="6" class="blue o"/><path class="o none" d="M170 366V378M252 366V378"/>
<rect x="272" y="303" width="52" height="77" class="wall2 o"/><rect x="284" y="335" width="28" height="45" class="dark o"/>
<path d="M298 378c-10-8-4-18 0-25 4 7 10 17 0 25z" class="red"/>
<rect x="340" y="286" width="72" height="22" class="wall2 o"/><rect x="340" y="345" width="98" height="35" class="wood o"/>
<rect x="352" y="352" width="30" height="24" class="metal o"/><rect x="358" y="358" width="18" height="11" class="dark"/>
<rect x="446" y="294" width="28" height="86" rx="3" class="metal o"/><path class="o none" d="M446 326H474M468 304V316M468 336V350"/>
<rect x="190" y="390" width="32" height="54" rx="3" class="metal o"/><rect x="199" y="420" width="14" height="10" class="red"/><path class="o none" d="M222 400H250"/>
<rect x="396" y="406" width="58" height="38" class="wood o"/><g class="dark"><circle cx="410" cy="418" r="5"/><circle cx="425" cy="418" r="5"/><circle cx="440" cy="418" r="5"/><circle cx="410" cy="433" r="5"/><circle cx="425" cy="433" r="5"/><circle cx="440" cy="433" r="5"/></g>
<rect x="518" y="300" width="10" height="80" class="wood o"/><circle cx="523" cy="284" r="34" class="grass2 o"/>
<path class="o none" d="M488 362H572M488 372H572M494 356V380M510 356V380M526 356V380M542 356V380M558 356V380"/>
<rect x="585" y="95" width="165" height="285" class="wall2 o"/><rect x="579" y="86" width="177" height="12" class="roof o"/>
<g class="sky o"><rect x="598" y="112" width="34" height="30"/><rect x="700" y="112" width="34" height="30"/><rect x="598" y="162" width="34" height="30"/><rect x="700" y="162" width="34" height="30"/><rect x="598" y="212" width="34" height="30"/><rect x="700" y="212" width="34" height="30"/><rect x="598" y="262" width="34" height="30"/><rect x="700" y="262" width="34" height="30"/></g>
<rect x="652" y="98" width="30" height="282" class="soft o"/><path class="o none" d="M667 98V200"/><rect x="655" y="200" width="24" height="34" rx="2" class="blue o"/>
<rect x="750" y="272" width="24" height="6" class="wall o"/><path class="o none" d="M752 272V256M760 272V256M768 272V256M750 256H774"/>
<rect x="598" y="318" width="34" height="62" class="wood o"/>
<rect x="700" y="318" width="34" height="30" class="sky o"/><circle cx="717" cy="334" r="7" class="skin"/><rect x="709" y="341" width="16" height="7" class="blue"/>
<rect x="582" y="392" width="208" height="80" rx="8" class="wall o"/>
<text x="594" y="412" class="st" fill="#e5484d" style="fill:#e5484d">À LOUER · 2 pièces · 58 m²</text>
<text x="594" y="438" class="st">Loyer 1 630 €/mois</text>
<text x="594" y="462" class="st">Dépôt de garantie 1 450 €</text>`,
w:[
["la chambre","bedroom","f","rooms","Quelle est l'exposition des chambres ?",250,200],
["la salle de bains","bathroom","f","rooms","Y a-t-il une salle de bains avec W.-C. ?",410,195],
["le salon / la salle de séjour","living room","m","rooms","J'aime recevoir, le séjour fait combien de mètres carrés ?",172,302],
["la cuisine équipée","fitted kitchen","f","rooms appliances","Est-ce que la cuisine est équipée ?",395,325],
["le grenier","attic","m","rooms","Y a-t-il un grenier ou une cave ?",372,128],
["la cave / le sous-sol","cellar / basement","f","rooms","La cave est-elle comprise dans le loyer ?",470,400],
["ensoleillé / ensoleillée","sunny","adj","sunlight","Est-ce que le salon est ensoleillé l'après-midi ?",90,70],
["lumineux / lumineuse","bright, full of light","adj","sunlight","Est-ce que toutes les pièces sont lumineuses ?",156,140],
["l'exposition (plein sud)","orientation (south-facing)","f","sunlight","L'appartement est exposé plein sud ?",null],
["donner sur (la rue / la cour)","to look onto (street / courtyard)","v","sunlight outdoor","Il donne sur la rue ou sur une cour intérieure ?",null],
["le lit","bed","m","furniture","Le lit est-il fourni avec l'appartement ?",218,262],
["l'armoire","wardrobe","f","furniture","Il y a des placards ou une armoire ?",298,212],
["le canapé","sofa","m","furniture","Le canapé est en cuir ou en tissu ?",212,350],
["meublé / non meublé","furnished / unfurnished","adj","furniture contract","C'est meublé ou non meublé ?",null],
["la cheminée","fireplace","f","heating","Est-ce que la cheminée fonctionne ?",298,318],
["le chauffage central","central heating","m","heating","Y a-t-il le chauffage central et l'eau chaude ?",206,410],
["le radiateur","radiator","m","heating","Comment l'appartement est-il chauffé ?",348,245],
["l'eau chaude","hot water","f","heating","L'eau chaude est collective ou individuelle ?",null],
["le réfrigérateur / le frigo","fridge","m","appliances","Le réfrigérateur et le four sont-ils inclus ?",460,342],
["le four","oven","m","appliances","Il y a aussi un four à micro-ondes ?",367,364],
["le lave-linge","washing machine","m","appliances","Y a-t-il un lave-linge dans l'appartement ?",null],
["le jardin","garden","m","outdoor","Le jardin fait combien de mètres carrés ?",523,284],
["le garage","garage","m","outdoor","Y a-t-il un garage ou une place de parking ?",95,334],
["le balcon","balcony","m","outdoor building","Est-ce que le balcon donne sur la rue ?",774,244],
["l'ascenseur","elevator","m","building","C'est au 8e étage : il y a un ascenseur ?",667,217],
["l'étage","floor, storey","m","building","À quel étage se trouve l'appartement ?",615,177],
["l'immeuble","apartment building","m","building","De quand date l'immeuble ?",null],
["le gardien / la gardienne","building caretaker","m","building","Y a-t-il un gardien dans l'immeuble ?",717,312],
["le loyer","rent","m","pricing","Quel est le loyer, charges comprises ?",772,434],
["la caution / le dépôt de garantie","security deposit","f","pricing contract","Dois-je payer une caution ? Quel est le montant ?",772,458],
["les charges (comprises)","building fees / utilities (included)","pl","pricing","Le prix comprend-il le montant des charges ?",null],
["le locataire / le propriétaire","tenant / landlord","m","contract","Quels documents le propriétaire demande-t-il ?",null],
["le garant","guarantor","m","contract","Faut-il des garants pour louer ?",null],
["les mètres carrés (m²)","square metres","pl","rooms","L'appartement fait combien de mètres carrés ?",null]
]},

{id:'hotel',n:'Hôtel & Vacances',en:'Hotel & holidays',ad:'<b>Annonce type :</b> « Thalasso en Tunisie — Hôtel 5 étoiles, 8 jours/7 nuits avec petit-déjeuner. Demi-pension offerte. 980 €. »',
svg:`<rect width="800" height="480" class="sky"/>
<circle cx="520" cy="72" r="28" class="sun"/>
<polygon points="420,332 520,172 585,262 660,190 790,332" class="soft o"/><polygon points="500,204 520,172 540,204 528,198 520,208 510,198" class="wt"/><polygon points="645,214 660,190 676,214 664,208 660,216 654,208" class="wt"/>
<path class="o none" d="M470 300L560 220"/><rect x="510" y="250" width="12" height="10" class="red o"/>
<rect x="420" y="330" width="380" height="54" class="water"/><path d="M440 350q10-6 20 0t20 0M600 362q10-6 20 0t20 0M700 345q10-6 20 0t20 0" class="none" stroke="#fff" stroke-width="2"/>
<path d="M700 330l14-24v24z" class="wt o"/><path class="o none" d="M690 330h40l-6 8h-28z"/>
<rect x="420" y="380" width="380" height="100" class="sand"/>
<rect y="400" width="420" height="80" class="pave"/>
<rect x="40" y="92" width="380" height="308" class="wall o"/><rect x="30" y="84" width="400" height="12" class="blue o"/>
<rect x="160" y="40" width="160" height="34" rx="5" class="blue o"/><text x="240" y="63" text-anchor="middle" class="stw">HÔTEL ★★★</text><path class="o none" d="M200 74V84M280 74V84"/>
<path class="o none" d="M40 230H420M40 310H420M230 96V230"/>
<rect x="55" y="112" width="60" height="50" class="sky o"/><rect x="56" y="140" width="58" height="21" class="water"/><path class="o none" d="M55 162H115"/>
<rect x="150" y="104" width="62" height="18" rx="3" class="wall2 o"/><path class="o none" d="M156 116H206"/>
<rect x="140" y="135" width="46" height="30" rx="2" class="dark o"/>
<rect x="60" y="196" width="150" height="26" rx="5" class="soft o"/><rect x="60" y="182" width="10" height="40" class="wood o"/><rect x="76" y="190" width="28" height="9" rx="3" class="wt o"/><rect x="110" y="190" width="28" height="9" rx="3" class="wt o"/>
<rect x="250" y="112" width="50" height="50" class="sky o"/><path class="o none" d="M275 112V162"/>
<rect x="250" y="198" width="90" height="24" rx="5" class="soft o"/><rect x="250" y="184" width="9" height="38" class="wood o"/>
<rect x="360" y="182" width="50" height="40" class="none o"/><path class="o none" d="M368 182V222M376 182V222M384 182V222M392 182V222M400 182V222M360 196H410"/>
<ellipse cx="120" cy="292" rx="46" ry="8" class="wood o"/><path class="o none" d="M120 300V310"/>
<rect x="104" y="275" width="12" height="12" rx="2" class="wt o"/><path d="M126 286q8-14 18 0z" class="sun o"/>
<ellipse cx="300" cy="292" rx="46" ry="8" class="wood o"/><path class="o none" d="M300 300V310"/><circle cx="285" cy="282" r="7" class="wt o"/><circle cx="312" cy="282" r="7" class="wt o"/>
<rect x="60" y="322" width="60" height="30" class="wood o"/><g class="sun"><circle cx="72" cy="334" r="3"/><circle cx="86" cy="334" r="3"/><circle cx="100" cy="334" r="3"/><circle cx="72" cy="344" r="3"/></g>
<circle cx="180" cy="333" r="10" class="skin"/><rect x="168" y="343" width="24" height="12" class="blue"/>
<rect x="110" y="355" width="140" height="45" class="wood o"/><path d="M224 355a8 8 0 0 1 16 0z" class="sun o"/>
<rect x="270" y="365" width="36" height="35" rx="4" class="red o"/><path class="o none" d="M280 365v-8h16v8"/><rect x="312" y="378" width="22" height="22" rx="3" class="blue o"/>
<rect x="346" y="330" width="52" height="70" class="sky o"/><path class="o none" d="M372 330V400"/>
<ellipse cx="520" cy="432" rx="72" ry="22" class="water o"/><path class="o none" d="M580 420v-14M590 422v-14M580 412h10"/>
<path class="o none" d="M612 432l40-14M622 432v-8M646 432v-14"/><path d="M630 380q20-24 44 0z" class="red o"/><path class="o none" d="M652 380V430"/>
<path class="o none" d="M760 470V392"/><path d="M760 392q-30-4-40 14q20-10 40-14q-10-20-36-22q24 0 36 22q8-24 34-24q-26 8-34 24q30 2 36 22q-18-18-36-22z" class="grass2 o"/>
<rect x="582" y="24" width="206" height="106" rx="8" class="wall o"/><path class="o none" d="M582 58H788" stroke-dasharray="5 5"/>
<text x="596" y="47" class="st">RÉSERVATION</text><text x="596" y="78" class="st">7 nuitées · chambre double</text><text x="596" y="99" class="st">Demi-pension offerte</text><text x="596" y="120" class="st">Total : 980 € / pers.</text>`,
w:[
["l'hôtel (trois étoiles)","hotel (three-star)","m","services","Quelle est l'adresse exacte de l'hôtel ?",336,57],
["la réception","reception desk","f","services","La réception est ouverte 24 heures sur 24 ?",150,378],
["la clé","key","f","services","Comment est-ce que je récupère la clé ?",90,326],
["les bagages / la valise","luggage / suitcase","pl","services","Peut-on laisser nos bagages après le départ ?",290,382],
["la chambre double","double room","f","room","Avez-vous une chambre double de libre ?",135,210],
["la chambre individuelle","single room","f","room","Je voudrais une chambre individuelle : j'ai le sommeil léger.",296,210],
["le lit bébé","cot, crib","m","room","Dans la chambre, est-ce qu'il y a un lit pour bébé ?",385,170],
["la climatisation","air conditioning","f","comfort","Il y a la climatisation dans la chambre ?",181,113],
["la télévision (le téléviseur)","television","f","comfort","Y a-t-il la télévision et le câble ?",163,150],
["le wifi (Internet sans fil)","Wi-Fi","m","comfort","Le wifi est-il gratuit dans les chambres ?",null],
["la vue sur la mer","sea view","f","room outdoor","La chambre a-t-elle une vue sur la mer ?",85,137],
["ensoleillé / ensoleillée","sunny","adj","room","Est-ce que la chambre est ensoleillée ?",null],
["le petit-déjeuner","breakfast","m","meals","Le petit-déjeuner est compris dans le prix ?",120,268],
["le restaurant (de l'hôtel)","hotel restaurant","m","meals","Y a-t-il des fruits de mer au restaurant ?",300,262],
["la demi-pension","half board","f","meals pricing","Qu'est-ce que la demi-pension comprend ?",770,95],
["la pension complète","full board","f","meals pricing","La pension complète comprend les trois repas ?",null],
["la piscine","swimming pool","f","outdoor","Y a-t-il une piscine dans l'hôtel ?",500,432],
["la plage","beach","f","outdoor","L'hôtel est-il loin de la plage ?",715,440],
["le transat","deckchair, sun lounger","m","outdoor","Les transats sont-ils gratuits ?",632,420],
["le forfait ski","ski package","m","outdoor pricing","Le forfait comprend une journée de ski ?",520,192],
["la réservation","booking","f","booking","Dois-je faire une réservation à l'avance ?",770,44],
["réserver","to book","v","booking","Je voudrais réserver une chambre pour cinq nuits.",null],
["la nuitée","night (of a stay)","f","booking pricing","Quel est le prix par nuitée ?",770,70],
["l'arrivée / le départ","check-in / check-out","f","booking","À quelle heure faut-il libérer la chambre le jour du départ ?",null],
["la formule tout compris","all-inclusive package","f","pricing","Que comprend la formule tout compris ?",null],
["la réduction","discount","f","pricing","Pouvez-vous me faire une réduction pour une semaine ?",null],
["la caution","deposit","f","pricing booking","Dois-je payer une caution ? Comment payer ?",null],
["la thalasso (thalassothérapie)","seawater spa therapy","f","services","La cure comprend combien de soins par jour ?",null]
]},

{id:'loisirs',n:'Cours & Loisirs',en:'Classes & leisure',ad:'<b>Annonce type :</b> « Soirée cours de cuisine animée par notre chef — nombre de places limité à 12 personnes — dégustation et vins. »',
svg:`<rect width="800" height="480" class="sky"/>
<rect y="400" width="800" height="80" class="grass"/>
<rect x="40" y="100" width="520" height="300" class="wall o"/><polygon points="20,102 300,40 580,102" class="roof o"/>
<rect x="215" y="62" width="170" height="26" rx="4" class="wt o"/><text x="300" y="80" text-anchor="middle" class="st" style="fill:#1d2340">Centre de loisirs</text>
<path class="o none" d="M40 250H560M300 100V400"/>
<rect x="62" y="118" width="150" height="78" class="wt o"/><text x="76" y="150" style="font:22px 'DM Serif Display',serif;fill:#2342b8">Bonjour !</text><text x="76" y="178" style="font:12px 'Atkinson Hyperlegible',sans-serif;fill:#1d2340">je suis, tu es, il est…</text>
<circle cx="245" cy="146" r="12" class="skin o"/><rect x="233" y="160" width="24" height="44" rx="9" class="red o"/><path class="o none" d="M234 176L212 160M240 204V240M250 204V240"/>
<rect x="66" y="222" width="64" height="8" class="wood o"/><rect x="146" y="222" width="64" height="8" class="wood o"/>
<circle cx="98" cy="200" r="9" class="skin o"/><rect x="88" y="210" width="20" height="12" rx="4" class="blue"/><circle cx="178" cy="200" r="9" class="skin o"/><rect x="168" y="210" width="20" height="12" rx="4" class="grass2"/>
<rect x="326" y="118" width="62" height="52" class="sky o"/><path class="o none" d="M357 118V170"/>
<circle cx="520" cy="128" r="17" class="wt o"/><path class="o none" d="M520 128V118M520 128L528 133"/>
<rect x="336" y="232" width="96" height="8" rx="3" class="grass2 o"/><rect x="450" y="232" width="96" height="8" rx="3" class="blue o"/>
<path d="M356 232L384 196L412 232" class="none" stroke="var(--line)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="374" cy="214" r="8" class="skin o"/>
<rect x="60" y="345" width="220" height="55" class="wood o"/><rect x="78" y="338" width="64" height="8" class="metal o"/>
<rect x="88" y="314" width="44" height="26" rx="3" class="metal o"/><path class="o none" d="M80 318H88M132 318H140"/><path d="M100 306q-6-8 0-16M112 306q-6-8 0-16M124 306q-6-8 0-16" class="none" stroke="var(--mute)" stroke-width="2"/>
<path class="o none" d="M60 270H130M70 270v22M90 270v26M110 270v20"/><circle cx="70" cy="294" r="4" class="metal o"/><ellipse cx="90" cy="298" rx="5" ry="3" class="metal o"/>
<circle cx="200" cy="300" r="12" class="skin o"/><rect x="189" y="272" width="22" height="16" class="wt o"/><ellipse cx="200" cy="272" rx="14" ry="8" class="wt o"/><rect x="186" y="313" width="28" height="32" rx="8" class="wt o"/>
<rect x="234" y="264" width="52" height="40" class="wt o"/><path class="o none" d="M242 276h36M242 286h30M242 296h24"/>
<rect x="330" y="296" width="124" height="104" class="dark o"/><rect x="338" y="342" width="108" height="14" class="wt o"/><path class="o none" d="M350 342v14M362 342v14M374 342v14M386 342v14M398 342v14M410 342v14M422 342v14M434 342v14"/><rect x="358" y="378" width="66" height="8" class="wood o"/>
<path class="o none" d="M500 278V320"/><rect x="495" y="270" width="10" height="44" class="wood o"/><ellipse cx="500" cy="338" rx="20" ry="26" class="wood o"/><circle cx="500" cy="334" r="6" class="dark"/>
<text x="460" y="290" style="font:24px serif;fill:#2342b8">♪ ♫</text>
<rect x="590" y="374" width="200" height="30" class="soil o"/><g class="grass2 o"><circle cx="610" cy="366" r="9"/><circle cx="650" cy="362" r="11"/><circle cx="760" cy="364" r="10"/></g>
<path d="M606 346h34v24h-34z" class="blue o"/><path class="o none" d="M640 352l16-10M610 346q12-14 26 0"/>
<path class="o none" d="M700 392V310M688 310h24M690 310v8M700 310v8M710 310v8"/>
<path class="o none" d="M730 392V320"/><path d="M722 320h16l-8-18z" class="metal o"/>
<rect x="636" y="138" width="148" height="114" class="wood o"/><rect x="646" y="148" width="128" height="94" class="wt o"/>
<text x="656" y="170" class="st" style="fill:#d93a40">Inscriptions</text><text x="656" y="188" class="st" style="fill:#1d2340">ouvertes !</text>
<rect x="728" y="196" width="34" height="40" class="sky o"/><path class="o none" d="M734 206h22M734 214h22M734 222h16"/>
<rect x="656" y="252" width="8" height="122" class="wood o"/><rect x="756" y="252" width="8" height="122" class="wood o"/>`,
w:[
["le cours (particulier / collectif)","class (private / group)","m","classes","Vous proposez des cours individuels ou collectifs ?",null],
["le cours de langue","language class","m","classes","Quelles langues enseignez-vous ?",198,130],
["le professeur / la professeure","teacher","m","people","Quelles sont les qualifications du professeur ?",258,182],
["le tableau","board","m","equipment","Le professeur écrit les nouveaux mots au tableau ?",200,184],
["le niveau (débutant / confirmé)","level (beginner / advanced)","m","classes","Je suis débutant, puis-je m'inscrire au cours ?",null],
["le cours de yoga","yoga class","m","classes","Le cours de yoga comprend combien de leçons ?",384,180],
["le tapis (de yoga)","(yoga) mat","m","equipment","Doit-on apporter son tapis ?",498,236],
["l'horaire","timetable, hours","m","schedule","Quels sont vos horaires d'ouverture ? Vous êtes ouverts le week-end ?",520,128],
["la séance","session","f","schedule","Ça dure combien de temps à chaque fois ?",null],
["le chef / le moniteur","chef / instructor","m","people","Combien d'années d'expérience le moniteur a-t-il ?",200,330],
["la recette","recipe","f","equipment","Combien de recettes préparez-vous pour chaque participant ?",260,282],
["les ustensiles de cuisine","cooking utensils","pl","equipment","Doit-on apporter des ustensiles de cuisine ?",112,280],
["la casserole","saucepan","f","equipment","Peut-on emporter les plats cuisinés après le cours ?",110,326],
["la dégustation","tasting","f","classes","Y a-t-il une dégustation à la fin du cours ?",null],
["le piano","piano","m","equipment","Combien de cours par semaine vous conseillez de prendre ?",392,318],
["la guitare","guitar","f","equipment","Faut-il apporter son propre instrument ?",500,346],
["la répétition","rehearsal","f","schedule","Faut-il faire des répétitions avant le spectacle ?",null],
["l'atelier (de jardinage)","(gardening) workshop","m","classes","Le cours a lieu à l'intérieur ou à l'extérieur ?",null],
["l'arrosoir","watering can","m","equipment","Comment arroser sans perdre d'eau ?",623,358],
["les outils de jardinage","gardening tools","pl","equipment","Doit-on apporter des outils pour le cours ?",716,326],
["l'inscription","registration","f","registration","Comment est-ce que je m'inscris ?",764,160],
["le formulaire d'inscription","registration form","m","registration","Faut-il remplir un formulaire d'inscription ?",null],
["la brochure / le dépliant","brochure / leaflet","f","registration","Est-ce que vous avez une brochure ? Un dépliant ?",745,216],
["l'abonnement","membership, subscription","m","pricing","Puis-je prendre un abonnement pour un mois ou pour un an ?",null],
["les frais d'inscription","registration fee","pl","pricing","Y a-t-il des frais d'inscription ?",null],
["payer en plusieurs fois","to pay in instalments","v","pricing","Est-ce que je peux payer en plusieurs fois ?",null],
["rattraper un cours","to make up a missed class","v","schedule","Si je rate quelques leçons, puis-je les rattraper ?",null],
["le certificat / le diplôme","certificate / diploma","m","registration","Est-ce que vous délivrez un certificat ?",null],
["se faire rembourser","to get a refund","v","pricing","Si je ne suis pas satisfait, est-il possible de se faire rembourser ?",null],
["la salle de sport","gym","f","sport","La salle de sport est-elle ouverte le week-end ?",null],
["l'entraîneur / l'entraîneuse","coach, trainer","m","sport people","Est-ce que l'entraîneur est diplômé ?",null],
["le vestiaire","changing room","m","sport","Y a-t-il des vestiaires et des douches ?",null],
["la piscine municipale","public swimming pool","f","sport","Combien coûte l'entrée à la piscine municipale ?",null],
["les cours de natation","swimming lessons","pl","sport classes","Proposez-vous des cours de natation pour adultes ?",null],
["l'exposition","exhibition","f","culture","Quelles expositions y a-t-il en ce moment au musée ?",null],
["la visite guidée","guided tour","f","culture","Y a-t-il des visites guidées en français ?",null],
["le spectacle","show","m","culture","C'est quel genre de spectacle ?",null],
["la séance de cinéma","film showing","f","culture schedule","À quelle heure est la dernière séance ?",null],
["la billetterie","box office","f","culture","Peut-on acheter les billets à la billetterie ?",null],
["la carte d'abonné","library card","f","culture registration","Que faut-il pour avoir une carte d'abonné ?",null],
["emprunter un livre","to borrow a book","v","culture","Combien de livres peut-on emprunter, et pour combien de temps ?",null],
["le tarif réduit","reduced price","m","pricing","Y a-t-il un tarif réduit pour les étudiants ou les familles ?",null]
]},

{id:'transports',n:'Transports & Ville',en:'Transport & town',ad:'<b>Annonce type :</b> « Location de voiture — Vous voulez voyager à l’étranger ? Vous n’avez pas de voiture ? » · « Location de vélo — 1 vélo : 50 €/semaine. »',
svg:`<rect width="800" height="480" class="sky"/>
<rect x="30" y="110" width="160" height="180" class="wall o"/><rect x="30" y="200" width="160" height="20" class="red o"/><path d="M50 200v20M70 200v20M90 200v20M110 200v20M130 200v20M150 200v20M170 200v20" stroke="#fff" stroke-width="6"/>
<text x="110" y="190" text-anchor="middle" class="st">BOULANGERIE</text><path d="M60 150l60-14" stroke="#c4834f" stroke-width="10" stroke-linecap="round"/><path d="M78 146l4-6M94 142l4-6M110 138l4-6" stroke="#8a5a2f" stroke-width="2"/>
<rect x="48" y="230" width="72" height="50" class="sky o"/><rect x="136" y="230" width="40" height="60" class="wood o"/>
<rect x="190" y="130" width="140" height="160" class="wall2 o"/><rect x="250" y="146" width="20" height="50" class="green"/><rect x="235" y="161" width="50" height="20" class="green"/>
<text x="260" y="218" text-anchor="middle" class="st">PHARMACIE</text><rect x="205" y="228" width="110" height="62" class="sky o"/>
<rect x="330" y="90" width="200" height="200" class="wall o"/><rect x="330" y="164" width="200" height="26" class="blue o"/><text x="430" y="182" text-anchor="middle" class="stw">SUPERMARCHÉ</text>
<rect x="345" y="200" width="170" height="60" class="sky o"/><g class="sky o"><rect x="350" y="104" width="40" height="40"/><rect x="410" y="104" width="40" height="40"/><rect x="470" y="104" width="40" height="40"/></g>
<rect x="530" y="60" width="100" height="230" class="wall2 o"/><g class="sky o"><rect x="545" y="76" width="28" height="28"/><rect x="587" y="76" width="28" height="28"/><rect x="545" y="122" width="28" height="28"/><rect x="587" y="122" width="28" height="28"/><rect x="545" y="168" width="28" height="28"/><rect x="587" y="168" width="28" height="28"/></g>
<rect x="630" y="200" width="170" height="90" class="grass"/>
<rect x="666" y="180" width="8" height="40" class="wood o"/><circle cx="670" cy="168" r="30" class="grass2 o"/><rect x="746" y="174" width="8" height="46" class="wood o"/><circle cx="750" cy="156" r="36" class="grass2 o"/>
<path class="o none" d="M690 262h50M694 262v12M736 262v12M690 252h50"/>
<rect y="290" width="800" height="45" class="pave"/><path class="o none" d="M0 290H800M0 335H800"/>
<rect y="335" width="800" height="100" class="road"/><path d="M0 385H800" stroke="#fff" stroke-width="3" stroke-dasharray="22 16"/>
<g class="wt"><rect x="426" y="340" width="50" height="8"/><rect x="426" y="356" width="50" height="8"/><rect x="426" y="372" width="50" height="8"/><rect x="426" y="388" width="50" height="8"/><rect x="426" y="404" width="50" height="8"/><rect x="426" y="420" width="50" height="8"/></g>
<rect y="435" width="800" height="45" class="pave"/><path class="o none" d="M0 435H800"/>
<rect x="110" y="338" width="214" height="54" rx="9" class="blue o"/><g class="sky o"><rect x="124" y="346" width="34" height="20"/><rect x="166" y="346" width="34" height="20"/><rect x="208" y="346" width="34" height="20"/><rect x="250" y="346" width="34" height="20"/></g>
<rect x="294" y="346" width="22" height="34" class="sky o"/><circle cx="150" cy="392" r="12" class="dark o"/><circle cx="286" cy="392" r="12" class="dark o"/>
<path class="o none" d="M365 248V300"/><circle cx="365" cy="236" r="14" class="wt o"/><text x="365" y="240" text-anchor="middle" style="font:700 9px sans-serif;fill:#1d2340">BUS</text><rect x="340" y="304" width="50" height="7" class="wood o"/>
<path class="o none" d="M412 262V300"/><rect x="402" y="214" width="20" height="50" rx="5" class="dark o"/><circle cx="412" cy="225" r="5" class="red"/><circle cx="412" cy="239" r="5" fill="#f5c344"/><circle cx="412" cy="253" r="5" class="green"/>
<path class="o none" d="M600 222V292"/><rect x="584" y="190" width="32" height="32" rx="5" class="wt o"/><text x="600" y="214" text-anchor="middle" style="font:24px 'DM Serif Display',serif;fill:#2342b8">M</text>
<rect x="540" y="296" width="46" height="34" class="dark o"/><path d="M546 304h34M552 312h28M558 320h22" stroke="#9aa3c7" stroke-width="2"/>
<g transform="translate(652 322)" class="o none"><circle r="11"/><circle cx="32" r="11"/><path d="M0 0l12-18h16l4 18M12-18L18 0h14M10-22h8M28-18l-2-6h6"/></g><g transform="translate(712 322)" class="o none"><circle r="11"/><circle cx="32" r="11"/><path d="M0 0l12-18h16l4 18M12-18L18 0h14M10-22h8M28-18l-2-6h6"/></g><path d="M754 312a6 6 0 0 1 12 0v6h-12z" class="none" stroke="#e5484d" stroke-width="3"/><rect x="752" y="316" width="16" height="10" rx="2" class="red"/>
<rect x="520" y="400" width="130" height="26" rx="8" class="red o"/><path d="M544 400l16-16h54l18 16z" class="sky o"/><circle cx="550" cy="428" r="10" class="dark o"/><circle cx="622" cy="428" r="10" class="dark o"/><text x="585" y="418" text-anchor="middle" style="font:700 9px sans-serif;fill:#fff">LOCATION</text>
<path class="o none" d="M60 466V478"/><rect x="45" y="440" width="30" height="28" rx="4" class="blue o"/><text x="60" y="460" text-anchor="middle" class="stw">P</text>`,
w:[
["la station de métro","metro station","f","public-transport","Quelles sont les stations de métro à proximité ?",628,200],
["la ligne (de métro / de bus)","(metro / bus) line","f","public-transport","Quelle ligne faut-il prendre ? C'est direct ?",null],
["l'arrêt de bus","bus stop","m","public-transport","Y a-t-il un arrêt de bus près de votre quartier ?",365,210],
["le bus / l'autobus","bus","m","vehicles public-transport","Il n'y a pas de bus direct ?",220,372],
["le ticket / le titre de transport","ticket","m","public-transport","Où peut-on acheter un ticket de métro ?",null],
["bien desservi / bien desservie","well served by public transport","adj","public-transport directions","Est-ce que le quartier est bien desservi ?",null],
["le vélo","bike","m","vehicles rental","Quels types de vélos louez-vous ?",682,300],
["l'antivol","bike lock","m","rental","Y a-t-il un antivol pour chaque vélo ?",760,298],
["le casque","helmet","m","rental","Le casque est-il compris dans la location ?",null],
["la voiture de location","rental car","f","vehicles rental","Quels modèles de voitures avez-vous à louer ?",585,394],
["le siège auto (bébé)","child car seat","m","rental","Peut-on avoir un siège auto pour bébé ?",null],
["le GPS","GPS, sat nav","m","rental","La voiture possède-t-elle un GPS à jour ?",null],
["l'assurance","insurance","f","rental","Si on a un accident, la voiture est-elle assurée ?",null],
["le parking / le stationnement","car park / parking","m","street","Y a-t-il des places de stationnement ?",88,452],
["le trottoir","pavement, sidewalk","m","street","Le trottoir est large ici.",490,312],
["le passage piéton","pedestrian crossing","m","street","Traversez au passage piéton.",450,392],
["le feu (rouge)","traffic light","m","street directions","Au feu, tournez à droite.",412,198],
["le carrefour","crossroads, intersection","m","street directions","C'est juste après le carrefour.",null],
["la boulangerie","bakery","f","shops","Y a-t-il une boulangerie dans le quartier ?",110,150],
["la pharmacie","pharmacy","f","shops","Où est la pharmacie la plus proche ?",260,172],
["le supermarché","supermarket","m","shops","Y a-t-il un supermarché dans les environs ?",430,138],
["les commerces","shops (in general)","pl","shops","Les commerces sont-ils à proximité ? Lesquels ?",null],
["le parc","park","m","street","Est-ce qu'il y a un parc près de cet immeuble ?",715,230],
["à proximité / aux alentours","nearby / in the area","adv","directions","Quels commerces y a-t-il aux alentours ?",null],
["se rendre à","to get to","v","directions","Comment se rendre à votre agence en transports en commun ?",null],
["tout droit / à droite / à gauche","straight on / right / left","adv","directions","Allez tout droit, puis prenez la deuxième à gauche.",null],
["le covoiturage","carpooling","m","vehicles","Le covoiturage permet d'économiser et de polluer moins.",null]
]},

{id:'evenements',n:'Bénévolat & Événements',en:'Volunteering & events',ad:'<b>Annonce type :</b> « Immeuble en fête — La fête des voisins mardi. Au programme : apéritif, buffet, musique. » · « Devenez bénévole ! »',
svg:`<rect width="800" height="480" class="dusk"/>
<g fill="#fff"><circle cx="120" cy="40" r="2"/><circle cx="300" cy="70" r="1.5"/><circle cx="420" cy="30" r="2"/><circle cx="560" cy="60" r="1.5"/><circle cx="780" cy="40" r="2"/><circle cx="40" cy="90" r="1.5"/></g>
<g stroke-width="3" stroke-linecap="round"><path d="M680 80l0-40M680 80l28-28M680 80l40 0M680 80l28 28M680 80l-28 28M680 80l-40 0M680 80l-28-28" stroke="#f5c344"/><path d="M600 50l0-18M600 50l14 8M600 50l-14 8M600 50l14-14M600 50l-14-14" stroke="#ff7a7f"/></g>
<rect x="30" y="120" width="240" height="240" class="wall2 o"/><g fill="#f5c344"><rect x="50" y="140" width="40" height="34"/><rect x="130" y="140" width="40" height="34"/><rect x="210" y="140" width="40" height="34"/><rect x="50" y="200" width="40" height="34"/><rect x="210" y="200" width="40" height="34"/></g><rect x="130" y="200" width="40" height="34" class="sky"/>
<path d="M0 140Q200 210 400 140T800 140" class="none" stroke="#fff" stroke-width="1.5"/>
<g fill="#f5c344"><circle cx="50" cy="155" r="5"/><circle cx="110" cy="168" r="5"/><circle cx="170" cy="175" r="5"/><circle cx="230" cy="172" r="5"/><circle cx="290" cy="162" r="5"/><circle cx="350" cy="150" r="5"/><circle cx="450" cy="130" r="5"/><circle cx="510" cy="117" r="5"/><circle cx="570" cy="108" r="5"/><circle cx="630" cy="105" r="5"/><circle cx="690" cy="112" r="5"/><circle cx="750" cy="125" r="5"/></g>
<path class="o none" d="M320 156V196M480 140V196"/><rect x="300" y="196" width="200" height="38" rx="5" class="red o"/><text x="400" y="221" text-anchor="middle" style="font:18px 'DM Serif Display',serif;fill:#fff">Fête des voisins</text>
<rect y="360" width="800" height="120" class="pave"/><path class="o none" d="M0 360H800"/>
<path class="o none" d="M50 230V300M70 236V300M90 228V300"/><ellipse cx="50" cy="216" rx="13" ry="16" class="red o"/><ellipse cx="72" cy="222" rx="13" ry="16" fill="#f5c344" stroke="var(--line)" stroke-width="2"/><ellipse cx="92" cy="212" rx="13" ry="16" class="blue o"/>
<rect x="40" y="328" width="256" height="14" class="wt o"/><rect x="46" y="342" width="244" height="36" class="wt o"/><path class="o none" d="M80 342v36M130 342v36M180 342v36M230 342v36"/>
<rect x="78" y="304" width="44" height="24" rx="3" fill="#f4a3b5" stroke="var(--line)" stroke-width="2"/><path class="o none" d="M90 304v-10M100 304v-12M110 304v-10"/><circle cx="90" cy="292" r="2" fill="#f5c344"/><circle cx="100" cy="290" r="2" fill="#f5c344"/><circle cx="110" cy="292" r="2" fill="#f5c344"/>
<ellipse cx="160" cy="324" rx="24" ry="7" class="wt o"/><path d="M146 322q14-14 28 0z" class="sun o"/>
<rect x="214" y="290" width="10" height="38" rx="3" class="grass2 o"/><rect x="232" y="306" width="10" height="22" class="sky o"/><rect x="250" y="306" width="10" height="22" class="sky o"/><rect x="268" y="306" width="10" height="22" fill="#e5484d" stroke="var(--line)" stroke-width="2"/>
<circle cx="330" cy="290" r="11" class="skin o"/><rect x="316" y="302" width="28" height="48" rx="8" class="grass2 o"/><circle cx="337" cy="314" r="5" fill="#f5c344"/><path class="o none" d="M322 350v28M338 350v28"/>
<circle cx="398" cy="296" r="11" class="skin o"/><rect x="384" y="308" width="28" height="44" rx="8" class="blue o"/><path class="o none" d="M390 352v26M406 352v26"/>
<circle cx="438" cy="300" r="10" class="skin o"/><rect x="425" y="311" width="26" height="40" rx="8" class="red o"/><path class="o none" d="M431 351v27M445 351v27"/>
<rect x="470" y="286" width="56" height="70" rx="3" class="wt o"/><rect x="488" y="280" width="20" height="10" rx="2" class="metal o"/><text x="476" y="306" style="font:700 10px sans-serif;fill:#d93a40">Inscription</text><path class="o none" d="M478 318h40M478 330h40M478 342h30M478 356l-10 22M518 356l10 22"/>
<polygon points="700,122 744,122 760,400 560,400" fill="#f5c344" opacity=".18"/><rect x="706" y="112" width="32" height="16" rx="3" class="metal o"/>
<ellipse cx="660" cy="420" rx="130" ry="34" class="blue" opacity=".45"/><path d="M560 420h200M600 400l-20 40M660 388v64M720 400l20 40" stroke="#fff" stroke-width="1" opacity=".5"/>
<rect x="556" y="262" width="32" height="98" rx="3" class="dark o"/><circle cx="572" cy="290" r="10" class="metal o"/><circle cx="572" cy="330" r="14" class="metal o"/>
<rect x="732" y="262" width="32" height="98" rx="3" class="dark o"/><circle cx="748" cy="290" r="10" class="metal o"/><circle cx="748" cy="330" r="14" class="metal o"/>
<circle cx="660" cy="276" r="11" class="skin o"/><path d="M647 274a13 13 0 0 1 26 0" class="none" stroke="var(--line)" stroke-width="4"/><rect x="600" y="300" width="120" height="50" class="dark o"/><circle cx="628" cy="314" r="9" class="metal o"/><circle cx="692" cy="314" r="9" class="metal o"/><rect x="644" y="288" width="32" height="14" class="dark"/>
<circle cx="200" cy="404" r="10" class="skin o"/><rect x="188" y="414" width="24" height="40" rx="7" class="wall o"/><rect x="208" y="400" width="22" height="15" rx="3" class="dark o"/><circle cx="222" cy="407" r="4" class="metal"/>`,
w:[
["le / la bénévole","volunteer","m","people","Faut-il passer un entretien pour participer ?",330,326],
["l'association","non-profit organization","f","organisation","Dois-je me rendre à votre association pour l'inscription ?",null],
["la fête des voisins","neighbours' party","f","organisation","La fête est organisée dans la journée ou le soir ?",510,214],
["les invités","guests","pl","people","Il y aura combien d'invités ?",420,330],
["l'organisateur / l'organisatrice","organizer","m","people organisation","À qui dois-je m'adresser pour connaître les détails ?",null],
["le buffet","buffet","m","food","Peut-on apporter un plat pour le buffet ?",160,360],
["l'apéritif","pre-dinner drinks","m","food","L'apéritif commence à quelle heure exactement ?",246,292],
["le gâteau","cake","m","food","Faites-vous les gâteaux d'anniversaire ou je dois l'apporter ?",100,316],
["le traiteur","caterer","m","food","Proposez-vous des menus végétariens ?",null],
["la vaisselle","dishes","f","food organisation","Je peux vous aider avec la vaisselle ou les chaises ?",null],
["la sono (la sonorisation)","sound system","f","music","Vous fournissez la sono ? Doit-on vous aider à la transporter ?",572,250],
["le DJ","DJ","m","music people","Notre fête a lieu vendredi, de 18 h à minuit : êtes-vous libre ?",660,258],
["la piste de danse","dance floor","f","music","Y a-t-il de la place pour une piste de danse ?",660,428],
["l'éclairage","lighting","m","music decor","Vous vous chargez aussi de l'éclairage ?",722,150],
["les guirlandes","string lights, garlands","pl","decor","Avons-nous besoin de décorer la salle ?",170,190],
["les ballons","balloons","pl","decor","Qui s'occupe des ballons et de la décoration ?",72,246],
["le feu d'artifice","fireworks","m","decor","Y a-t-il des feux d'artifice ?",680,80],
["la salle","hall, room","f","organisation","La salle fait combien de mètres carrés ?",null],
["la tâche","task","f","organisation","Y a-t-il des tâches attribuées pour chaque personne ?",null],
["s'inscrire","to sign up","v","organisation","Je veux participer : faut-il s'inscrire tout de suite ?",498,322],
["le photographe","photographer","m","people","Le prix comprend combien de photos et d'albums ?",200,438],
["le devis","quote, estimate","m","pricing","Pouvez-vous m'envoyer un devis gratuit ?",null],
["l'acompte / les arrhes","down payment","m","pricing","Dois-je verser un acompte avant la prestation ?",null],
["gratuit / payant","free / not free","adj","pricing","La fête est payante ou gratuite ?",null],
["la cérémonie (de mariage)","(wedding) ceremony","f","organisation","Avant la cérémonie, doit-on faire une répétition ?",null],
["le menu (du jour)","(set) menu","m","restaurant food","Quels menus proposez-vous, et à quel prix ?",null],
["réserver une table","to book a table","v","restaurant","Je voudrais réserver une table pour douze personnes.",null],
["le plat végétarien","vegetarian dish","m","restaurant food","Avez-vous des plats végétariens ?",null],
["la terrasse","terrace, patio","f","restaurant","Est-il possible de manger en terrasse ?",null],
["le serveur / la serveuse","waiter / waitress","m","restaurant people","Le service est-il compris dans le prix ?",null],
["l'addition","the bill","f","restaurant pricing","Peut-on partager l'addition ?",null],
["l'ambiance","atmosphere","f","restaurant","Quelle est l'ambiance du restaurant ?",null]
]},

{id:'emploi',n:'Emploi & Services',en:'Jobs & services',ad:'<b>Annonce type :</b> « Recherchons baby-sitter expérimenté(e) pour aller chercher nos enfants à l’école. CDD déclaré. Payé à l’heure + congés payés. »',
svg:`<rect width="800" height="480" class="sky"/>
<rect width="400" height="400" class="wall2 o"/><rect y="400" width="400" height="80" class="wood"/><path class="o none" d="M0 400H400M400 0V480"/>
<rect x="30" y="40" width="120" height="90" class="sky o"/><path class="o none" d="M90 40V130M30 85H150"/>
<circle cx="345" cy="62" r="22" class="wt o"/><path class="o none" d="M345 62V48M345 62L356 68"/>
<rect x="180" y="34" width="124" height="108" class="wt o"/><text x="192" y="58" style="font:700 12px sans-serif;fill:#d93a40">OFFRE D'EMPLOI</text>
<text x="192" y="82" class="st" style="fill:#1d2340">Baby-sitter</text><text x="192" y="104" class="st" style="fill:#1d2340">CDD · 12 €/h</text><text x="192" y="126" class="st" style="fill:#1d2340">Congés payés</text>
<circle cx="120" cy="224" r="16" class="skin o"/><rect x="98" y="242" width="44" height="58" rx="11" class="blue o"/>
<circle cx="320" cy="224" r="16" class="skin o"/><rect x="298" y="242" width="44" height="58" rx="11" class="red o"/>
<rect x="60" y="300" width="310" height="14" class="wood o"/><rect x="72" y="314" width="10" height="86" class="wood o"/><rect x="348" y="314" width="10" height="86" class="wood o"/>
<path d="M178 290l6-38h52l-6 38z" class="metal o"/><path d="M186 284l5-26h40l-4 26z" class="dark"/><rect x="170" y="290" width="76" height="8" rx="2" class="metal o"/>
<path d="M252 300l10-16h36l-8 16z" class="wt o"/><path class="o none" d="M266 290h22M262 296h20"/>
<path d="M88 300l8-14h38l-6 14z" class="wt o"/><path d="M118 296l20-12" stroke="#e5484d" stroke-width="3" stroke-linecap="round"/>
<rect x="360" y="352" width="26" height="34" class="wood o"/><circle cx="373" cy="340" r="16" class="grass2 o"/>
<rect x="400" y="360" width="400" height="120" class="grass"/><path d="M420 440h360M420 460h360" stroke="#fff" stroke-width="1" opacity=".35"/>
<rect x="600" y="182" width="180" height="178" class="wall o"/><polygon points="585,184 690,112 795,184" class="roof o"/>
<rect x="670" y="290" width="40" height="70" class="wood o"/><rect x="620" y="210" width="40" height="36" class="sky o"/><rect x="720" y="210" width="40" height="36" class="sky o"/>
<circle cx="470" cy="282" r="13" class="skin o"/><rect x="457" y="295" width="26" height="50" rx="8" class="grass2 o"/><path class="o none" d="M463 345v30M477 345v30"/>
<circle cx="432" cy="316" r="9" class="skin o"/><rect x="424" y="325" width="16" height="26" rx="5" fill="#f5c344" stroke="var(--line)" stroke-width="2"/><rect x="412" y="326" width="12" height="16" rx="2" class="red o"/><path class="o none" d="M428 351v22M436 351v22M440 334l17-8"/>
<path d="M483 316Q530 300 575 344" class="none" stroke="#e5484d" stroke-width="2.5"/>
<ellipse cx="558" cy="356" rx="24" ry="11" class="wood o"/><circle cx="582" cy="346" r="10" class="wood o"/><path class="o none" d="M540 366v12M552 366v12M566 366v12M576 364v14M534 352l-10-8"/><circle cx="586" cy="344" r="2" class="dark"/>
<rect x="716" y="392" width="44" height="20" rx="4" class="red o"/><circle cx="724" cy="414" r="7" class="dark o"/><circle cx="752" cy="414" r="7" class="dark o"/><path class="o none" d="M720 396L690 364h-10"/>`,
w:[
["l'offre d'emploi","job offer","f","job-search","J'ai vu votre offre : le poste est toujours disponible ?",300,36],
["la petite annonce","classified ad","f","job-search","J'ai vu votre petite annonce sur Internet.",null],
["l'entretien (d'embauche)","(job) interview","m","job-search","Quand êtes-vous disponible pour un entretien ?",220,214],
["l'employeur / l'employeuse","employer","m","office","Quelles exigences dois-je prendre en compte ?",146,212],
["le candidat / la candidate","candidate","m","job-search","Y a-t-il des conditions pour les candidats, par exemple l'âge ?",320,272],
["le CV (curriculum vitae)","résumé, CV","m","job-search","Je peux vous envoyer mon CV par courriel ?",276,284],
["la lettre de motivation","cover letter","f","job-search","Faut-il joindre une lettre de motivation ?",null],
["le contrat","contract","m","contract","Si vous me choisissez, est-ce qu'on signera un contrat ?",104,292],
["le CDD / le CDI","fixed-term / permanent contract","m","contract","C'est un CDD ? Il peut se transformer en CDI ?",null],
["le poste (à plein temps / à mi-temps)","position (full-time / part-time)","m","contract","Quand le poste est-il à pourvoir ?",null],
["la rémunération / le salaire horaire","pay / hourly wage","f","pay","Quel est le salaire horaire ? Net ou brut ?",294,99],
["les heures supplémentaires","overtime","pl","pay","Est-ce que je dois faire des heures supplémentaires ?",null],
["les congés payés","paid leave","pl","pay contract","Combien de jours de congés payés ?",null],
["le bureau","desk, office","m","office","Je peux passer à votre bureau demain ?",215,322],
["l'ordinateur portable","laptop","m","office","Avez-vous des ordinateurs portables à prêter ?",208,270],
["le / la baby-sitter","babysitter","m","childcare","Pourriez-vous me dire combien d'enfants je dois garder ?",470,318],
["garder des enfants","to look after children","v","childcare","Combien d'heures dois-je garder les enfants par jour ?",null],
["la crèche","nursery, daycare","f","childcare","L'école et la crèche sont proches de la maison ?",null],
["les devoirs","homework","pl","childcare","Dois-je les aider pour leurs devoirs ?",418,334],
["la sortie de l'école","school pick-up time","f","childcare","Quelle est l'heure exacte de la sortie de l'école ?",null],
["promener le chien","to walk the dog","v","pets","Combien de fois par jour faut-il le promener ?",558,382],
["la laisse","leash","f","pets","Le chien tire beaucoup sur la laisse ?",528,306],
["le vétérinaire","vet","m","pets","Avez-vous le numéro de téléphone du vétérinaire ?",null],
["tondre la pelouse","to mow the lawn","v","home","Vous savez faire le jardinage, par exemple tondre la pelouse ?",738,384],
["le gardiennage (de maison)","house-sitting","m","home","Quelqu'un sera disponible en juillet pour garder ma maison ?",690,150],
["faire le ménage","to do the housework","v","home","Est-ce que c'est possible de faire le ménage ?",null],
["l'expérience","experience","f","job-search","Vous avez de l'expérience ? Depuis combien de temps ?",null]
]},
{id:'canada',n:'Vie au Canada & Santé',en:'Life in Canada & health',ad:'<b>Sujet type :</b> « Je suis votre voisin(e). Vous venez de vous installer au Québec. Vous souhaitez prendre un rendez-vous médical. Vous me posez des questions pour obtenir des informations sur les médecins de la ville. »',
svg:`<rect width="800" height="480" class="sky"/>
<g fill="#fff"><circle cx="40" cy="40" r="3"/><circle cx="260" cy="60" r="2.5"/><circle cx="350" cy="30" r="3"/><circle cx="470" cy="80" r="2.5"/><circle cx="560" cy="40" r="3"/><circle cx="700" cy="70" r="2.5"/><circle cx="770" cy="30" r="3"/><circle cx="600" cy="140" r="2"/><circle cx="250" cy="150" r="2"/></g>
<rect y="380" width="800" height="100" class="snow"/><rect y="398" width="800" height="46" class="road"/><path d="M0 421H800" stroke="#fff" stroke-width="3" stroke-dasharray="22 16"/>
<path class="o none" d="M130 100V40"/><rect x="130" y="40" width="12" height="26" class="red"/><rect x="142" y="40" width="24" height="26" class="wt"/><rect x="166" y="40" width="12" height="26" class="red"/><polygon points="154,45 160,53 154,61 148,53" class="red"/><rect x="130" y="40" width="48" height="26" class="none o"/>
<rect x="30" y="152" width="200" height="228" class="wall2 o"/><polygon points="20,154 130,102 240,154" class="wall o"/><text x="130" y="176" text-anchor="middle" class="st">HÔTEL DE VILLE</text>
<path class="o none" d="M50 190V380M80 190V300M180 190V300M210 190V380"/><g class="sky o"><rect x="90" y="196" width="34" height="40"/><rect x="136" y="196" width="34" height="40"/><rect x="90" y="250" width="34" height="40"/><rect x="136" y="250" width="34" height="40"/></g><rect x="110" y="316" width="40" height="64" class="wood o"/>
<rect x="245" y="190" width="160" height="190" class="wall o"/><rect x="268" y="200" width="114" height="24" rx="3" class="blue o"/><text x="325" y="217" text-anchor="middle" class="stw">CLINIQUE</text>
<rect x="318" y="234" width="14" height="40" class="blue"/><rect x="305" y="247" width="40" height="14" class="blue"/>
<rect x="258" y="288" width="64" height="46" class="sky o"/><circle cx="290" cy="304" r="8" class="skin o"/><rect x="279" y="312" width="22" height="22" class="wt o"/><path class="o none" d="M284 314q6 12 12 0"/>
<rect x="344" y="300" width="44" height="80" class="sky o"/><path class="o none" d="M366 300V380"/>
<rect x="420" y="172" width="170" height="208" class="wall2 o"/><polygon points="410,174 505,120 600,174" class="roof o"/><circle cx="505" cy="150" r="13" class="wt o"/><path class="o none" d="M505 150V141M505 150L512 154"/>
<text x="505" y="196" text-anchor="middle" class="st">ÉCOLE</text><g class="sky o"><rect x="436" y="210" width="40" height="36"/><rect x="534" y="210" width="40" height="36"/><rect x="436" y="262" width="40" height="36"/><rect x="534" y="262" width="40" height="36"/></g><rect x="488" y="300" width="34" height="80" class="wood o"/>
<rect x="605" y="200" width="180" height="180" class="wall o"/><rect x="615" y="210" width="160" height="44" rx="4" class="green o"/><text x="695" y="228" text-anchor="middle" style="font:700 11px sans-serif;fill:#fff">Centre communautaire</text><text x="695" y="245" text-anchor="middle" style="font:11px sans-serif;fill:#fff">Accueil · Francisation</text>
<rect x="622" y="270" width="80" height="54" class="sky o"/><text x="662" y="286" text-anchor="middle" style="font:700 10px sans-serif;fill:#d93a40">Bienvenue !</text><circle cx="642" cy="306" r="7" class="skin"/><circle cx="662" cy="304" r="7" class="skin"/><circle cx="682" cy="306" r="7" class="skin"/><rect x="634" y="313" width="56" height="11" class="blue"/>
<rect x="722" y="300" width="40" height="80" class="wood o"/>
<circle cx="70" cy="336" r="10" class="skin o"/><path d="M59 334a11 11 0 0 1 22 0z" class="red o"/><circle cx="70" cy="321" r="4" class="red"/><rect x="58" y="346" width="24" height="34" rx="6" class="blue o"/>
<rect x="88" y="356" width="20" height="24" rx="3" class="red o"/><path class="o none" d="M94 356v-6h8v6"/><circle cx="122" cy="352" r="7" class="skin o"/><rect x="115" y="359" width="14" height="21" rx="4" fill="#f5c344" stroke="var(--line)" stroke-width="2"/>
<circle cx="458" cy="352" r="7" class="skin o"/><rect x="451" y="359" width="14" height="21" rx="4" class="grass2 o"/><rect x="443" y="361" width="9" height="12" rx="2" class="red o"/><circle cx="482" cy="352" r="7" class="skin o"/><rect x="475" y="359" width="14" height="21" rx="4" class="blue o"/><rect x="488" y="361" width="9" height="12" rx="2" fill="#f5c344"/>
<rect x="238" y="398" width="112" height="34" rx="6" class="wt o"/><path d="M320 398h20l10 14v20h-30z" class="sky o"/><rect x="238" y="414" width="82" height="6" class="red"/><text x="278" y="410" text-anchor="middle" style="font:700 9px sans-serif;fill:#d93a40">URGENCES</text><circle cx="262" cy="434" r="9" class="dark o"/><circle cx="328" cy="434" r="9" class="dark o"/><rect x="270" y="392" width="12" height="6" class="blue"/>
<circle cx="596" cy="364" r="15" class="wt o"/><circle cx="596" cy="340" r="10" class="wt o"/><path d="M596 342l10 2-10 2z" fill="#f5a142"/><rect x="588" y="322" width="16" height="10" class="dark"/><rect x="584" y="330" width="24" height="4" class="dark"/>`,
w:[
["s'installer (au Canada)","to settle (in Canada)","v","arrival","Vous venez de vous installer au Québec ?",98,366],
["le nouvel arrivant / la nouvelle arrivante","newcomer","m","arrival","Quels services existent pour les nouveaux arrivants ?",null],
["immigrer / l'immigration","to immigrate / immigration","v","arrival","Pourquoi as-tu décidé d'immigrer au Québec ?",null],
["s'adapter / l'adaptation","to adapt / adjusting","v","arrival","Qu'est-ce qui a été le plus difficile pour t'adapter ?",null],
["le mal du pays","homesickness","m","arrival","Est-ce que tu as eu le mal du pays au début ?",null],
["l'hôtel de ville / la mairie","city hall","m","paperwork","Quels services propose la mairie aux nouveaux arrivants ?",200,128],
["les démarches administratives","paperwork, formalities","pl","paperwork","Quelles démarches dois-je faire en arrivant ?",null],
["le numéro d'assurance sociale (NAS)","social insurance number","m","paperwork","Comment obtenir un numéro d'assurance sociale ?",null],
["la résidence permanente / le permis de travail","permanent residence / work permit","f","paperwork","Combien de temps faut-il pour obtenir la résidence permanente ?",null],
["le permis de conduire","driver's licence","m","paperwork","Mon permis de conduire est-il valable ici ?",null],
["la clinique (sans rendez-vous)","(walk-in) clinic","f","health","Y a-t-il une clinique sans rendez-vous dans le quartier ?",392,212],
["le médecin de famille","family doctor","m","health","Comment trouver un médecin de famille ?",290,300],
["prendre rendez-vous","to make an appointment","v","health","Comment prendre rendez-vous chez le médecin ?",null],
["la carte d'assurance maladie","health insurance card","f","health","Faut-il une carte d'assurance maladie pour consulter ?",null],
["les urgences","emergency room","pl","health","En cas de problème grave, où sont les urgences ?",296,404],
["l'ordonnance","prescription","f","health","Le médecin peut-il me faire une ordonnance ?",null],
["le congé maladie","sick leave","m","health","Comment fonctionne le congé maladie au Canada ?",null],
["l'école (primaire / secondaire)","(primary / secondary) school","f","school","Quelles sont les écoles du secteur ?",505,150],
["inscrire son enfant","to enrol one's child","v","school","Quels documents faut-il pour inscrire mon enfant ?",470,342],
["la garderie / le service de garde","daycare / after-school care","f","school","Y a-t-il un service de garde après l'école ?",null],
["les études / l'université","studies / university","pl","school","Comment est la vie étudiante à Toronto ?",null],
["les frais de scolarité","tuition fees","pl","school","Les frais de scolarité sont-ils élevés ?",null],
["le centre communautaire","community centre","m","social","Quelles activités propose le centre communautaire ?",695,192],
["les cours de francisation","French classes for newcomers","pl","social arrival","Les cours de francisation sont-ils gratuits ?",768,246],
["l'association d'accueil","welcome association","f","social","Existe-t-il une association d'accueil pour les immigrants ?",662,300],
["faire des rencontres / se faire des amis","to meet people / make friends","v","social","Où peut-on faire des rencontres quand on est nouveau ?",null],
["la tuque","winter hat (Québec)","f","daily-life","Quels vêtements faut-il pour l'hiver ?",70,316],
["l'hiver (la neige, le froid)","winter (snow, cold)","m","daily-life","Il fait combien de degrés en décembre ?",620,352],
["le coût de la vie","cost of living","m","daily-life","Le coût de la vie est-il élevé dans ta ville ?",null],
["les habitudes alimentaires","eating habits","pl","daily-life","À quelle heure les Québécois mangent-ils le soir ?",null],
["le plat typique","typical dish","m","daily-life","Quels sont les plats typiques québécois ?",null],
["porter plainte","to file a complaint (police)","v","daily-life","On m'a volé mon sac : où dois-je porter plainte ?",null]
]}

];
    const CSS = ".s2s .sv .o{stroke:var(--line);stroke-width:2;stroke-linejoin:round;stroke-linecap:round}\n.sky{fill:var(--sky)}.wall{fill:var(--wall)}.wall2{fill:var(--wall2)}.roof{fill:var(--roof)}.grass{fill:var(--grass)}.grass2{fill:var(--grass2)}.soil{fill:var(--soil)}.wood{fill:var(--wood)}.metal{fill:var(--metal)}.soft{fill:var(--soft)}.water{fill:var(--water)}.sand{fill:var(--sand)}.road{fill:var(--road)}.pave{fill:var(--pave)}.dark{fill:var(--darkf)}.skin{fill:var(--skin)}.dusk{fill:var(--dusk)}.snow{fill:var(--snow)}.none{fill:none}.wt{fill:#fff}.sun{fill:#f5c344}.red{fill:#e5484d}.blue{fill:#2f55d4}.green{fill:#2e9d57}.beam{fill:#f5c344;opacity:.3}\n.st{fill:var(--stxt);font:700 12px 'Atkinson Hyperlegible',sans-serif}.stw{fill:#fff;font:700 13px 'Atkinson Hyperlegible',sans-serif}" + '.s2s{--sky:#dce8ff;--wall:#fff;--wall2:#eef1fa;--roof:#d9534a;--grass:#a6d483;--grass2:#5fae5a;--soil:#cda97e;--wood:#c4834f;--metal:#cfd5e3;--soft:#c8d3f2;--water:#6db6ea;--sand:#f3dfae;--road:#5c6275;--pave:#d7dae3;--darkf:#2b3045;--skin:#e9b48c;--dusk:#2f3f86;--snow:#f4f7fc;--line:#1d2340;--stxt:#1d2340;--mute:#596183}' + '.s2s-stage{position:relative;aspect-ratio:800/480;border-radius:14px;overflow:hidden;border:1px solid #e2e8f0;background:var(--sky)}\n.s2s-stage svg{position:absolute;inset:0;width:100%;height:100%;display:block}\n.s2s-pin{position:absolute;transform:translate(-50%,-50%);width:24px;height:24px;border-radius:50%;border:2px solid #fff;background:#4f46e5;color:#fff;font:700 11px/1 system-ui,sans-serif;display:grid;place-items:center;padding:0;box-shadow:0 2px 6px rgba(0,0,0,.35);cursor:pointer}\n.s2s-pin::after{content:"";position:absolute;inset:-8px}\n.s2s-pin.on{background:#e11d48;transform:translate(-50%,-50%) scale(1.2);z-index:2}\n.s2s-word{margin-top:10px;padding:10px 12px;border-radius:12px;background:#f8fafc;border:1px solid #e2e8f0;min-height:64px}\n.s2s-word b{font-size:18px}.s2s-word .m{color:#2342b8}.s2s-word .f{color:#d93a40}.s2s-word .p{color:#7a3db8}\n.s2s-list{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:2px}\n.s2s-list button{width:100%;text-align:left;display:flex;gap:8px;align-items:baseline;padding:6px 8px;border-radius:8px;border:0;background:none;min-height:40px;font:inherit}\n.s2s-list button:hover{background:#eef2ff}\n.s2s-list small{color:#64748b}\n@media(max-width:600px){.s2s-pin{width:19px;height:19px;font-size:10px}}';
    const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const gcls = (g) => g === 'm' ? 'm' : g === 'f' ? 'f' : g === 'pl' ? 'p' : '';
    function injectCss() { if (document.getElementById('s2s-css')) return; const st = document.createElement('style'); st.id = 's2s-css'; st.textContent = CSS; document.head.appendChild(st); }
    // render(element, theme key, say): draws the scene; say(text) reads French aloud
    function render(el, key, say) {
        const t = T.find(x => x.id === key);
        if (!t) { el.innerHTML = ''; return false; }
        injectCss();
        let k = 0; const num = t.w.map(w => w[5] != null ? ++k : 0);
        el.innerHTML = `<div class="s2s"><div class="s2s-stage"><svg class="sv" viewBox="0 0 800 480" aria-hidden="true">${t.svg}</svg>`
            + t.w.map((w, i) => w[5] == null ? '' : `<button type="button" class="s2s-pin" data-i="${i}" style="left:${w[5] / 8}%;top:${w[6] / 4.8}%" aria-label="${num[i]}. ${esc(w[0])}">${num[i]}</button>`).join('')
            + `</div><div class="s2s-word" aria-live="polite"><span style="color:#64748b">Tap a number on the picture to see the word and hear it.</span></div>`
            + `<details style="margin-top:8px"><summary style="cursor:pointer;font-weight:600;min-height:40px;display:flex;align-items:center">All ${t.w.length} words of this scene</summary><ul class="s2s-list">`
            + t.w.map((w, i) => `<li><button type="button" data-i="${i}"><span><svg class="nx-i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z" fill="currentColor"/><path d="M15.500 9a4 4 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11"/></svg></span><b class="${gcls(w[2])}">${esc(w[0])}</b><small>${esc(w[1])}</small></button></li>`).join('')
            + `</ul></details></div>`;
        const show = (i) => {
            const w = t.w[i];
            el.querySelectorAll('.s2s-pin').forEach(p => p.classList.toggle('on', +p.dataset.i === i));
            el.querySelector('.s2s-word').innerHTML = `<b class="${gcls(w[2])}" lang="fr">${esc(w[0])}</b> <span style="color:#64748b">· ${esc(w[1])}</span><span lang="fr" style="display:block;margin-top:4px">${esc(w[4])}</span>`;
            if (say) say(w[0]);
        };
        el.onclick = (e) => { const b = e.target.closest('[data-i]'); if (b) show(+b.dataset.i); };
        return true;
    }
    window.S2Scenes = { has: (key) => T.some(x => x.id === key), name: (key) => (T.find(x => x.id === key) || {}).n || '', render };
})();
