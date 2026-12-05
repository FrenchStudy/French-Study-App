# Model role-plays for TCF Canada Tâche 2, keyed by past-exam number.
# o: opening (greeting + context); q: [French question, English, question form]; r: reactions to use between answers;
# c: closing; w: [French, English] useful words. Register: tu with a friend, vous otherwise.
import json
M = {}

M[3] = dict(
o="Salut ! Tu m'as dit qu'une chambre se libérait dans ta colocation. Ça m'intéresse vraiment, je cherche justement quelque chose dans le quartier. Je peux te poser quelques questions ?",
q=[
["Elle fait combien de mètres carrés, la chambre ?","How many square metres is the room?","Intonation + combien"],
["Est-ce qu'elle est meublée, ou est-ce que je dois apporter mes propres meubles ?","Is it furnished, or do I need to bring my own furniture?","Est-ce que … ou …"],
["Combien est-ce que je paierais par mois, charges comprises ?","How much would I pay per month, utilities included?","Combien + conditionnel"],
["Qu'est-ce qui est inclus dans les charges : l'électricité, Internet, le chauffage ?","What's included in the bills: electricity, internet, heating?","Qu'est-ce qui"],
["Vous êtes combien dans l'appartement, et que font tes colocataires dans la vie ?","How many of you live there, and what do your flatmates do?","Combien + que (inversion)"],
["Comment est-ce que vous vous organisez pour le ménage et les courses ?","How do you organise cleaning and shopping?","Comment est-ce que"],
["Y a-t-il des règles particulières, par exemple pour les invités ou le bruit le soir ?","Are there any particular rules, for guests or noise at night?","Inversion (y a-t-il)"],
["À partir de quand la chambre serait-elle disponible ?","From when would the room be available?","Préposition + quand + inversion"],
["Est-ce qu'il faudrait verser un dépôt de garantie, et si oui, de combien ?","Would I need to pay a deposit, and if so, how much?","Est-ce que + conditionnel"],
["Est-ce que je pourrais venir visiter ce week-end pour rencontrer tout le monde ?","Could I come and visit this weekend to meet everyone?","Conditionnel de politesse"]],
r=["Ah, c'est plutôt raisonnable pour le quartier.","D'accord, ça me paraît bien organisé.","Super, c'est exactement ce que je cherchais."],
c="Merci beaucoup, ça m'aide énormément. Je réfléchis ce soir et je te donne une réponse demain, promis !",
w=[["la colocation","flat-share"],["le/la colocataire","flatmate"],["une chambre meublée","a furnished room"],["le loyer","rent"],["les charges (comprises)","bills (included)"],["le dépôt de garantie","security deposit"],["les parties communes","shared areas"],["se libérer","to become available"]])

M[7] = dict(
o="Bonjour ! Je viens d'emménager au troisième étage, je m'appelle Sam. Excusez-moi de vous déranger, mais comme je ne connais encore personne, j'aurais quelques questions sur l'immeuble.",
q=[
["Depuis combien de temps habitez-vous ici ?","How long have you lived here?","Depuis combien de temps + inversion"],
["Qui sont les autres habitants : plutôt des familles, des étudiants, des personnes âgées ?","Who are the other residents: families, students, older people?","Qui + choix"],
["Pourriez-vous me dire où se trouve le local à poubelles et comment fonctionne le tri ?","Could you tell me where the bin room is and how recycling works?","Question indirecte (pourriez-vous me dire où)"],
["Est-ce qu'il y a une buanderie dans l'immeuble, ou faut-il aller à la laverie du coin ?","Is there a laundry room in the building, or do you have to go to the laundromat?","Est-ce que … ou + inversion"],
["Quelles sont les règles concernant le bruit, en particulier le soir ?","What are the rules about noise, especially in the evening?","Quel(le)s sont"],
["À qui dois-je m'adresser en cas de problème, une fuite d'eau par exemple ?","Who should I contact if there's a problem, a leak for example?","Préposition + qui + inversion"],
["Le concierge passe-t-il tous les jours ?","Does the caretaker come every day?","Inversion complexe (nom + verbe-il)"],
["Est-il possible de garer un vélo dans la cour ?","Is it possible to park a bike in the courtyard?","Est-il possible de"],
["Savez-vous si des réunions de copropriété ou des fêtes entre voisins sont organisées ?","Do you know if residents' meetings or neighbours' parties are organised?","Question indirecte (savez-vous si)"]],
r=["Ah bon ? Je ne savais pas, merci.","C'est bon à savoir.","Ça a l'air vraiment agréable de vivre ici."],
c="Merci infiniment pour toutes ces informations. N'hésitez pas à frapper chez moi si vous avez besoin de quoi que ce soit. Bonne soirée !",
w=[["emménager","to move in"],["le/la concierge","caretaker"],["le local à poubelles","bin room"],["le tri sélectif","recycling"],["la buanderie","laundry room"],["une fuite d'eau","a water leak"],["le règlement intérieur","building rules"],["la copropriété","co-ownership / residents' association"]])

M[11] = dict(
o="Bonjour monsieur / madame. Je viens d'arriver au Canada et je cherche un appartement. On m'a dit que vous pourriez me conseiller. J'ai plusieurs questions, si vous avez un moment.",
q=[
["Quel type de logement me conseilleriez-vous pour une personne seule : un studio ou un trois et demi ?","What kind of home would you advise for one person: a studio or a one-bedroom?","Quel + conditionnel + choix"],
["Combien faut-il compter en moyenne pour le loyer ?","How much should I expect for rent on average?","Combien + inversion"],
["Quels documents est-ce que les propriétaires demandent généralement ?","What documents do landlords usually ask for?","Quels + est-ce que"],
["Est-ce qu'on peut louer sans antécédents de crédit au Canada ?","Can you rent without a credit history in Canada?","Est-ce que"],
["Dans quel quartier vaut-il mieux chercher si je travaille au centre-ville ?","Which neighbourhood is best if I work downtown?","Préposition + quel + inversion"],
["Les baux sont-ils signés pour un an, ou existe-t-il des contrats plus courts ?","Are leases signed for a year, or are there shorter contracts?","Inversion complexe + ou"],
["Le chauffage et l'électricité sont-ils généralement compris dans le loyer ?","Are heating and electricity usually included in the rent?","Inversion complexe"],
["Sur quels sites ou dans quelles agences me conseillez-vous de chercher ?","Which websites or agencies do you recommend?","Préposition + quels"],
["Pourriez-vous m'expliquer ce que je dois vérifier avant de signer le bail ?","Could you explain what I should check before signing the lease?","Question indirecte (ce que)"]],
r=["Ah, je ne connaissais pas ce système.","C'est plus cher que je ne le pensais.","Merci, c'est très clair."],
c="Merci beaucoup pour vos conseils, ça me rassure. Je vais commencer mes recherches dès demain. Bonne journée !",
w=[["un studio / un trois et demi","studio / one-bedroom (Québec)"],["le bail","lease"],["le/la propriétaire","landlord"],["les antécédents de crédit","credit history"],["une lettre de référence","reference letter"],["le centre-ville","downtown"],["chauffé et éclairé","heating and electricity included"],["visiter un logement","to view a flat"]])

M[4] = dict(
o="Bonjour madame / monsieur. Je voudrais organiser des vacances pour l'été prochain avec mon conjoint, mais je n'ai pas encore choisi de destination. Pourriez-vous m'aider ?",
q=[
["Quelles destinations me recommanderiez-vous pour deux semaines en juillet ?","Which destinations would you recommend for two weeks in July?","Quel + conditionnel"],
["Est-ce que vous proposez des formules tout compris, avec le vol et l'hôtel ?","Do you offer all-inclusive packages, with flight and hotel?","Est-ce que"],
["Quel genre d'hébergement est-ce qu'on pourrait avoir : hôtel, gîte, location ?","What kind of accommodation could we get: hotel, cottage, rental?","Quel genre de + conditionnel"],
["Combien coûterait un séjour d'une semaine au bord de la mer, environ ?","Roughly how much would a one-week seaside stay cost?","Combien + conditionnel + inversion"],
["Les excursions sont-elles comprises dans le prix, ou faut-il les réserver sur place ?","Are excursions included in the price, or do we book them there?","Inversion complexe + ou"],
["Y a-t-il des réductions si l'on réserve longtemps à l'avance ?","Are there discounts if you book well in advance?","Y a-t-il + si"],
["Que se passe-t-il si nous devons annuler ?","What happens if we have to cancel?","Que + inversion (se passe-t-il)"],
["Faut-il un visa ou des vaccins pour cette destination ?","Do we need a visa or vaccinations for this destination?","Inversion (faut-il)"],
["Pourriez-vous m'envoyer un devis par courriel pour que je puisse en parler avec mon conjoint ?","Could you email me a quote so I can discuss it with my partner?","Conditionnel + pour que + subjonctif"]],
r=["Ça a l'air magnifique !","C'est un peu au-dessus de notre budget.","Ah, c'est intéressant, je n'y avais pas pensé."],
c="Merci pour votre temps et vos conseils. J'attends votre devis et je vous rappelle la semaine prochaine. Au revoir !",
w=[["un séjour","a stay"],["une formule tout compris","all-inclusive package"],["l'hébergement","accommodation"],["un gîte","holiday cottage"],["une excursion","a day trip"],["un devis","a quote"],["l'assurance annulation","cancellation insurance"],["réserver à l'avance","to book in advance"]])

M[9] = dict(
o="Tu m'as parlé de Québec la semaine dernière et ça m'a donné envie d'y aller ce week-end ! Comme tu connais bien la ville, j'aimerais te poser quelques questions.",
q=[
["Où est-ce que tu me conseilles de loger, plutôt dans le Vieux-Québec ou un peu en dehors ?","Where do you suggest I stay, in Old Québec or a bit outside?","Où est-ce que + choix"],
["As-tu une adresse d'hôtel ou de gîte pas trop chère ?","Do you have an address for a hotel or B&B that isn't too expensive?","Inversion avec tu"],
["Qu'est-ce qu'il faut absolument visiter si on n'a que deux jours ?","What's a must-see if you only have two days?","Qu'est-ce qu'il faut + si"],
["Est-ce que la ville se visite facilement à pied ?","Is the city easy to explore on foot?","Est-ce que"],
["Dans quel restaurant est-ce que je pourrais goûter une vraie poutine ?","Which restaurant could I try a real poutine in?","Préposition + quel + conditionnel"],
["Y a-t-il des marchés ou des festivals en ce moment ?","Are there markets or festivals on right now?","Y a-t-il"],
["Combien de temps faut-il pour y aller en train depuis Montréal ?","How long does it take by train from Montréal?","Combien de temps + inversion"],
["Il fait comment à cette période ? Je dois prendre un gros manteau ?","What's the weather like this time of year? Should I take a heavy coat?","Intonation (familier)"],
["Si tu ne devais choisir qu'un seul endroit, lequel serait-ce ?","If you could only pick one place, which would it be?","Si + imparfait → conditionnel + lequel"]],
r=["Génial, je note !","Ah oui, j'en ai entendu parler.","Tu me donnes encore plus envie d'y aller."],
c="Merci, c'est super gentil ! Je t'enverrai des photos, et je te ramène un petit souvenir. Bonne fin de journée !",
w=[["loger","to stay (overnight)"],["un gîte / une auberge","B&B / inn"],["le Vieux-Québec","Old Québec"],["les incontournables","must-sees"],["à pied","on foot"],["la poutine","poutine"],["un festival","a festival"],["un aller-retour","a return ticket"]])

M[20] = dict(
o="Salut ! Alors, ces vacances à la montagne ? Tu as l'air en pleine forme ! Raconte-moi, j'aimerais beaucoup y aller moi aussi.",
q=[
["Où est-ce que tu es allé(e) exactement ?","Where exactly did you go?","Où est-ce que"],
["Comment as-tu choisi cet endroit ?","How did you choose this place?","Comment + inversion"],
["Qu'est-ce que tu as fait comme activités : de la randonnée, du ski, du canot ?","What activities did you do: hiking, skiing, canoeing?","Qu'est-ce que … comme"],
["Où avez-vous dormi : en chalet, à l'hôtel, en camping ?","Where did you sleep: cabin, hotel, campsite?","Où + inversion + choix"],
["Est-ce que c'était difficile d'y aller sans voiture ?","Was it hard to get there without a car?","Est-ce que + imparfait"],
["Combien est-ce que ça t'a coûté en tout, à peu près ?","Roughly how much did it cost you in total?","Combien est-ce que + passé composé"],
["Qu'est-ce qui t'a le plus marqué(e) pendant le séjour ?","What struck you the most during the stay?","Qu'est-ce qui"],
["Y a-t-il des choses à éviter, ou des erreurs que tu as faites ?","Are there things to avoid, or mistakes you made?","Y a-t-il + relative (que)"],
["Tu y retournerais l'année prochaine ?","Would you go back next year?","Intonation + conditionnel"]],
r=["Ça devait être magnifique !","Oh là là, je t'envie.","Ah oui ? Je n'aurais jamais pensé."],
c="Merci de m'avoir tout raconté ! Tu pourrais m'envoyer le nom du chalet ? J'aimerais bien y aller cet hiver.",
w=[["un chalet","a cabin / chalet"],["la randonnée","hiking"],["le canot","canoe"],["un sentier","a trail"],["le sommet","the summit"],["le parc national","national park"],["la location de matériel","equipment rental"],["être dépaysé(e)","to feel a change of scene"]])

M[1] = dict(
o="Bonjour madame / monsieur. Je viens d'arriver dans le quartier et j'aimerais m'inscrire dans un club de sport. Pourriez-vous me renseigner sur vos activités ?",
q=[
["Quels sports est-ce que vous proposez ?","Which sports do you offer?","Quels + est-ce que"],
["Est-ce qu'il y a des cours collectifs, ou seulement l'accès à la salle ?","Are there group classes, or just gym access?","Est-ce que … ou"],
["Quels sont vos horaires d'ouverture, en semaine et le week-end ?","What are your opening hours on weekdays and weekends?","Quels sont"],
["Combien coûte l'abonnement mensuel, et existe-t-il un tarif annuel ?","How much is the monthly membership, and is there an annual rate?","Combien + inversion"],
["Proposez-vous des réductions pour les étudiants ou les couples ?","Do you offer discounts for students or couples?","Inversion simple"],
["Faut-il un certificat médical pour s'inscrire ?","Do you need a medical certificate to join?","Inversion (faut-il)"],
["Les cours sont-ils adaptés aux débutants ?","Are the classes suitable for beginners?","Inversion complexe"],
["Est-ce que je pourrais faire une séance d'essai avant de m'engager ?","Could I do a trial session before committing?","Conditionnel de politesse + avant de"],
["Que dois-je apporter pour la première séance ?","What should I bring to the first session?","Que + inversion"]],
r=["D'accord, c'est assez flexible.","C'est un peu cher, mais ça vaut la peine.","Parfait, c'est exactement ce que je cherchais."],
c="Merci beaucoup pour toutes ces informations. Je vais réfléchir et je reviendrai sûrement samedi pour la séance d'essai. Bonne journée !",
w=[["s'inscrire","to sign up"],["l'abonnement","membership"],["un cours collectif","a group class"],["une séance d'essai","a trial session"],["les horaires d'ouverture","opening hours"],["le tarif réduit","reduced rate"],["un certificat médical","medical certificate"],["le vestiaire","changing room"]])

M[10] = dict(
o="Bonjour ! J'ai vu l'affiche du nouveau centre culturel et je suis très curieux / curieuse de savoir ce que vous proposez. Pourrais-je vous poser quelques questions ?",
q=[
["Quels types d'activités est-ce que le centre propose ?","What kinds of activities does the centre offer?","Quels types de + est-ce que"],
["Y a-t-il des ateliers pour adultes, ou seulement pour les enfants ?","Are there workshops for adults, or only for children?","Y a-t-il + ou"],
["Quand ont lieu les cours : en journée ou le soir ?","When do the classes take place: daytime or evening?","Quand + inversion"],
["Combien coûte un atelier, et peut-on payer à la séance ?","How much is a workshop, and can you pay per session?","Combien + inversion (peut-on)"],
["Est-ce qu'il faut réserver à l'avance ?","Do you need to book in advance?","Est-ce que"],
["Organisez-vous aussi des concerts ou des expositions ?","Do you also organise concerts or exhibitions?","Inversion simple"],
["Les activités sont-elles accessibles aux personnes qui ne parlent pas encore bien français ?","Are activities accessible to people who don't speak French well yet?","Inversion complexe + relative (qui)"],
["Pourriez-vous m'indiquer comment on peut devenir membre ?","Could you tell me how one can become a member?","Question indirecte (comment)"],
["Est-ce que vous cherchez des bénévoles ?","Are you looking for volunteers?","Est-ce que"]],
r=["Oh, ça a l'air passionnant !","C'est très abordable.","C'est une excellente idée pour rencontrer du monde."],
c="Merci beaucoup ! Je vais prendre le programme et m'inscrire en ligne ce soir. À bientôt !",
w=[["un centre culturel","a cultural centre"],["un atelier","a workshop"],["une exposition","an exhibition"],["le programme","the schedule"],["devenir membre","to become a member"],["un(e) bénévole","a volunteer"],["payer à la séance","to pay per session"],["une carte de membre","membership card"]])

M[13] = dict(
o="Bonjour ! Je voudrais apprendre à jouer d'un instrument depuis longtemps, et enfin je me lance ! Pourriez-vous me présenter ce que propose votre école ?",
q=[
["Quels instruments est-ce qu'on peut apprendre chez vous ?","Which instruments can one learn here?","Quels + est-ce que"],
["Les cours sont-ils individuels ou en groupe ?","Are lessons individual or in groups?","Inversion complexe + ou"],
["À partir de quel âge accepte-t-on les élèves ? Est-ce que c'est possible de commencer à trente-cinq ans ?","From what age do you take students? Is it possible to start at thirty-five?","Préposition + quel + inversion"],
["Combien de temps dure un cours, et combien coûte-t-il ?","How long does a lesson last, and how much does it cost?","Combien + inversion (coûte-t-il)"],
["Faut-il acheter son propre instrument, ou peut-on en louer un ?","Do you need to buy your own instrument, or can you rent one?","Inversion + ou + en"],
["Quels sont les horaires possibles en semaine après le travail ?","What times are possible on weekdays after work?","Quels sont"],
["Est-ce que vous enseignez aussi le solfège ?","Do you also teach music theory?","Est-ce que"],
["Que se passe-t-il si je dois annuler un cours ?","What happens if I have to cancel a lesson?","Que + inversion + si"],
["Serait-il possible d'assister à un cours avant de m'inscrire ?","Would it be possible to sit in on a lesson before signing up?","Conditionnel + inversion"]],
r=["Ah, c'est rassurant.","Le piano me tente beaucoup.","D'accord, je comprends."],
c="Merci pour votre patience et toutes ces explications. Je reviendrai jeudi pour le cours d'essai. Au revoir !",
w=[["jouer de + instrument","to play (an instrument)"],["un cours particulier","a private lesson"],["le solfège","music theory"],["louer un instrument","to rent an instrument"],["un(e) débutant(e)","a beginner"],["le professeur de piano","piano teacher"],["un cours d'essai","a trial lesson"],["s'exercer","to practise"]])

M[5] = dict(
o="Bonjour madame / monsieur. C'est ma première visite dans votre ville et je ne connais pas du tout le réseau de transport. Pourriez-vous m'aider à m'y retrouver ?",
q=[
["Quels moyens de transport y a-t-il en ville : métro, bus, tramway ?","What transport is there in the city: metro, bus, tram?","Quels + y a-t-il"],
["Combien coûte un billet simple, et existe-t-il des cartes pour plusieurs jours ?","How much is a single ticket, and are there multi-day passes?","Combien + inversion"],
["Où est-ce que je peux acheter les titres de transport ?","Where can I buy tickets?","Où est-ce que"],
["Le même billet est-il valable dans le bus et dans le métro ?","Is the same ticket valid on the bus and the metro?","Inversion complexe"],
["Jusqu'à quelle heure le métro circule-t-il le soir ?","Until what time does the metro run in the evening?","Jusqu'à quelle heure + inversion complexe"],
["Y a-t-il une navette pour aller à l'aéroport ?","Is there a shuttle to the airport?","Y a-t-il"],
["Est-ce qu'il existe une application pour suivre les horaires en temps réel ?","Is there an app to follow timetables in real time?","Est-ce que"],
["Pourriez-vous me dire comment aller au musée des Beaux-Arts depuis ici ?","Could you tell me how to get to the Fine Arts Museum from here?","Question indirecte (comment)"],
["Que dois-je faire si je perds ma carte ?","What should I do if I lose my card?","Que + inversion + si"]],
r=["Ah, c'est pratique.","D'accord, je n'aurais pas deviné.","Parfait, merci."],
c="Merci beaucoup pour votre aide, je me sens déjà moins perdu(e). Bonne journée !",
w=[["le réseau de transport","transport network"],["un titre de transport","a ticket / pass"],["un billet simple","single ticket"],["une carte hebdomadaire","weekly pass"],["la correspondance","connection / transfer"],["la navette","shuttle"],["en temps réel","in real time"],["valider son billet","to validate one's ticket"]])

M[8] = dict(
o="Bonsoir ! Je suis votre nouveau voisin / nouvelle voisine du deuxième. Comme je viens d'arriver dans le quartier, j'aimerais avoir quelques conseils, si vous avez deux minutes.",
q=[
["Depuis combien de temps vivez-vous dans le quartier ?","How long have you lived in the area?","Depuis combien de temps + inversion"],
["Y a-t-il une bonne école primaire près d'ici ? J'ai une fille de sept ans.","Is there a good primary school near here? I have a seven-year-old daughter.","Y a-t-il"],
["Où est-ce que vous faites vos courses d'habitude ?","Where do you usually do your shopping?","Où est-ce que"],
["Est-ce qu'il y a un marché, et quel jour a-t-il lieu ?","Is there a market, and on which day is it held?","Est-ce que + quel + inversion"],
["Quelles activités le quartier propose-t-il pour les enfants ?","What activities does the area offer for children?","Quelles + inversion complexe"],
["Connaissez-vous un bon médecin de famille qui accepte de nouveaux patients ?","Do you know a good family doctor who's taking new patients?","Inversion + relative (qui)"],
["Le quartier est-il calme le soir ?","Is the area quiet in the evening?","Inversion complexe"],
["Où se trouve la bibliothèque la plus proche ?","Where is the nearest library?","Où + inversion"],
["Si vous deviez me recommander un seul endroit, lequel choisiriez-vous ?","If you had to recommend one place, which would you choose?","Si + imparfait → conditionnel + lequel"]],
r=["Formidable, c'est tout près !","Je ne savais pas, merci.","Ça a l'air très vivant comme quartier."],
c="Merci mille fois. Passez prendre un café un de ces jours, ça me ferait plaisir ! Bonne soirée.",
w=[["le quartier","neighbourhood"],["une école primaire","primary school"],["faire ses courses","to do the shopping"],["un marché","a market"],["un médecin de famille","family doctor"],["la bibliothèque","library"],["un parc","a park"],["les commerces de proximité","local shops"]])

M[14] = dict(
o="Bonjour. Je dois louer une voiture pour un week-end à la campagne avec ma famille. Pourriez-vous me présenter vos offres ?",
q=[
["Quels types de véhicules avez-vous de disponible pour ce week-end ?","What types of vehicles do you have available this weekend?","Quels types de + inversion"],
["Quelle voiture me conseilleriez-vous pour quatre personnes avec des bagages ?","Which car would you recommend for four people with luggage?","Quel + conditionnel"],
["Combien coûte la location pour trois jours, assurance comprise ?","How much is a three-day rental, insurance included?","Combien + inversion"],
["Le kilométrage est-il illimité ?","Is mileage unlimited?","Inversion complexe"],
["Est-ce que je peux rendre la voiture dans une autre agence ?","Can I return the car to another branch?","Est-ce que"],
["Faut-il laisser une caution, et de quel montant ?","Do I need to leave a deposit, and how much?","Inversion + préposition + quel"],
["Quelles options proposez-vous : siège enfant, GPS, deuxième conducteur ?","What options do you offer: child seat, GPS, second driver?","Quelles + inversion"],
["Mon permis de conduire étranger est-il accepté ?","Is my foreign driving licence accepted?","Inversion complexe"],
["Que se passe-t-il si la voiture tombe en panne pendant le trajet ?","What happens if the car breaks down on the way?","Que + inversion + si"]],
r=["Ça me semble raisonnable.","Ah, c'est important à savoir.","D'accord, je préfère prendre l'assurance complète."],
c="Merci, c'est très clair. Je vais réserver la familiale pour vendredi matin. Bonne journée !",
w=[["louer une voiture","to rent a car"],["la caution","deposit"],["le kilométrage illimité","unlimited mileage"],["le permis de conduire","driving licence"],["l'assurance tous risques","comprehensive insurance"],["un siège enfant","child seat"],["faire le plein","to fill up the tank"],["tomber en panne","to break down"]])

M[25] = dict(
o="Bonjour ! J'ai vu l'affiche dans le hall pour la fête des voisins. Quelle bonne idée ! J'aimerais beaucoup participer, mais j'ai quelques questions.",
q=[
["Où est-ce que la fête aura lieu exactement ?","Where exactly will the party take place?","Où est-ce que + futur"],
["À quelle heure commence-t-elle, et jusqu'à quand dure-t-elle ?","What time does it start, and how long does it last?","À quelle heure + inversion"],
["Que faut-il apporter : un plat salé, un dessert, des boissons ?","What should we bring: a savoury dish, dessert, drinks?","Que + inversion (faut-il)"],
["Est-ce que les enfants sont les bienvenus ?","Are children welcome?","Est-ce que"],
["Combien de personnes attendez-vous à peu près ?","Roughly how many people are you expecting?","Combien de + inversion"],
["Y aura-t-il de la musique ou des jeux ?","Will there be music or games?","Inversion au futur (y aura-t-il)"],
["Que ferons-nous s'il pleut ?","What will we do if it rains?","Que + futur + si"],
["Avez-vous besoin d'aide pour installer les tables ou ranger après ?","Do you need help setting up the tables or tidying up afterwards?","Inversion simple"],
["Faut-il s'inscrire quelque part pour qu'on sache combien nous serons ?","Do we need to sign up somewhere so you know how many we'll be?","Inversion + pour que + subjonctif"]],
r=["Super, j'ai hâte !","Bonne idée, je ferai une tarte.","Ah, c'est très bien organisé."],
c="Merci beaucoup ! Comptez sur moi samedi, et je viendrai un peu plus tôt pour vous aider. À samedi !",
w=[["la fête des voisins","neighbours' party"],["avoir lieu","to take place"],["un plat salé / sucré","a savoury / sweet dish"],["un buffet partagé","potluck"],["la cour de l'immeuble","building courtyard"],["installer / ranger","to set up / tidy up"],["s'inscrire","to sign up"],["en cas de pluie","in case of rain"]])

M[29] = dict(
o="Bonjour ! Vous savez, je voudrais organiser une petite fête entre voisins pour que tout le monde fasse connaissance. Comme vous habitez ici depuis longtemps, j'aimerais avoir votre avis.",
q=[
["À votre avis, quel serait le meilleur endroit : la cour, le parc, une salle commune ?","In your opinion, what would be the best place: courtyard, park, common room?","Quel + conditionnel + choix"],
["Quel jour conviendrait le mieux aux habitants ?","Which day would suit residents best?","Quel + conditionnel"],
["Qui devrais-je inviter, seulement l'immeuble ou toute la rue ?","Who should I invite, just the building or the whole street?","Qui + conditionnel + inversion"],
["Faut-il demander une autorisation à la mairie ou au syndic ?","Do I need permission from the city or the building management?","Inversion (faut-il) + ou"],
["Pour le repas, vaut-il mieux que chacun apporte un plat ?","For the food, is it better for everyone to bring a dish?","Vaut-il mieux que + subjonctif"],
["Quel genre de musique plairait à tout le monde, d'après vous ?","What kind of music would everyone like, in your view?","Quel genre de + conditionnel"],
["Est-ce que vous connaissez des voisins qui pourraient m'aider ?","Do you know any neighbours who could help me?","Est-ce que + relative (qui)"],
["Comment pourrais-je prévenir tout le monde sans oublier personne ?","How could I let everyone know without forgetting anyone?","Comment + conditionnel + sans"],
["Y a-t-il des choses à éviter, par exemple à cause du bruit ?","Are there things to avoid, for example because of noise?","Y a-t-il"]],
r=["Vous avez raison, je n'y avais pas pensé.","Excellente idée !","D'accord, je vais m'en occuper."],
c="Merci pour vos précieux conseils. Je vous tiens au courant, et j'espère vraiment vous voir à la fête !",
w=[["faire connaissance","to get to know each other"],["une salle commune","a common room"],["le syndic","building management"],["la mairie","city hall"],["une autorisation","permission"],["prévenir","to let (someone) know"],["une affiche","a poster"],["le tapage nocturne","night-time noise"]])

M[35] = dict(
o="Salut ! Tu m'as dit que tu étais bénévole dans une association qui distribue des repas aux sans-abri. Ça me touche beaucoup et j'aimerais m'engager aussi. Je peux te poser quelques questions ?",
q=[
["Comment fonctionne l'association, concrètement ?","How does the association work, in practice?","Comment + inversion"],
["Depuis combien de temps es-tu bénévole ?","How long have you been a volunteer?","Depuis combien de temps + inversion avec tu"],
["Qu'est-ce que les bénévoles font exactement : cuisiner, distribuer, discuter avec les gens ?","What exactly do volunteers do: cook, hand out food, talk with people?","Qu'est-ce que"],
["Faut-il avoir de l'expérience ou suivre une formation ?","Do you need experience or training?","Inversion (faut-il) + ou"],
["Combien d'heures par semaine est-ce qu'il faut donner ?","How many hours per week do you need to give?","Combien de + est-ce que"],
["Est-ce que je pourrais venir seulement le week-end, à cause de mon travail ?","Could I come only at weekends, because of my job?","Conditionnel + à cause de"],
["Y a-t-il des conditions, un âge minimum ou une vérification d'antécédents ?","Are there conditions, a minimum age or a background check?","Y a-t-il"],
["Qu'est-ce qui est le plus difficile, selon toi ?","What's the hardest part, in your view?","Qu'est-ce qui"],
["À qui devrais-je m'adresser pour m'inscrire ?","Who should I contact to sign up?","Préposition + qui + conditionnel"]],
r=["C'est vraiment admirable.","Je comprends, ça doit être émouvant.","Ça me motive encore plus."],
c="Merci de m'avoir expliqué tout ça. Tu peux me donner le numéro de la responsable ? J'aimerais commencer le mois prochain.",
w=[["un(e) bénévole","a volunteer"],["une association","a charity / non-profit"],["les sans-abri","homeless people"],["distribuer des repas","to hand out meals"],["s'engager","to get involved"],["une formation","training"],["la vérification des antécédents","background check"],["le/la responsable","the person in charge"]])

M[2] = dict(
o="Bonsoir ! Oui, bien sûr, je veux bien garder votre enfant samedi soir. Pour que tout se passe bien, j'aimerais juste vous poser quelques questions.",
q=[
["Quel âge a votre enfant, et comment s'appelle-t-il / elle ?","How old is your child, and what's their name?","Quel + inversion"],
["À quelle heure partez-vous, et vers quelle heure pensez-vous rentrer ?","What time are you leaving, and around when do you expect to be back?","À quelle heure + inversion"],
["Est-ce qu'il / elle aura déjà mangé, ou dois-je préparer le dîner ?","Will they have eaten already, or should I make dinner?","Est-ce que + futur antérieur + ou"],
["A-t-il / elle des allergies ou des médicaments à prendre ?","Do they have allergies or medicine to take?","Inversion complexe"],
["À quelle heure se couche-t-il / elle d'habitude ?","What time do they usually go to bed?","À quelle heure + inversion pronominale"],
["A-t-il / elle le droit de regarder la télévision ou une tablette ?","Are they allowed to watch TV or a tablet?","Inversion (a-t-il le droit de)"],
["Que dois-je faire s'il / si elle se réveille et pleure ?","What should I do if they wake up and cry?","Que + inversion + si"],
["Pourriez-vous me laisser votre numéro et celui d'une personne à contacter en cas d'urgence ?","Could you leave your number and an emergency contact's?","Conditionnel de politesse + celui de"],
["Y a-t-il quelque chose qu'il / elle aime particulièrement, une histoire ou un jeu ?","Is there something they particularly like, a story or a game?","Y a-t-il + relative (que)"]],
r=["D'accord, c'est noté.","Ne vous inquiétez pas, je ferai attention.","Il / Elle a l'air adorable."],
c="Parfait, je crois que j'ai tout ce qu'il me faut. Passez une excellente soirée, et à samedi !",
w=[["garder un enfant","to babysit"],["le/la baby-sitter","babysitter"],["se coucher","to go to bed"],["une allergie","an allergy"],["en cas d'urgence","in an emergency"],["le doudou","comfort toy"],["lire une histoire","to read a story"],["le numéro d'urgence","emergency number"]])

M[6] = dict(
o="Bien sûr que je peux garder ton chat pendant tes vacances, avec plaisir ! Mais je n'ai jamais eu d'animal, alors j'ai besoin de quelques détails.",
q=[
["Tu pars combien de temps exactement ?","How long exactly are you going away?","Intonation + combien"],
["Qu'est-ce qu'il mange, et combien de fois par jour ?","What does it eat, and how many times a day?","Qu'est-ce que + combien de"],
["Est-ce qu'il a le droit de sortir, ou reste-t-il toujours à l'intérieur ?","Is it allowed out, or does it always stay inside?","Est-ce que + ou + inversion"],
["Où est-ce que je trouverai sa nourriture et sa litière ?","Where will I find its food and litter?","Où est-ce que + futur"],
["À quelle fréquence faut-il changer la litière ?","How often does the litter need changing?","À quelle fréquence + inversion"],
["Prend-il des médicaments ou a-t-il besoin de soins particuliers ?","Does it take medicine or need special care?","Inversion complexe"],
["Comment réagit-il avec les inconnus ? Est-ce qu'il risque de se cacher ?","How does it react to strangers? Is it likely to hide?","Comment + inversion"],
["Qui dois-je appeler s'il tombe malade : as-tu un vétérinaire ?","Who should I call if it gets sick: do you have a vet?","Qui + inversion + si"],
["Veux-tu que je t'envoie des photos pendant ton absence ?","Do you want me to send you photos while you're away?","Vouloir que + subjonctif"]],
r=["Ah, il a son caractère !","D'accord, je noterai tout.","Ne t'inquiète pas, il sera entre de bonnes mains."],
c="Super, je m'occupe de tout. Profite bien de tes vacances, et laisse-moi tes clés vendredi !",
w=[["garder un animal","to look after a pet"],["la litière","cat litter"],["les croquettes","dry pet food"],["la gamelle","bowl"],["le vétérinaire","vet"],["les soins","care"],["pendant ton absence","while you're away"],["se cacher","to hide"]])

M[15] = dict(
o="Pas de problème, je peux surveiller ton appartement pendant tes vacances. Pour bien faire les choses, j'ai quelques questions à te poser.",
q=[
["Tu pars quand, et tu reviens quel jour ?","When are you leaving, and what day are you back?","Intonation (familier)"],
["Combien de fois par semaine veux-tu que je passe ?","How many times a week do you want me to come by?","Combien de + vouloir que + subjonctif"],
["Est-ce qu'il faut arroser les plantes, et si oui, combien d'eau faut-il leur donner ?","Do the plants need watering, and if so, how much water?","Est-ce que + si oui + inversion"],
["Que dois-je faire du courrier : le garder ou te l'envoyer ?","What should I do with the mail: keep it or send it to you?","Que + inversion + choix"],
["Y a-t-il une alarme ? Comment est-ce qu'elle fonctionne ?","Is there an alarm? How does it work?","Y a-t-il + comment est-ce que"],
["Faut-il ouvrir les volets ou allumer une lumière pour faire croire qu'il y a quelqu'un ?","Should I open the shutters or turn on a light to make it look occupied?","Inversion (faut-il) + pour + infinitif"],
["Qui dois-je contacter en cas de fuite ou de panne ?","Who should I contact if there's a leak or breakdown?","Qui + inversion"],
["As-tu laissé un double des clés à quelqu'un d'autre ?","Have you left a spare key with anyone else?","Inversion au passé composé"],
["Y a-t-il quelque chose que je ne dois surtout pas toucher ?","Is there anything I absolutely mustn't touch?","Y a-t-il + relative (que)"]],
r=["Entendu.","D'accord, c'est simple.","Compte sur moi."],
c="Parfait, tu peux partir l'esprit tranquille. Je t'envoie un message après chaque passage. Bon voyage !",
w=[["surveiller","to keep an eye on"],["arroser les plantes","to water the plants"],["le courrier","mail"],["les volets","shutters"],["un double des clés","spare key"],["une panne","a breakdown"],["l'alarme","alarm"],["l'esprit tranquille","with peace of mind"]])

M[12] = dict(
o="Salut ! Tu sais que j'ai le projet d'immigrer au Québec, moi aussi. Comme tu y vis depuis deux ans, j'aimerais beaucoup connaître ton expérience.",
q=[
["Qu'est-ce qui a le plus changé dans tes habitudes depuis ton arrivée ?","What has changed most in your habits since you arrived?","Qu'est-ce qui + depuis"],
["Combien de temps as-tu mis à trouver un travail ?","How long did it take you to find work?","Combien de temps + inversion"],
["Est-ce que tes diplômes ont été reconnus facilement ?","Were your qualifications recognised easily?","Est-ce que + passif"],
["Comment as-tu vécu ton premier hiver ?","How did you cope with your first winter?","Comment + inversion"],
["As-tu eu du mal à comprendre l'accent québécois au début ?","Did you find the Québec accent hard to understand at first?","Inversion + avoir du mal à"],
["Quelles démarches faut-il faire en priorité en arrivant ?","What steps should you take first when you arrive?","Quelles + inversion + gérondif"],
["Est-ce que tu t'es fait des amis facilement ?","Did you make friends easily?","Est-ce que + verbe pronominal"],
["Qu'est-ce qui te manque le plus de ton pays d'origine ?","What do you miss most about your home country?","Qu'est-ce qui + manquer"],
["Si c'était à refaire, ferais-tu les choses autrement ?","If you had to do it again, would you do things differently?","Si + imparfait → conditionnel"]],
r=["Ça ne m'étonne pas.","Ah bon ? Je pensais que c'était plus simple.","C'est encourageant, merci."],
c="Merci pour ta franchise, ça m'aide vraiment à me préparer. Je te tiendrai au courant de mon dossier !",
w=[["immigrer / s'expatrier","to immigrate / move abroad"],["s'adapter","to adapt"],["la reconnaissance des diplômes","recognition of qualifications"],["les démarches","formalities"],["l'accent québécois","Québec accent"],["le mal du pays","homesickness"],["s'intégrer","to fit in"],["le pays d'origine","home country"]])

M[30] = dict(
o="Bonjour ! Je viens d'emménager dans la ville et, pour être honnête, je ne connais encore personne. Vous êtes ici depuis longtemps, alors j'aimerais vous demander conseil.",
q=[
["Où est-ce que les gens se retrouvent dans le quartier ?","Where do people get together in the area?","Où est-ce que"],
["Y a-t-il des associations ou des clubs que vous me recommanderiez ?","Are there associations or clubs you'd recommend?","Y a-t-il + relative + conditionnel"],
["Connaissez-vous des activités pour les nouveaux arrivants ?","Do you know any activities for newcomers?","Inversion simple"],
["Est-ce que le bénévolat serait un bon moyen de rencontrer du monde ?","Would volunteering be a good way to meet people?","Est-ce que + conditionnel"],
["Quels sports se pratiquent en équipe par ici ?","Which team sports are played around here?","Quels + verbe pronominal"],
["Comment les gens d'ici réagissent-ils quand on les invite chez soi ?","How do people here react when you invite them home?","Comment + inversion complexe"],
["Existe-t-il des cafés de conversation ou des soirées d'échange linguistique ?","Are there conversation cafés or language exchange evenings?","Inversion (existe-t-il)"],
["Qu'avez-vous fait, vous, pour vous faire des amis ici ?","What did you do yourself to make friends here?","Que + inversion au passé"],
["Accepteriez-vous de m'accompagner une fois, pour me présenter à quelques personnes ?","Would you be willing to come with me once, to introduce me to a few people?","Conditionnel de politesse"]],
r=["C'est une excellente idée.","Je n'y avais pas pensé.","Ça me rassure beaucoup."],
c="Merci, vous êtes très gentil(le). Je vais essayer le café de conversation jeudi. Bonne journée !",
w=[["faire des rencontres","to meet people"],["un nouvel arrivant","a newcomer"],["le bénévolat","volunteering"],["un échange linguistique","language exchange"],["un centre communautaire","community centre"],["se faire des amis","to make friends"],["s'intégrer","to fit in"],["sortir de sa zone de confort","to step out of one's comfort zone"]])

M[51] = dict(
o="Salut ! Je vais bientôt partir étudier à Toronto, et comme tu y es depuis un an, j'aimerais que tu me parles de la vie étudiante là-bas.",
q=[
["Comment se passent les cours à l'université ? Est-ce très différent d'ici ?","How are classes at university? Is it very different from here?","Comment + inversion + est-ce"],
["Combien d'heures de cours as-tu par semaine ?","How many hours of class do you have per week?","Combien de + inversion avec tu"],
["Les professeurs sont-ils facilement disponibles ?","Are professors easily available?","Inversion complexe"],
["Est-ce qu'il existe des associations pour les étudiants étrangers ?","Are there associations for international students?","Est-ce que + il existe"],
["Où est-ce que tu habites : en résidence ou en colocation ?","Where do you live: residence or flat-share?","Où est-ce que + choix"],
["Combien faut-il prévoir par mois pour vivre correctement ?","How much should one budget per month to live decently?","Combien + inversion (faut-il)"],
["Peut-on travailler à temps partiel pendant les études ?","Can you work part-time while studying?","Inversion (peut-on)"],
["Qu'est-ce qui t'a le plus surpris(e) en arrivant ?","What surprised you most when you arrived?","Qu'est-ce qui + gérondif"],
["Si tu avais un conseil à me donner avant mon départ, lequel serait-ce ?","If you had one piece of advice before I leave, what would it be?","Si + imparfait → conditionnel + lequel"]],
r=["Ah, c'est bien plus cher qu'ici !","C'est rassurant à savoir.","Super, je vais me renseigner."],
c="Merci beaucoup, ça me donne une idée beaucoup plus claire. On se retrouve à Toronto en septembre !",
w=[["la vie étudiante","student life"],["une résidence universitaire","student residence"],["les frais de scolarité","tuition fees"],["un étudiant étranger","international student"],["travailler à temps partiel","to work part-time"],["le coût de la vie","cost of living"],["une association étudiante","student association"],["un permis d'études","study permit"]])

json.dump(M, open(__import__('os').path.join(__import__('os').path.dirname(__file__), '../../content/tcf/s2-models.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(M), sum(len(m['q']) for m in M.values()))
