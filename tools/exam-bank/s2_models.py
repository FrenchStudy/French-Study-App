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

# ---- Batch 2 (5 Dec 2026): the next 22 most frequent questions ----
def add(n, o, q, r, c, w):
    M[n] = dict(o=o, q=[x.split(' | ') for x in q], r=r, c=c, w=[x.split(' | ') for x in w])

add(16, "Salut ! Bien sûr que je viens t'aider samedi pour le déménagement. Pour qu'on soit efficaces, j'ai besoin de quelques précisions.",
["On commence à quelle heure, et tu penses qu'on aura fini vers quelle heure ? | What time do we start, and when do you think we'll finish? | Intonation + quelle heure",
 "Quelle est l'adresse exacte du nouvel appartement ? | What's the exact address of the new flat? | Quelle est",
 "As-tu loué un camion, ou est-ce qu'on fait tout avec nos voitures ? | Have you rented a van, or are we using our cars? | Inversion + ou + est-ce que",
 "Combien de personnes viendront aider ? | How many people will come to help? | Combien de + futur",
 "Est-ce que les cartons sont déjà prêts, ou faudra-t-il emballer sur place ? | Are the boxes ready, or will we need to pack there? | Est-ce que + ou + inversion au futur",
 "Y a-t-il un ascenseur dans le nouvel immeuble ? | Is there a lift in the new building? | Y a-t-il",
 "Que dois-je apporter : des gants, un diable, du ruban adhésif ? | What should I bring: gloves, a dolly, tape? | Que + inversion",
 "Où est-ce qu'on pourra se garer pour décharger ? | Where will we be able to park to unload? | Où est-ce que + futur",
 "Veux-tu que je m'occupe du repas de midi pour tout le monde ? | Do you want me to take care of lunch for everyone? | Vouloir que + subjonctif"],
["Ça marche !","Pas de souci, je m'en charge.","Bonne idée, ça ira plus vite."],
"Parfait, je serai là à huit heures pile avec mes gants. Ne t'inquiète pas, tout va bien se passer !",
["déménager | to move house","un carton | a cardboard box","louer un camion | to rent a van","emballer | to pack","décharger | to unload","un diable | hand truck / dolly","le ruban adhésif | packing tape","les meubles | furniture"])

add(17, "Salut ! J'ai enfin décroché un entretien d'embauche la semaine prochaine, mais je suis un peu stressé(e). Comme tu as de l'expérience, j'aimerais beaucoup avoir tes conseils.",
["Comment est-ce que je devrais me préparer, d'après toi ? | How should I prepare, in your view? | Comment est-ce que + conditionnel",
 "Quelles questions les recruteurs posent-ils le plus souvent au Canada ? | What questions do recruiters ask most often in Canada? | Quelles + inversion complexe",
 "Comment faut-il s'habiller : en costume ou de façon plus décontractée ? | How should one dress: suit or more casual? | Comment + inversion + choix",
 "Est-ce que je dois me renseigner sur l'entreprise avant ? | Should I research the company beforehand? | Est-ce que",
 "Combien de temps à l'avance vaut-il mieux arriver ? | How early is it best to arrive? | Combien de temps + inversion",
 "Que faut-il répondre quand on nous demande nos défauts ? | What should you say when asked about your weaknesses? | Que + inversion + quand",
 "Est-il bien vu de parler du salaire dès le premier entretien ? | Is it acceptable to talk about salary in the first interview? | Est-il + adjectif",
 "Faut-il envoyer un message de remerciement après l'entretien ? | Should you send a thank-you note after the interview? | Inversion (faut-il)",
 "Si tu étais à ma place, qu'est-ce que tu ferais la veille ? | If you were me, what would you do the day before? | Si + imparfait → conditionnel"],
["Ah, je n'y avais pas pensé.","C'est un très bon conseil.","Ça me rassure un peu."],
"Merci mille fois, je me sens déjà plus confiant(e). Je te raconterai comment ça s'est passé !",
["un entretien d'embauche | job interview","un recruteur | recruiter","le CV | résumé","une lettre de motivation | cover letter","les qualités et les défauts | strengths and weaknesses","se renseigner sur | to research","une tenue professionnelle | professional outfit","décrocher un poste | to land a job"])

add(18, "Salut ! J'ai appris que tu partais vivre à l'étranger et que tu vendais une partie de tes affaires. Je viens d'emménager, alors ça m'intéresse beaucoup.",
["Qu'est-ce que tu vends exactement ? | What exactly are you selling? | Qu'est-ce que",
 "Est-ce que tu vends aussi des meubles, comme le canapé ou la table ? | Are you also selling furniture, like the sofa or the table? | Est-ce que",
 "Combien en veux-tu, du canapé ? | How much do you want for the sofa? | Combien + en + inversion",
 "Depuis combien de temps l'as-tu, et est-il en bon état ? | How long have you had it, and is it in good condition? | Depuis combien de temps + inversion",
 "Pourrais-tu me faire un prix si je prends plusieurs objets ? | Could you give me a deal if I take several things? | Conditionnel + si",
 "Est-ce que tu vends aussi de l'électroménager, un micro-ondes par exemple ? | Are you selling appliances too, a microwave for instance? | Est-ce que",
 "Quand est-ce que je pourrais passer les voir ? | When could I come and see them? | Quand est-ce que + conditionnel",
 "Comment pourrais-je transporter les meubles ? Tu connais quelqu'un avec une camionnette ? | How could I move the furniture? Do you know someone with a van? | Comment + conditionnel",
 "Jusqu'à quand dois-je me décider avant que tu mettes tout en ligne ? | Until when do I have to decide before you put everything online? | Jusqu'à quand + avant que + subjonctif"],
["C'est vraiment un bon prix.","Ah, dommage, il est déjà vendu.","Je le prends !"],
"Super, je passe jeudi soir. Et bonne chance pour ta nouvelle vie à l'étranger, tu vas me manquer !",
["vendre ses affaires | to sell one's things","un canapé | sofa","en bon état | in good condition","d'occasion | second-hand","l'électroménager | household appliances","faire un prix | to give a discount","une camionnette | small van","mettre en ligne | to post online"])

add(19, "Salut ! Ça y est, je suis à Ottawa. Je pense me déplacer à vélo, mais avant de me lancer, j'aimerais avoir ton avis puisque tu habites ici.",
["Est-ce que c'est pratique de circuler à vélo à Ottawa ? | Is it practical to get around Ottawa by bike? | Est-ce que",
 "Y a-t-il beaucoup de pistes cyclables, et sont-elles sûres ? | Are there many cycle lanes, and are they safe? | Y a-t-il + inversion",
 "Vaut-il mieux acheter un vélo ou en louer un au début ? | Is it better to buy a bike or rent one at first? | Vaut-il mieux + ou",
 "Combien coûte un vélo d'occasion correct, à peu près ? | Roughly how much is a decent second-hand bike? | Combien + inversion",
 "Où pourrais-je trouver un système de vélos en libre-service ? | Where could I find a bike-share system? | Où + conditionnel + inversion",
 "Quel équipement est indispensable : casque, lumières, cadenas ? | What equipment is essential: helmet, lights, lock? | Quel + choix",
 "Peut-on prendre le vélo dans le bus ou le train léger ? | Can you take a bike on the bus or light rail? | Inversion (peut-on)",
 "Que fais-tu en hiver ? Est-ce qu'on peut rouler quand il neige ? | What do you do in winter? Can you ride when it snows? | Que + inversion + est-ce que",
 "Les vols de vélos sont-ils fréquents ? | Are bike thefts common? | Inversion complexe"],
["Ah, c'est encourageant.","Je n'imaginais pas qu'il y en avait autant.","Bon à savoir, merci."],
"Merci, tu m'as convaincu(e) ! Je vais commencer par louer un vélo ce week-end. On pourrait faire une balade ensemble ?",
["une piste cyclable | cycle lane","le vélo en libre-service | bike-share","un casque | helmet","un cadenas | bike lock","louer un vélo | to rent a bike","se déplacer | to get around","le train léger | light rail","un vol | a theft"])

add(21, "Bonjour madame / monsieur. Je voudrais organiser une sortie au musée avec ma famille ce week-end : nous sommes deux adultes et trois enfants. J'aurais quelques questions.",
["Quelles expositions sont présentées en ce moment ? | What exhibitions are on at the moment? | Quelles + être",
 "Y a-t-il des activités ou des visites adaptées aux enfants ? | Are there activities or tours suited to children? | Y a-t-il",
 "Quels sont vos horaires d'ouverture le samedi ? | What are your Saturday opening hours? | Quels sont",
 "Combien coûte l'entrée, et existe-t-il un tarif famille ? | How much is entry, and is there a family rate? | Combien + inversion",
 "Faut-il réserver à l'avance, ou peut-on acheter les billets sur place ? | Do we need to book, or can we buy tickets there? | Inversion + ou",
 "Est-ce qu'il y a un endroit pour manger, une cafétéria ou un espace pique-nique ? | Is there somewhere to eat, a café or picnic area? | Est-ce que",
 "Le musée est-il accessible avec une poussette ? | Is the museum accessible with a stroller? | Inversion complexe",
 "Combien de temps faut-il compter pour la visite ? | How long should we plan for the visit? | Combien de temps + inversion",
 "Pourriez-vous me dire s'il y a un parking à proximité ? | Could you tell me if there's parking nearby? | Question indirecte (si)"],
["Les enfants vont adorer !","C'est très raisonnable.","Parfait, merci."],
"Merci beaucoup pour ces renseignements. Je vais réserver en ligne pour samedi matin. Bonne journée !",
["une sortie familiale | family outing","une exposition | exhibition","une visite guidée | guided tour","un tarif famille | family rate","une poussette | stroller","le vestiaire | cloakroom","un audioguide | audio guide","la boutique du musée | museum shop"])

add(22, "Salut ! Comme je viens d'arriver dans l'entreprise, je me sens encore un peu perdu(e). Tu as l'air de bien connaître la maison : est-ce que je peux te poser quelques questions ?",
["Comment l'entreprise est-elle organisée, en gros ? | Roughly how is the company organised? | Comment + inversion complexe",
 "Qui dois-je contacter si j'ai un problème avec mon ordinateur ? | Who do I contact if I have a computer problem? | Qui + inversion + si",
 "Quels sont les horaires habituels ? On peut arriver plus tard le matin ? | What are the usual hours? Can you arrive later in the morning? | Quels sont + intonation",
 "Est-ce qu'il y a une cantine, ou est-ce que les gens mangent dehors ? | Is there a canteen, or do people eat out? | Est-ce que + ou",
 "Comment est l'ambiance dans l'équipe ? | What's the team atmosphere like? | Comment est",
 "Le télétravail est-il possible, et combien de jours par semaine ? | Is remote work possible, and how many days a week? | Inversion complexe + combien de",
 "Y a-t-il des activités entre collègues, des sorties ou des repas ? | Are there activities among colleagues, outings or meals? | Y a-t-il",
 "Comment fait-on pour poser des jours de congé ? | How do you request days off? | Comment + inversion",
 "Qu'est-ce que tu aurais aimé savoir quand tu es arrivé(e) ici ? | What would you have liked to know when you arrived? | Conditionnel passé"],
["Ah, c'est bon à savoir.","Ça a l'air sympa.","Merci, c'est très utile."],
"Merci beaucoup, tu m'as fait gagner un temps fou. Je t'invite à prendre un café à la pause !",
["un(e) collègue | colleague","la cantine | staff canteen","le télétravail | remote work","l'ambiance | atmosphere","le service informatique | IT department","poser un congé | to request leave","le/la responsable | manager","la pause | break"])

add(23, "Salut ! Il paraît que tu as participé à un jeu télévisé ? C'est incroyable ! Raconte-moi tout, je suis très curieux / curieuse.",
["De quel jeu s'agissait-il ? | Which game show was it? | De quel + inversion",
 "Comment t'es-tu inscrit(e) ? C'était compliqué ? | How did you sign up? Was it complicated? | Comment + inversion pronominale",
 "Est-ce qu'il y avait une sélection, un casting par exemple ? | Was there a selection, an audition for example? | Est-ce que + imparfait",
 "Comment s'est déroulé le tournage ? | How did the filming go? | Comment + inversion pronominale",
 "Étais-tu stressé(e) devant les caméras ? | Were you nervous in front of the cameras? | Inversion à l'imparfait",
 "Qu'est-ce que tu as gagné, finalement ? | What did you win in the end? | Qu'est-ce que",
 "Combien de temps a duré l'enregistrement ? | How long did the recording last? | Combien de temps + inversion",
 "Quand l'émission sera-t-elle diffusée ? | When will the show be broadcast? | Quand + inversion au futur",
 "Est-ce que tu me conseillerais de participer, moi aussi ? | Would you recommend I take part too? | Est-ce que + conditionnel"],
["Non, sans blague !","Tu as dû avoir le trac !","Bravo, c'est génial !"],
"Merci de m'avoir raconté, c'est fascinant. Préviens-moi quand ça passe à la télé, je ne veux surtout pas rater ça !",
["un jeu télévisé | TV game show","s'inscrire | to sign up","un casting | audition","le tournage | filming","l'animateur / l'animatrice | host","avoir le trac | to have stage fright","gagner un prix | to win a prize","être diffusé | to be broadcast"])

add(24, "Bonjour ! Je voudrais visiter un parc à thème cette semaine avec des amis, peut-être un zoo ou un aquarium. Pourriez-vous me renseigner ?",
["Quels parcs me recommanderiez-vous dans la région ? | Which parks would you recommend in the area? | Quels + conditionnel",
 "Quels sont les horaires d'ouverture en cette saison ? | What are the opening hours this season? | Quels sont",
 "Combien coûte l'entrée pour un adulte ? | How much is adult admission? | Combien + inversion",
 "Existe-t-il des forfaits qui combinent plusieurs attractions ? | Are there passes combining several attractions? | Inversion + relative (qui)",
 "Peut-on manger sur place, ou vaut-il mieux apporter un pique-nique ? | Can you eat on site, or is it better to bring a picnic? | Inversion + ou",
 "Comment est-ce qu'on y va sans voiture ? | How do you get there without a car? | Comment est-ce que",
 "Y a-t-il des animations ou des spectacles à certaines heures ? | Are there shows or activities at set times? | Y a-t-il",
 "Combien de temps faut-il prévoir pour tout voir ? | How long should we allow to see everything? | Combien de temps + inversion",
 "Est-ce que le parc reste ouvert en cas de mauvais temps ? | Does the park stay open in bad weather? | Est-ce que"],
["Ça a l'air passionnant.","D'accord, c'est noté.","C'est une bonne idée."],
"Merci beaucoup ! Je vais prendre cette brochure et en parler avec mes amis. Bonne journée !",
["un parc à thème | theme park","un aquarium | aquarium","une réserve naturelle | nature reserve","un forfait | pass / package","la restauration | food service","une navette | shuttle","un spectacle | show","l'office du tourisme | tourist office"])

add(26, "Bonjour ! J'ai entendu dire que vous louiez une maison au bord de la mer. Je cherche justement un endroit pour mes vacances d'été. Est-ce que je peux vous poser quelques questions ?",
["Où se trouve la maison exactement ? | Where exactly is the house? | Où + inversion",
 "Combien de chambres y a-t-il, et combien de personnes peut-on loger ? | How many bedrooms are there, and how many people can stay? | Combien de + inversion",
 "La plage est-elle à distance de marche ? | Is the beach within walking distance? | Inversion complexe",
 "Quel est le prix à la semaine en juillet ? | What's the weekly price in July? | Quel est",
 "Est-ce que la maison est bien équipée : lave-linge, barbecue, Internet ? | Is the house well equipped: washing machine, barbecue, internet? | Est-ce que",
 "Les draps et les serviettes sont-ils fournis ? | Are sheets and towels provided? | Inversion complexe",
 "Les animaux sont-ils acceptés ? Nous avons un petit chien. | Are pets allowed? We have a small dog. | Inversion complexe",
 "Faut-il verser un acompte pour réserver ? | Do I need to pay a deposit to book? | Inversion (faut-il)",
 "Y a-t-il des commerces et des restaurants à proximité ? | Are there shops and restaurants nearby? | Y a-t-il"],
["Ça a l'air idyllique.","C'est un peu cher, mais l'emplacement est exceptionnel.","Super, notre chien va adorer."],
"Merci beaucoup ! Je vais en parler à ma famille ce soir et je vous confirme d'ici vendredi.",
["une location de vacances | holiday rental","au bord de la mer | by the sea","à distance de marche | within walking distance","un acompte | deposit","les draps | sheets","équipé(e) | equipped","une terrasse | terrace","à la semaine | per week"])

add(27, "Salut ! Tu es allé(e) voir le nouveau film au cinéma, c'est ça ? J'hésite à y aller ce week-end. Tu peux m'en parler un peu ?",
["De quoi parle le film, sans me raconter la fin ? | What's the film about, without spoiling the ending? | De quoi + inversion",
 "C'est quel genre de film : une comédie, un drame, un thriller ? | What kind of film is it: comedy, drama, thriller? | Intonation + quel genre",
 "Qui joue dedans ? | Who's in it? | Qui",
 "Est-ce que les acteurs sont convaincants ? | Are the actors convincing? | Est-ce que",
 "Combien de temps dure-t-il ? | How long is it? | Combien de temps + inversion",
 "L'as-tu vu en version originale ou doublé ? | Did you see it in the original or dubbed? | Inversion au passé + ou",
 "Qu'est-ce qui t'a le plus plu ? | What did you like most? | Qu'est-ce qui",
 "Est-ce qu'il y a des séances le samedi soir dans ton cinéma ? | Are there Saturday evening showings at your cinema? | Est-ce que",
 "Penses-tu que ça me plairait, sachant que je n'aime pas trop la violence ? | Do you think I'd like it, given I don't like violence much? | Inversion + conditionnel + participe présent"],
["Ça a l'air captivant.","Ah, ça me tente bien.","Hmm, je ne suis pas sûr(e) que ce soit pour moi."],
"Merci pour ton avis ! Je crois que je vais y aller samedi. Tu voudrais le revoir avec moi ?",
["un film | film","le genre | genre","l'intrigue | plot","les acteurs | cast","la version originale (VO) | original version","doublé | dubbed","une séance | showing","la bande-annonce | trailer"])

add(28, "Salut ! Je dois écrire un article sur un film pour la revue de notre association francophone, et je manque d'idées. Toi qui adores le cinéma, tu pourrais m'inspirer ?",
["Quel est le dernier film qui t'a vraiment marqué(e) ? | What's the last film that really struck you? | Quel est + relative",
 "De quel genre s'agit-il ? | What genre is it? | De quel + inversion",
 "Où et quand l'as-tu vu ? | Where and when did you see it? | Où et quand + inversion au passé",
 "Est-ce que c'est un film francophone ? Ce serait idéal pour la revue. | Is it a French-language film? That would be ideal. | Est-ce que + conditionnel",
 "Qui en est le réalisateur ? | Who directed it? | Qui + en",
 "A-t-il reçu des prix, dans un festival par exemple ? | Did it win any awards, at a festival for example? | Inversion au passé",
 "Qu'est-ce qui le rend différent des autres films du même genre ? | What makes it different from other films of the same genre? | Qu'est-ce qui",
 "Y a-t-il une scène dont tu te souviens particulièrement ? | Is there a scene you particularly remember? | Y a-t-il + dont",
 "À quel public le conseillerais-tu ? | Who would you recommend it to? | À quel + conditionnel + inversion"],
["Excellente idée, je ne le connaissais pas.","Ça ferait un très bon sujet d'article.","Je note tout ça."],
"Merci beaucoup, tu m'as vraiment aidé(e) ! Je vais le regarder ce week-end et je te ferai lire mon article.",
["un réalisateur / une réalisatrice | director","un long métrage | feature film","un festival | festival","remporter un prix | to win an award","une critique | review","un scénario | screenplay","marquer | to leave an impression","une revue | magazine / newsletter"])

add(31, "Bonjour. Je viens d'arriver au Canada et je m'intéresse au rythme de travail ici. Chez moi, c'est assez différent. Pourriez-vous m'expliquer comment ça fonctionne ?",
["Combien d'heures par semaine travaille-t-on en général au Canada ? | How many hours a week do people usually work in Canada? | Combien de + inversion (on)",
 "À quelle heure commence et finit une journée de travail typique ? | When does a typical working day start and end? | À quelle heure + inversion",
 "Combien de jours de congés payés a-t-on par an ? | How many days of paid leave do you get per year? | Combien de + inversion",
 "Quels sont les principaux jours fériés ? | What are the main public holidays? | Quels sont",
 "Est-ce que les heures supplémentaires sont payées ? | Is overtime paid? | Est-ce que + passif",
 "La pause du midi est-elle longue, comme chez moi où elle dure deux heures ? | Is the lunch break long, like at home where it lasts two hours? | Inversion complexe + où",
 "Les gens travaillent-ils le samedi ? | Do people work on Saturdays? | Inversion complexe",
 "Est-il fréquent de prendre de longues vacances l'été ? | Is it common to take long summer holidays? | Est-il + adjectif",
 "Selon vous, l'équilibre entre vie professionnelle et vie privée est-il meilleur ici ? | In your view, is work-life balance better here? | Inversion complexe"],
["Chez moi, c'est tout à fait différent.","Ah, c'est moins que dans mon pays.","Intéressant, je ne savais pas."],
"Merci pour ces explications, c'est très éclairant. Je comprends mieux maintenant comment m'organiser.",
["les congés payés | paid leave","un jour férié | public holiday","les heures supplémentaires | overtime","la semaine de travail | working week","la pause du midi | lunch break","l'équilibre vie pro / vie perso | work-life balance","à temps plein | full-time","les horaires | hours"])

add(32, "Bonjour ! Je viens d'emménager dans le quartier et j'aimerais m'inscrire à la bibliothèque. Pourriez-vous m'expliquer comment ça marche ?",
["Que faut-il fournir pour s'inscrire ? | What do I need to provide to register? | Que + inversion",
 "L'inscription est-elle gratuite pour les résidents ? | Is registration free for residents? | Inversion complexe",
 "Combien de livres peut-on emprunter à la fois, et pour combien de temps ? | How many books can you borrow at once, and for how long? | Combien de + inversion",
 "Est-ce qu'on peut aussi emprunter des films ou des livres numériques ? | Can you also borrow films or e-books? | Est-ce que",
 "Quels sont vos horaires d'ouverture ? | What are your opening hours? | Quels sont",
 "Organisez-vous des activités culturelles, comme des clubs de lecture ou des conférences ? | Do you organise cultural events, like book clubs or talks? | Inversion simple",
 "Y a-t-il des ressources pour apprendre le français ? | Are there resources for learning French? | Y a-t-il",
 "Que se passe-t-il si je rends un livre en retard ? | What happens if I return a book late? | Que + inversion + si",
 "Est-il possible d'utiliser les ordinateurs ou de travailler sur place ? | Is it possible to use the computers or work on site? | Est-il possible de"],
["C'est formidable.","Je ne savais pas que c'était gratuit.","Parfait, je m'inscris tout de suite."],
"Merci beaucoup pour votre aide. Je vais remplir le formulaire maintenant. Bonne journée !",
["s'inscrire | to register","emprunter | to borrow","rendre | to return","une carte de bibliothèque | library card","un livre numérique | e-book","un club de lecture | book club","une amende | fine","un justificatif de domicile | proof of address"])

add(33, "Bonjour ! Je rêve de découvrir le Canada et je pense y faire un séjour l'été prochain. Pourriez-vous me conseiller ?",
["Quelles régions me conseilleriez-vous pour un premier séjour de deux semaines ? | Which regions would you suggest for a first two-week trip? | Quelles + conditionnel",
 "Quelle est la meilleure période pour y aller ? | What's the best time to go? | Quelle est",
 "Est-ce que vous proposez des circuits organisés, ou plutôt des séjours libres ? | Do you offer organised tours or independent trips? | Est-ce que + ou",
 "Combien coûterait un circuit de deux semaines, vol compris ? | How much would a two-week tour cost, flight included? | Combien + conditionnel",
 "Quel type d'hébergement est prévu : hôtels, chalets, auberges ? | What accommodation is planned: hotels, cabins, inns? | Quel type de + passif",
 "Faut-il un visa ou une autorisation de voyage électronique ? | Do I need a visa or electronic travel authorisation? | Inversion (faut-il)",
 "Peut-on voir des baleines ou des ours pendant le circuit ? | Can we see whales or bears during the tour? | Inversion (peut-on)",
 "Les déplacements entre les villes se font-ils en avion, en train ou en voiture ? | Is travel between cities by plane, train or car? | Inversion pronominale",
 "Pourriez-vous me préparer un devis détaillé ? | Could you prepare a detailed quote? | Conditionnel de politesse"],
["Ça me fait rêver !","Je n'imaginais pas que les distances étaient si grandes.","C'est exactement ce que je cherche."],
"Merci infiniment. J'attends votre devis et je reviendrai pour réserver. Bonne journée !",
["un circuit organisé | guided tour","un séjour libre | independent trip","l'AVE (autorisation de voyage électronique) | eTA","l'observation des baleines | whale watching","un vol | flight","un devis | quote","la haute saison | peak season","un itinéraire | itinerary"])

add(34, "Salut ! Tu étais au bord de la mer l'an dernier, c'est ça ? Je voudrais y aller cet été et j'aimerais que tu me donnes quelques conseils.",
["Où étais-tu exactement, et est-ce que tu recommandes l'endroit ? | Where exactly were you, and do you recommend it? | Où + inversion + est-ce que",
 "Où as-tu logé : à l'hôtel, en camping, en location ? | Where did you stay: hotel, campsite, rental? | Où + inversion au passé + choix",
 "Combien faut-il prévoir comme budget pour une semaine ? | What budget should I plan for a week? | Combien + inversion",
 "Qu'est-ce qu'il y a à faire, à part la plage ? | What is there to do, apart from the beach? | Qu'est-ce qu'il y a",
 "Est-ce que l'eau est assez chaude pour se baigner ? | Is the water warm enough to swim? | Est-ce que + assez … pour",
 "Vaut-il mieux réserver longtemps à l'avance ? | Is it better to book well in advance? | Vaut-il mieux",
 "Y a-t-il des restaurants de fruits de mer que tu me conseilles ? | Are there seafood restaurants you'd recommend? | Y a-t-il + relative",
 "Comment es-tu allé(e) là-bas, en voiture ou en train ? | How did you get there, by car or train? | Comment + inversion au passé",
 "Si tu y retournais, que ferais-tu différemment ? | If you went back, what would you do differently? | Si + imparfait → conditionnel"],
["Ça a l'air paradisiaque !","Bonne idée, je note.","Ah, c'est moins cher que je pensais."],
"Merci, tu m'as beaucoup aidé(e) ! Je vais regarder les locations ce soir. Je te raconterai !",
["au bord de la mer | by the sea","se baigner | to swim","les fruits de mer | seafood","une location | rental","le camping | campsite","la marée | tide","un coup de soleil | sunburn","la crème solaire | sunscreen"])

add(36, "Bonjour ! J'aimerais partir en week-end, mais je n'ai pas un gros budget. Pourriez-vous me donner quelques idées pas trop chères ?",
["Quelles destinations me conseilleriez-vous à moins de deux heures d'ici ? | Which destinations would you suggest within two hours? | Quelles + conditionnel",
 "Quel est le moyen de transport le plus économique pour y aller ? | What's the cheapest way to get there? | Quel est + superlatif",
 "Existe-t-il des auberges de jeunesse ou des campings dans la région ? | Are there youth hostels or campsites in the area? | Inversion (existe-t-il)",
 "Y a-t-il des activités gratuites, comme des randonnées ou des musées ? | Are there free activities, like hikes or museums? | Y a-t-il",
 "Est-ce que vous avez des cartes ou des brochures sur les sentiers ? | Do you have maps or brochures on the trails? | Est-ce que",
 "Où peut-on manger bon et pas cher ? | Where can you eat well and cheaply? | Où + inversion (peut-on)",
 "Proposez-vous des réductions pour les étudiants ? | Do you offer student discounts? | Inversion simple",
 "Faut-il réserver l'hébergement à l'avance en cette saison ? | Do I need to book accommodation in advance this season? | Inversion (faut-il)",
 "Si vous n'aviez qu'un week-end et peu d'argent, où iriez-vous ? | If you had one weekend and little money, where would you go? | Si + imparfait → conditionnel"],
["C'est parfait pour mon budget.","Ah, je ne connaissais pas cet endroit.","Super, merci pour l'astuce."],
"Merci beaucoup pour vos conseils, je vais regarder les horaires de bus tout de suite. Bonne journée !",
["un petit budget | small budget","économique | cheap / economical","une auberge de jeunesse | youth hostel","gratuit(e) | free","un sentier de randonnée | hiking trail","un tarif étudiant | student rate","l'hébergement | accommodation","une astuce | tip"])

add(37, "Merci pour l'invitation à l'anniversaire de ta sœur, ça me fait très plaisir ! Mais je ne la connais pas bien et je ne sais pas quoi lui offrir. Tu peux m'aider ?",
["Quel âge va-t-elle avoir ? | How old will she be? | Quel + inversion au futur proche",
 "Qu'est-ce qu'elle aime faire pendant son temps libre ? | What does she like doing in her free time? | Qu'est-ce que",
 "Est-ce qu'elle lit beaucoup ? Quel genre de livres préfère-t-elle ? | Does she read a lot? What kind of books does she prefer? | Est-ce que + quel genre de + inversion",
 "Fait-elle du sport ? | Does she do sport? | Inversion simple",
 "Quel style de musique écoute-t-elle ? | What music does she listen to? | Quel + inversion",
 "Comment la décrirais-tu : plutôt sportive, artiste, gourmande ? | How would you describe her: sporty, artistic, a foodie? | Comment + conditionnel + inversion",
 "Y a-t-il quelque chose dont elle aurait besoin en ce moment ? | Is there something she might need right now? | Y a-t-il + dont + conditionnel",
 "Combien les autres invités pensent-ils dépenser ? | How much are the other guests planning to spend? | Combien + inversion complexe",
 "Est-ce qu'on pourrait faire un cadeau commun, à plusieurs ? | Could we give a joint present? | Est-ce que + conditionnel"],
["Ah, ça me donne une idée !","Elle a l'air très sympa.","Parfait, je sais quoi lui offrir."],
"Merci, tu m'as sauvé(e) ! Je vais lui acheter un beau livre de cuisine. À samedi pour la fête !",
["un anniversaire | birthday","offrir un cadeau | to give a present","les goûts | tastes","le temps libre | free time","gourmand(e) | foodie","un cadeau commun | joint present","un bon d'achat | gift voucher","emballer | to wrap"])

add(38, "Bonjour, je souhaiterais réserver une chambre pour trois nuits, du vendredi au lundi. Avant de confirmer, j'aurais quelques questions.",
["Quels types de chambres avez-vous de disponibles pour ces dates ? | What room types do you have available for those dates? | Quels types de + inversion",
 "Quel est le prix d'une chambre double, petit-déjeuner compris ? | What's the price of a double room, breakfast included? | Quel est",
 "La chambre a-t-elle une vue sur le lac ? | Does the room have a lake view? | Inversion complexe",
 "Est-ce que le stationnement est inclus ? | Is parking included? | Est-ce que",
 "À quelle heure peut-on arriver, et à quelle heure faut-il libérer la chambre ? | What time is check-in and check-out? | À quelle heure + inversion",
 "Y a-t-il une piscine ou une salle de sport ? | Is there a pool or a gym? | Y a-t-il",
 "Le Wi-Fi est-il gratuit dans les chambres ? | Is Wi-Fi free in the rooms? | Inversion complexe",
 "Quelles sont les conditions d'annulation ? | What are the cancellation conditions? | Quelles sont",
 "Serait-il possible d'avoir une chambre calme, loin de l'ascenseur ? | Would it be possible to have a quiet room, away from the lift? | Conditionnel + inversion"],
["Très bien.","C'est parfait pour nous.","D'accord, je comprends."],
"Merci beaucoup. Je vais réserver la chambre double avec vue. Pourriez-vous m'envoyer la confirmation par courriel ?",
["réserver une chambre | to book a room","une chambre double | double room","le petit-déjeuner compris | breakfast included","l'arrivée / le départ | check-in / check-out","le stationnement | parking (Québec)","les conditions d'annulation | cancellation policy","la réception | front desk","une confirmation | confirmation"])

add(39, "Bonjour monsieur / madame. J'ai vu votre annonce pour l'appartement de la rue Saint-Denis et il m'intéresse beaucoup. Pourriez-vous me donner quelques précisions ?",
["Quelle est la superficie exacte de l'appartement ? | What's the flat's exact floor area? | Quelle est",
 "Combien de chambres et de salles de bain y a-t-il ? | How many bedrooms and bathrooms are there? | Combien de + inversion",
 "À quel étage se trouve-t-il, et y a-t-il un ascenseur ? | Which floor is it on, and is there a lift? | À quel + inversion pronominale",
 "Le prix affiché est-il négociable ? | Is the listed price negotiable? | Inversion complexe",
 "À combien s'élèvent les charges de copropriété par mois ? | How much are the monthly condo fees? | À combien + inversion pronominale",
 "Des travaux sont-ils à prévoir ? | Is any work to be expected? | Inversion complexe + passif",
 "Comment est le quartier : calme, commerçant, bien desservi ? | What's the area like: quiet, lively, well served? | Comment est",
 "Pourquoi les propriétaires vendent-ils ? | Why are the owners selling? | Pourquoi + inversion complexe",
 "Quand pourrais-je visiter l'appartement ? | When could I visit the flat? | Quand + conditionnel + inversion"],
["C'est plus grand que je ne le pensais.","Ça reste dans mon budget.","D'accord, c'est important à savoir."],
"Merci pour toutes ces informations. Je serais disponible jeudi en fin de journée pour une visite. Au revoir !",
["un agent immobilier | real estate agent","une annonce | listing","la superficie | floor area","les charges de copropriété | condo fees","négociable | negotiable","des travaux | renovation work","bien desservi | well served by transport","une offre d'achat | purchase offer"])

add(40, "Merci pour l'invitation ! C'est ma toute première fête au Québec, alors je ne connais pas trop les habitudes. Je peux te poser quelques questions ?",
["À quelle heure est-ce que je dois arriver ? Il faut être à l'heure ? | What time should I arrive? Do I need to be on time? | À quelle heure est-ce que + intonation",
 "Combien de personnes seront là ? | How many people will be there? | Combien de + futur",
 "Est-ce que c'est une fête habillée, ou je peux venir en jean ? | Is it a dressy party, or can I come in jeans? | Est-ce que + ou",
 "Que dois-je apporter : une bouteille, un dessert, un cadeau ? | What should I bring: a bottle, a dessert, a gift? | Que + inversion",
 "C'est quoi, exactement, « apporter son vin » ? | What does \"bring your own wine\" mean exactly? | Intonation (familier)",
 "Connaîtrai-je d'autres invités, à part toi ? | Will I know other guests apart from you? | Inversion au futur",
 "Y aura-t-il à manger, ou vaut-il mieux dîner avant ? | Will there be food, or should I eat before? | Inversion au futur + ou",
 "Comment est-ce que je peux venir chez toi en transport en commun ? | How can I get to your place by public transport? | Comment est-ce que",
 "Y a-t-il des choses à éviter, des sujets dont on ne parle pas ici ? | Are there things to avoid, topics people don't discuss here? | Y a-t-il + dont"],
["Ah, c'est différent de chez moi !","C'est noté, merci.","J'ai vraiment hâte."],
"Merci, je me sens prêt(e) maintenant ! J'apporterai une tarte et une bouteille. À samedi !",
["une fête | party","un invité / une invitée | guest","apporter son vin | bring your own wine","une tenue décontractée | casual outfit","être à l'heure | to be on time","un hôte / une hôtesse | host","les habitudes | customs","le transport en commun | public transport"])

add(41, "Bonjour ! Je voudrais faire du bénévolat dans mon quartier, mais je ne sais pas par où commencer. Pourriez-vous m'aider ?",
["Quels types de bénévolat existe-t-il dans le quartier ? | What kinds of volunteering exist in the area? | Quels types de + inversion",
 "Avec quel public pourrais-je travailler : des enfants, des personnes âgées, des nouveaux arrivants ? | Which groups could I work with: children, seniors, newcomers? | Préposition + quel + conditionnel",
 "Quelles activités les bénévoles font-ils concrètement ? | What do volunteers actually do? | Quelles + inversion complexe",
 "Combien d'heures par semaine faut-il donner, au minimum ? | How many hours a week do you need to give, minimum? | Combien de + inversion",
 "Est-ce que je peux choisir mes horaires ? | Can I choose my hours? | Est-ce que",
 "Faut-il parler parfaitement français ? | Do you need to speak perfect French? | Inversion (faut-il)",
 "Une formation est-elle proposée aux nouveaux bénévoles ? | Is training offered to new volunteers? | Inversion complexe + passif",
 "Cette expérience pourrait-elle m'aider à trouver un emploi ? | Could this experience help me find a job? | Inversion complexe + conditionnel",
 "Comment dois-je m'y prendre pour postuler ? | How should I go about applying? | Comment + inversion + s'y prendre"],
["C'est très intéressant.","Je ne pensais pas qu'il y avait autant de choix.","Ça me plairait beaucoup."],
"Merci pour votre aide précieuse. Je vais contacter la banque alimentaire dès cet après-midi. Bonne journée !",
["faire du bénévolat | to volunteer","une banque alimentaire | food bank","les personnes âgées | seniors","l'aide aux devoirs | homework help","postuler | to apply","une formation | training","s'engager | to commit","le centre communautaire | community centre"])

add(42, "Bonjour ! Je viens d'arriver au Canada et je cherche des cours particuliers de français. On m'a donné votre nom. Pourrais-je vous poser quelques questions ?",
["Depuis combien de temps enseignez-vous le français ? | How long have you been teaching French? | Depuis combien de temps + inversion",
 "Quelle est votre formation ? | What's your training? | Quelle est",
 "Avez-vous déjà préparé des élèves au TCF Canada ? | Have you already prepared students for the TCF Canada? | Inversion au passé",
 "Comment se passe un cours typique avec vous ? | How does a typical lesson with you go? | Comment + inversion pronominale",
 "Quelle méthode utilisez-vous : plutôt la conversation ou la grammaire ? | What method do you use: conversation or grammar? | Quelle + inversion + choix",
 "Combien coûte une heure de cours, et proposez-vous des forfaits ? | How much is an hour, and do you offer packages? | Combien + inversion",
 "Où auraient lieu les cours : chez vous, chez moi ou en ligne ? | Where would lessons take place: your place, mine or online? | Où + conditionnel + choix",
 "Est-ce que vous donnez des devoirs entre les séances ? | Do you give homework between sessions? | Est-ce que",
 "Serait-il possible de faire un premier cours d'essai ? | Would it be possible to do a first trial lesson? | Conditionnel + inversion"],
["C'est exactement ce dont j'ai besoin.","Ça me semble très sérieux.","D'accord, ça me convient."],
"Merci beaucoup ! Est-ce qu'on pourrait commencer la semaine prochaine ? Je vous envoie mes disponibilités par courriel.",
["un cours particulier | private lesson","l'enseignant(e) | teacher","la méthode | method","un forfait | package","un cours d'essai | trial lesson","les devoirs | homework","l'expression orale | speaking","progresser | to improve"])

json.dump(M, open(__import__('os').path.join(__import__('os').path.dirname(__file__), '../../content/tcf/s2-models.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('total', len(M))
