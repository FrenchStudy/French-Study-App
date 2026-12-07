# Written model answers for the past-exam writing questions (TCF Canada Expression écrite).
# Builds content/tcf/w-models.json, shown by writing.html (📖 Model answer) and its 🔤 Words tab.
#   key "W1.n" / "W2.n" / "W3.n" = task + past-exam number (the exam numbers of content/tcf/writing-list.json)
#   a: the paragraphs, in the order of the task's plan (W_PLAN in js/w-models.js):
#      W1 (60-120 words): greeting · why I write · the details · what I ask · sign-off
#      W2 (120-150 words): introduction · my experience · my opinion · conclusion   (t: a title)
#      W3 (120-180 words): part 1 summary of both documents (40-60 words) · my opinion + argument 1 · argument 2 · conclusion
#   w: 8-10 words or phrases worth reusing [french, english]
# Run: python3 tools/exam-bank/w_models.py   (other w_models_*.py files add more and are merged in)
import json, glob, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
M = {}

# ---------------- Tâche 1 ----------------
M['W1.1'] = {'a': [
    "Chers amis,",
    "Le 14 juin, Léa aura trente ans et j'aimerais lui organiser une fête surprise. Je compte sur vous !",
    "La fête aura lieu chez moi, 12 rue des Lilas, le samedi 14 juin à partir de 19 h. Léa arrivera vers 20 h : elle croit qu'on va simplement dîner tous les deux, alors soyez là avant 19 h 30 et garez-vous dans la rue d'à côté. Je m'occupe du repas et du gâteau ; vous pouvez apporter des boissons.",
    "Pouvez-vous me confirmer votre présence avant mercredi ? Et surtout, pas un mot à Léa !",
    "Je vous embrasse,\nSara"],
    'w': [["une fête surprise", "a surprise party"], ["organiser", "to organise"], ["compter sur quelqu'un", "to count on someone"], ["avoir lieu", "to take place"], ["à partir de 19 h", "from 7 pm"], ["se garer", "to park"], ["s'occuper de", "to take care of"], ["confirmer sa présence", "to confirm you are coming"], ["pas un mot à…", "not a word to…"]]}
M['W1.2'] = {'a': [
    "Salut tout le monde,",
    "Pour mon anniversaire, j'ai envie de vous inviter au restaurant. Ce serait un plaisir de fêter ça avec vous !",
    "Rendez-vous le vendredi 21 mars à 19 h 30 au restaurant « Le Petit Jardin », 8 avenue Victor-Hugo, à deux minutes du métro Concorde. J'ai choisi un menu à 30 € par personne : entrée, plat et dessert, boissons non comprises. Il y a aussi des plats végétariens, ne vous inquiétez pas. J'ai réservé une table dans la petite salle au fond.",
    "Pour confirmer la réservation, merci de me répondre avant lundi.",
    "À très bientôt,\nSara"],
    'w': [["fêter", "to celebrate"], ["rendez-vous le…", "let's meet on…"], ["à deux minutes de", "two minutes from"], ["un menu à 30 €", "a 30-euro set menu"], ["entrée, plat et dessert", "starter, main course and dessert"], ["boissons non comprises", "drinks not included"], ["réserver une table", "to book a table"], ["merci de me répondre avant…", "please reply before…"]]}
M['W1.3'] = {'a': [
    "Salut les amis,",
    "Le mois prochain, j'aimerais qu'on parte tous ensemble en week-end. Voici mon projet !",
    "Je propose d'aller à Tadoussac, au bord du fleuve Saint-Laurent, du vendredi 12 au dimanche 14 septembre. On peut louer une voiture à quatre et partager l'essence : le trajet dure environ quatre heures. Sur place, j'ai trouvé un chalet à 60 $ par nuit et par personne. Au programme : croisière pour observer les baleines, randonnée dans le parc et soirée autour d'un feu de camp.",
    "Qu'en pensez-vous ? Dites-moi vite si vous êtes partants, je dois réserver le chalet avant la fin de la semaine.",
    "Bises,\nSara"],
    'w': [["partir en week-end", "to go away for the weekend"], ["louer une voiture", "to rent a car"], ["partager l'essence", "to share the cost of fuel"], ["le trajet dure…", "the journey takes…"], ["sur place", "once there"], ["un chalet", "a cabin"], ["au programme", "on the programme"], ["une randonnée", "a hike"], ["être partant", "to be up for it"]]}
M['W1.4'] = {'a': [
    "Cher Cédric,",
    "Merci pour ta réponse ! Tu ne connais pas le château de Chombony ? Laisse-moi te le présenter.",
    "C'est un magnifique château du XVIIe siècle, entouré d'un grand parc avec un lac, à vingt kilomètres au sud de la ville. Pour y aller, le plus simple est la voiture : il y a un grand parking gratuit devant l'entrée. Si tu n'en as pas, une navette partira de la gare à 14 h le jour du mariage. La cérémonie aura lieu dans le jardin, puis le dîner dans la grande salle.",
    "Dis-moi si tu prends la navette, que je réserve ta place.",
    "Je t'embrasse,\nSara"],
    'w': [["laisse-moi te le présenter", "let me tell you about it"], ["entouré de", "surrounded by"], ["à vingt kilomètres au sud de", "twenty kilometres south of"], ["pour y aller", "to get there"], ["le plus simple est…", "the easiest is…"], ["une navette", "a shuttle"], ["la cérémonie", "the ceremony"], ["réserver une place", "to book a seat"]]}
M['W1.5'] = {'a': [
    "Salut Julie,",
    "Le festival du cinéma de notre ville commence bientôt et j'aimerais beaucoup y aller avec toi !",
    "Il se déroule du 3 au 9 octobre au cinéma Le Rex, dans le centre-ville. Cette année, le thème est le cinéma européen : il y a des comédies, des drames et même des films d'animation, tous en version originale sous-titrée. Les séances ont lieu à 14 h, 18 h et 21 h. La place coûte 8 €, mais avec le pass de 30 € on peut voir six films.",
    "Est-ce que tu es libre le samedi 5 ? Si oui, je m'occupe d'acheter les billets.",
    "À bientôt,\nSara"],
    'w': [["se dérouler", "to take place"], ["le centre-ville", "the town centre"], ["en version originale sous-titrée", "in the original language with subtitles"], ["une séance", "a screening"], ["la place coûte…", "a ticket costs…"], ["un pass", "a pass"], ["être libre", "to be free"], ["je m'occupe de…", "I'll take care of…"]]}
M['W1.6'] = {'a': [
    "Salut Lucas,",
    "Merci pour ton message ! Oui, nous avons déménagé la semaine dernière et je suis ravie de nos nouveaux locaux.",
    "Le bureau se trouve maintenant au cinquième étage d'un immeuble moderne, en face de la gare, ce qui est très pratique. L'espace est ouvert et lumineux, avec de grandes fenêtres. Il y a trois salles de réunion, une cuisine équipée et même une terrasse pour les pauses. Chacun a un ordinateur portable et un deuxième écran, et la connexion est très rapide.",
    "Passe nous voir un midi, je te ferai visiter !",
    "À bientôt,\nSara"],
    'w': [["déménager", "to move (premises/home)"], ["les locaux", "the premises"], ["se trouver", "to be located"], ["en face de", "opposite"], ["lumineux", "bright"], ["une salle de réunion", "a meeting room"], ["une cuisine équipée", "a fitted kitchen"], ["passe nous voir", "come and see us"], ["faire visiter", "to show around"]]}
M['W1.7'] = {'a': [
    "Salut Karim,",
    "Oui, c'est vrai, je vais dans une nouvelle salle de sport et je l'adore !",
    "Elle s'appelle « Forme Plus » et elle se trouve à dix minutes de chez moi, près du parc. Elle est ouverte tous les jours de 6 h à 23 h. Les appareils sont neufs, il y a une piscine et un sauna, et les coachs sont vraiment sympathiques. On peut aussi suivre des cours collectifs, comme le yoga ou la zumba. L'abonnement coûte 35 $ par mois, ce qui est raisonnable.",
    "Si tu veux, viens avec moi samedi : la première séance d'essai est gratuite !",
    "À plus,\nSara"],
    'w': [["une salle de sport", "a gym"], ["les appareils", "the machines"], ["un coach", "a trainer"], ["des cours collectifs", "group classes"], ["un abonnement", "a membership"], ["raisonnable", "reasonable"], ["une séance d'essai", "a trial session"], ["gratuit", "free"]]}
M['W1.8'] = {'a': [
    "Salut Mehdi,",
    "Bienvenue dans notre ville ! Voici quelques informations pour te déplacer facilement.",
    "Le plus pratique, c'est le métro : il y a quatre lignes et il passe toutes les cinq minutes, de 5 h 30 à minuit. Les bus complètent le réseau et circulent aussi la nuit. Un ticket coûte 3,50 $, mais je te conseille l'abonnement mensuel à 97 $, valable dans le métro et le bus. Tu peux l'acheter dans toutes les stations avec une carte OPUS. Et quand il fait beau, il y a aussi les vélos en libre-service.",
    "Si tu as d'autres questions, n'hésite pas à m'appeler.",
    "À bientôt,\nSara"],
    'w': [["se déplacer", "to get around"], ["passer toutes les cinq minutes", "to run every five minutes"], ["le réseau", "the network"], ["circuler", "to run (transport)"], ["je te conseille…", "I recommend…"], ["un abonnement mensuel", "a monthly pass"], ["valable", "valid"], ["des vélos en libre-service", "self-service bikes"], ["n'hésite pas à…", "don't hesitate to…"]]}
M['W1.9'] = {'a': [
    "Bonjour,",
    "J'ai lu votre annonce : vous cherchez un vélo en bon état et bon marché. J'en ai un à vendre qui pourrait vous intéresser.",
    "C'est un vélo de ville bleu, de marque Peugeot, que j'ai acheté il y a deux ans. Il a sept vitesses, un panier à l'avant et des lumières. Il est en très bon état : je l'ai fait réviser le mois dernier et les pneus sont neufs. Je le vends parce que je déménage. Je vous propose un prix de 150 $, avec l'antivol en cadeau.",
    "Vous pouvez venir l'essayer samedi à 10 h, devant chez moi, au 25 rue Saint-Denis. Cela vous convient-il ?",
    "Cordialement,\nSara Martin"],
    'w': [["une annonce", "an advert"], ["en bon état", "in good condition"], ["bon marché", "cheap"], ["qui pourrait vous intéresser", "which might interest you"], ["faire réviser", "to have it serviced"], ["un pneu", "a tyre"], ["un antivol", "a bike lock"], ["essayer", "to try out"], ["cela vous convient-il ?", "does that suit you?"]]}
M['W1.10'] = {'a': [
    "Madame, Monsieur,",
    "J'ai lu votre annonce sur votre site et je souhaiterais participer à votre programme d'échange linguistique.",
    "Je m'appelle Sara, j'ai 28 ans et je suis infirmière. Je suis arrivée au Québec il y a six mois. J'étudie le français depuis un an et j'ai un niveau intermédiaire : je comprends bien, mais j'ai encore du mal à parler avec assurance. Je voudrais pratiquer avec des francophones pour améliorer ma prononciation et trouver plus facilement un emploi dans un hôpital.",
    "Pourriez-vous m'indiquer comment m'inscrire ? En échange, je peux aider quelqu'un à pratiquer l'anglais.",
    "Je vous remercie par avance.\nCordialement,\nSara Martin"],
    'w': [["je souhaiterais…", "I would like to…"], ["un échange linguistique", "a language exchange"], ["un niveau intermédiaire", "an intermediate level"], ["avoir du mal à", "to find it hard to"], ["avec assurance", "confidently"], ["améliorer", "to improve"], ["pourriez-vous m'indiquer…", "could you tell me…"], ["s'inscrire", "to sign up"], ["en échange", "in return"], ["je vous remercie par avance", "thank you in advance"]]}

# ---------------- Tâche 2 ----------------
M['W2.1'] = {'t': "Apprendre une langue : mon aventure avec le français", 'a': [
    "Il y a trois ans, j'ai décidé d'apprendre le français pour m'installer au Canada. Je ne savais dire que « bonjour » et « merci » ! Aujourd'hui, je voudrais partager mon expérience avec vous.",
    "Au début, c'était vraiment difficile. La grammaire me semblait compliquée et je ne comprenais rien quand les gens parlaient vite. Alors, j'ai changé de méthode : en plus de mes cours du soir, j'ai commencé à regarder des séries en français et à écouter des podcasts dans le bus. J'ai aussi trouvé une partenaire d'échange avec qui je parlais une heure par semaine.",
    "Selon moi, le plus important, c'est la régularité. Il vaut mieux étudier vingt minutes chaque jour que trois heures le dimanche. Et il ne faut pas avoir peur de faire des erreurs : c'est en se trompant qu'on apprend.",
    "Bref, apprendre une langue demande de la patience, mais quelle fierté quand on réussit enfin à rire d'une blague en français !"],
    'w': [["s'installer", "to settle"], ["partager son expérience", "to share one's experience"], ["au début", "at first"], ["changer de méthode", "to change one's approach"], ["des cours du soir", "evening classes"], ["selon moi", "in my view"], ["la régularité", "consistency"], ["il vaut mieux… que…", "it is better to… than…"], ["c'est en se trompant qu'on apprend", "we learn by making mistakes"], ["la fierté", "pride"]]}
M['W2.2'] = {'t': "Mon artiste préféré : Stromae", 'a': [
    "Pour ce concours, j'ai choisi de vous parler de Stromae, le chanteur belge que j'écoute depuis mon adolescence.",
    "Je l'ai découvert en 2010 avec la chanson « Alors on danse », que tout le monde chantait à l'époque. Puis, en 2022, j'ai eu la chance d'assister à son concert à Montréal. La mise en scène était incroyable : des lumières, des robots et une énergie folle. Pendant deux heures, toute la salle a chanté et dansé avec lui.",
    "Ce que j'admire le plus chez lui, c'est sa sincérité. Derrière des rythmes joyeux, il parle de sujets graves comme la dépression, la famille ou le racisme. Il a même parlé publiquement de sa santé mentale, ce qui demande beaucoup de courage.",
    "Pour moi, Stromae prouve qu'on peut faire danser les gens tout en les faisant réfléchir. C'est pour cela qu'il est mon artiste préféré."],
    'w': [["un concours", "a contest"], ["à l'époque", "at the time"], ["avoir la chance de", "to be lucky enough to"], ["assister à un concert", "to attend a concert"], ["la mise en scène", "the staging"], ["ce que j'admire le plus chez lui, c'est…", "what I admire most about him is…"], ["des sujets graves", "serious subjects"], ["la santé mentale", "mental health"], ["faire réfléchir", "to make (people) think"], ["c'est pour cela que…", "that is why…"]]}
M['W2.3'] = {'t': "Partir un an : la meilleure décision de ma vie", 'a': [
    "Tout quitter pour voyager pendant un an ? Je pense que c'est une excellente idée, à condition de bien la préparer. Je parle d'expérience.",
    "À 25 ans, j'ai quitté mon travail de comptable et je suis partie en Amérique du Sud avec un sac à dos. Avant de partir, j'avais économisé pendant deux ans. Pendant mon voyage, j'ai travaillé dans des auberges en échange du logement, j'ai appris l'espagnol et j'ai rencontré des gens extraordinaires.",
    "Ce voyage m'a rendue plus autonome et plus ouverte. Bien sûr, tout n'était pas facile : j'ai parfois été malade et ma famille me manquait. De plus, au retour, il m'a fallu quatre mois pour retrouver un emploi.",
    "Malgré tout, je ne regrette rien. Si vous en rêvez, partez, mais prévoyez un budget et un plan pour votre retour !"],
    'w': [["à condition de", "provided that"], ["je parle d'expérience", "I speak from experience"], ["quitter son travail", "to quit one's job"], ["un sac à dos", "a backpack"], ["économiser", "to save money"], ["une auberge", "a hostel"], ["en échange du logement", "in exchange for accommodation"], ["autonome", "independent"], ["… me manquait", "I missed…"], ["malgré tout", "despite everything"], ["prévoir un budget", "to plan a budget"]]}
M['W2.4'] = {'t': "Ma première brocante : une journée formidable !", 'a': [
    "Dimanche dernier, j'ai participé pour la première fois à la brocante de mon quartier, et j'ai adoré cette expérience.",
    "Je me suis levée à 6 heures pour installer mon stand sur la place du marché. J'avais apporté des vêtements, des livres et de la vaisselle dont je ne me servais plus. Très vite, les premiers clients sont arrivés. J'ai tout vendu en une matinée et j'ai gagné presque 200 dollars ! L'après-midi, c'est moi qui suis allée chiner : j'ai trouvé une vieille lampe magnifique pour seulement 10 dollars.",
    "Ce que j'ai le plus aimé, c'est l'ambiance. Les gens discutent, négocient en riant, et on rencontre ses voisins. En plus, c'est bon pour la planète : les objets ont une deuxième vie au lieu de finir à la poubelle.",
    "Je vous conseille vivement d'essayer : je serai là à la prochaine brocante, en septembre !"],
    'w': [["une brocante", "a flea market"], ["installer un stand", "to set up a stall"], ["la vaisselle", "the dishes"], ["se servir de", "to use"], ["chiner", "to hunt for second-hand bargains"], ["l'ambiance", "the atmosphere"], ["négocier", "to bargain"], ["avoir une deuxième vie", "to have a second life"], ["finir à la poubelle", "to end up in the bin"], ["je vous conseille vivement de…", "I strongly recommend that you…"]]}
M['W2.5'] = {'t': "Une semaine sans voiture : et si on recommençait ?", 'a': [
    "Du 16 au 22 septembre, ma ville a organisé l'événement « Une semaine sans voiture ». J'y ai participé et je voudrais vous raconter cette expérience.",
    "Pendant toute la semaine, le centre-ville était fermé aux voitures, de 8 h à 20 h. Les transports en commun étaient gratuits et des vélos étaient prêtés devant la mairie. Le samedi, la grande avenue s'est transformée en espace de fête : concerts, ateliers de réparation de vélos et jeux pour les enfants. Moi, j'ai pris le vélo tous les jours pour aller au travail.",
    "J'ai trouvé cette initiative excellente. L'air était plus pur, les rues plus calmes et les gens plus détendus. Cependant, ce n'était pas simple pour tout le monde, surtout pour les personnes âgées et les commerçants qui doivent se faire livrer.",
    "À mon avis, il faudrait organiser cet événement plus souvent, par exemple un dimanche par mois."],
    'w': [["une initiative", "an initiative"], ["fermé aux voitures", "closed to cars"], ["les transports en commun", "public transport"], ["la mairie", "the town hall"], ["se transformer en", "to turn into"], ["un atelier", "a workshop"], ["l'air était plus pur", "the air was cleaner"], ["détendu", "relaxed"], ["se faire livrer", "to get deliveries"], ["il faudrait…", "we should…"]]}

# ---------------- Tâche 3 ----------------
M['W3.1'] = {'a': [
    "Les deux documents parlent de la colocation. Selon le premier, ce mode de logement présente de nombreux avantages : il permet de faire des économies et de rencontrer des personnes de cultures différentes. Le second, en revanche, souligne les difficultés : les différences de caractère, le partage des tâches et le manque d'intimité peuvent créer des conflits.",
    "Pour ma part, je pense que la colocation est une bonne solution, surtout pour les jeunes. D'abord, les loyers sont tellement élevés aujourd'hui qu'il est presque impossible pour un étudiant de vivre seul.",
    "Ensuite, vivre avec d'autres personnes nous apprend à communiquer et à faire des compromis. Quand je suis arrivé au Canada, mes colocataires m'ont aidé à m'intégrer.",
    "Certes, il faut fixer des règles claires dès le début. Mais avec du respect et un bon dialogue, la colocation reste une expérience enrichissante."],
    'w': [["la colocation", "flat-sharing"], ["faire des économies", "to save money"], ["en revanche", "on the other hand"], ["souligner", "to highlight"], ["le partage des tâches", "sharing the chores"], ["le manque d'intimité", "the lack of privacy"], ["pour ma part", "for my part"], ["faire des compromis", "to make compromises"], ["s'intégrer", "to fit in"], ["fixer des règles", "to set rules"]]}
M['W3.2'] = {'a': [
    "Ces documents présentent deux points de vue opposés sur les jeux vidéo. Le premier affirme qu'ils rendent les enfants plus agressifs, surtout les jeux violents, même lorsque les parents sont vigilants. Le second, au contraire, insiste sur leurs bienfaits : ils développeraient la concentration, la créativité et la capacité d'analyse.",
    "À mon avis, les jeux vidéo ne sont ni bons ni mauvais en eux-mêmes : tout dépend de leur usage. D'une part, certains jeux de réflexion ou de construction stimulent vraiment l'esprit. Mon neveu, par exemple, a appris beaucoup d'anglais en jouant.",
    "D'autre part, passer des heures devant un écran nuit au sommeil, à la scolarité et à l'activité physique. C'est surtout le temps de jeu qui pose problème.",
    "En conclusion, plutôt que d'interdire les jeux vidéo, les parents devraient choisir des jeux adaptés à l'âge de leurs enfants et limiter le temps d'écran."],
    'w': [["deux points de vue opposés", "two opposing points of view"], ["au contraire", "on the contrary"], ["insister sur", "to stress"], ["les bienfaits", "the benefits"], ["tout dépend de", "it all depends on"], ["d'une part… d'autre part…", "on the one hand… on the other hand…"], ["stimuler l'esprit", "to stimulate the mind"], ["nuire à", "to harm"], ["plutôt que de", "rather than"], ["le temps d'écran", "screen time"]]}
M['W3.3'] = {'a': [
    "Les deux textes portent sur la restauration rapide. D'après le premier, les fast-foods offrent des plats variés et équilibrés, respectent les règles d'hygiène et laissent le client composer son menu. Le second dénonce au contraire une nourriture trop calorique, toujours identique, ainsi que les nombreux emballages en plastique, mauvais pour l'environnement.",
    "Personnellement, je partage plutôt l'avis du deuxième document. Tout d'abord, même si quelques salades apparaissent sur les menus, la plupart des clients choisissent des frites et des boissons sucrées. Manger ainsi régulièrement favorise l'obésité.",
    "De plus, la quantité de déchets est impressionnante : gobelets, pailles, boîtes… presque tout finit à la poubelle après dix minutes.",
    "Cela dit, un fast-food de temps en temps n'est pas un drame. L'essentiel est d'en faire une exception, et non une habitude."],
    'w': [["porter sur", "to be about"], ["d'après", "according to"], ["équilibré", "balanced"], ["dénoncer", "to criticise"], ["un emballage", "packaging"], ["je partage l'avis de…", "I share the view of…"], ["favoriser", "to encourage, promote"], ["les déchets", "waste"], ["cela dit", "that said"], ["une exception, et non une habitude", "an exception, not a habit"]]}
M['W3.4'] = {'a': [
    "Les deux auteurs donnent leur opinion sur les compagnies aériennes à bas prix. Le premier les utilise souvent car leurs tarifs sont imbattables, mais il reconnaît qu'elles n'offrent aucun service et ne conviennent pas aux longs vols. Le second, lui, a décidé de les abandonner à cause de l'inconfort, des mauvaises conditions de travail et de la sécurité.",
    "Selon moi, les vols low-cost sont utiles, mais seulement dans certains cas. En effet, pour un court trajet, je préfère payer moins cher et me passer d'un repas. Grâce à ces compagnies, beaucoup de familles peuvent enfin voyager.",
    "Toutefois, il ne faut pas oublier leur coût caché : bagages payants, aéroports éloignés et un impact important sur l'environnement. Pour des distances moyennes, le train reste souvent plus agréable.",
    "En somme, le low-cost est intéressant pour de petits voyages, à condition de bien comparer les prix."],
    'w': [["à bas prix", "low-cost"], ["un tarif imbattable", "an unbeatable price"], ["reconnaître", "to admit"], ["convenir à", "to suit"], ["l'inconfort", "discomfort"], ["dans certains cas", "in some cases"], ["se passer de", "to do without"], ["un coût caché", "a hidden cost"], ["des bagages payants", "paid luggage"], ["en somme", "all in all"]]}
M['W3.5'] = {'a': [
    "Les documents s'interrogent sur la place des cuisiniers amateurs. Le premier estime que, même s'ils réussissent certaines recettes, il leur manque la technique : seule une formation et de l'expérience font un vrai cuisinier. Le second montre au contraire que des amateurs formés sur internet peuvent devenir célèbres, et même professionnels.",
    "À mon sens, les deux parcours sont possibles. D'abord, internet a rendu la cuisine accessible à tous : des milliers de vidéos expliquent gratuitement les gestes de base, et certains amateurs ont un vrai talent.",
    "Néanmoins, travailler dans un restaurant demande bien plus que de bonnes recettes : il faut gérer le stress, l'hygiène et une équipe. Ces compétences s'apprennent surtout en école ou en cuisine.",
    "Finalement, la passion peut ouvrir la porte, mais la formation reste indispensable pour en faire un métier."],
    'w': [["s'interroger sur", "to question, to look at"], ["estimer que", "to consider that"], ["il leur manque…", "they lack…"], ["une formation", "training"], ["à mon sens", "in my view"], ["un parcours", "a path, a career route"], ["les gestes de base", "the basic techniques"], ["néanmoins", "nevertheless"], ["gérer le stress", "to handle stress"], ["indispensable", "essential"]]}

# Merge the other batches (w_models_*.py each fills a dict named M)
for f in sorted(glob.glob(os.path.join(HERE, 'w_models_*.py'))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    M.update(mod.M)

if __name__ == '__main__':
    out = os.path.join(HERE, '..', '..', 'content', 'tcf', 'w-models.json')
    keys = sorted(M, key=lambda k: (k[:2], int(k.split('.')[1])))
    json.dump({k: M[k] for k in keys}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    import re
    wc = lambda m: len(re.findall(r"[\w'’-]+", ' '.join(m['a'])))
    for t in ('W1', 'W2', 'W3'):
        ks = [k for k in keys if k.startswith(t)]
        if ks: print(t, len(ks), 'models · words', min(wc(M[k]) for k in ks), '-', max(wc(M[k]) for k in ks))
