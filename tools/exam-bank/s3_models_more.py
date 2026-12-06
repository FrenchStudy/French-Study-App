# More Tâche 3 model answers, merged into content/tcf/s3-models.json (keyed by past-exam number).
# a: 6 parts (intro, opinion, argument 1, argument 2, concession, conclusion); w: 10 words; s: 5 useful sentences;
# x: advanced structures [label, example]. Batch 1 here: 5 Dec 2026 (questions 51–64 by exam frequency).
import json, os
P = os.path.join(os.path.dirname(__file__), '../../content/tcf/s3-models.json')
M = json.load(open(P))
def add(n, a, w, s, x):
    M[str(n)] = dict(a=a, w=[t.split(' | ') for t in w], s=s, x=[t.split(' | ') for t in x])

add(51, [
"La question de savoir s'il faut regarder les actualités à la télévision fait débat, surtout à une époque où les mauvaises nouvelles semblent ne jamais s'arrêter.",
"Pour ma part, je comprends ceux qui refusent de les regarder, même si je ne pense pas qu'il soit bon de se couper complètement de l'information.",
"D'abord, ce qui pousse beaucoup de gens à éteindre la télévision, c'est l'angoisse. Les journaux télévisés montrent surtout des guerres, des catastrophes et des crimes, si bien qu'on finit par avoir une vision très sombre du monde. Une amie à moi a arrêté de les regarder et elle dort beaucoup mieux.",
"Ensuite, en choisissant d'autres sources, comme la radio, les journaux ou des sites sérieux, on peut rester informé sans subir des images choquantes. On choisit aussi le moment et la quantité d'information, ce qui est plus sain.",
"Certes, bien que ce choix soit compréhensible, il n'en reste pas moins qu'un citoyen doit savoir ce qui se passe, par exemple avant une élection. Celui qui ignore tout de l'actualité risque d'être plus facilement manipulé.",
"En définitive, l'essentiel est que chacun reste informé, mais de la façon qui lui convient. Refuser la télévision, oui ; refuser l'information, non."],
["les actualités | the news","le journal télévisé | TV news","l'angoisse | anxiety","une source d'information | news source","être informé(e) | to be informed","une image choquante | a shocking image","se couper de | to cut oneself off from","l'actualité | current affairs","un citoyen | a citizen","manipuler | to manipulate"],
["On peut s'informer sans regarder la télévision.","Les mauvaises nouvelles peuvent provoquer de l'anxiété.","Il faut choisir des sources fiables.","Un citoyen informé vote mieux.","L'important est de garder un équilibre."],
["Bien que + subjonctif | Bien que ce choix soit compréhensible, il n'en reste pas moins que…","Mise en relief | Ce qui pousse beaucoup de gens à éteindre la télévision, c'est l'angoisse.","Gérondif | En choisissant d'autres sources, on peut rester informé.","Si bien que (conséquence) | …si bien qu'on finit par avoir une vision très sombre du monde."])

add(52, [
"On entend souvent dire qu'on pourrait vivre sans médicaments, en mangeant bien et en faisant du sport. Pourtant, la réalité est plus nuancée.",
"Personnellement, je ne pense pas qu'on puisse vivre entièrement sans médicaments, mais je suis convaincu(e) qu'on en prend souvent trop.",
"D'abord, il y a des maladies dont on ne peut pas guérir sans traitement. Un diabétique a besoin d'insuline, et une infection grave nécessite des antibiotiques. Sans les vaccins et les médicaments, l'espérance de vie serait beaucoup plus courte qu'aujourd'hui.",
"Ensuite, il est vrai qu'en adoptant une bonne hygiène de vie, on peut éviter beaucoup de problèmes. Si l'on dormait mieux et qu'on mangeait plus sainement, on aurait sans doute moins besoin de somnifères ou de médicaments contre le stress.",
"Certes, certaines personnes se soignent avec des plantes ou des méthodes naturelles, et cela peut marcher pour de petits maux. Toutefois, ce serait dangereux de refuser un traitement efficace quand on est vraiment malade.",
"En somme, il faudrait que chacun utilise les médicaments de façon raisonnable : ni trop, ni pas assez, et toujours sur l'avis d'un médecin."],
["un médicament | a medicine","un traitement | a treatment","guérir | to cure / recover","l'espérance de vie | life expectancy","un vaccin | a vaccine","l'hygiène de vie | lifestyle","se soigner | to treat oneself","un effet secondaire | a side effect","la médecine douce | alternative medicine","une ordonnance | a prescription"],
["Les médicaments ont sauvé des millions de vies.","On prend parfois des médicaments par habitude.","Une bonne hygiène de vie aide à rester en bonne santé.","Il ne faut jamais arrêter un traitement sans avis médical.","Les plantes ne remplacent pas toujours les médicaments."],
["Pronom relatif « dont » | Il y a des maladies dont on ne peut pas guérir sans traitement.","Si + imparfait → conditionnel | Si l'on dormait mieux, on aurait moins besoin de somnifères.","Il faudrait que + subjonctif | Il faudrait que chacun utilise les médicaments de façon raisonnable.","Je ne pense pas que + subjonctif | Je ne pense pas qu'on puisse vivre entièrement sans médicaments."])

add(53, [
"La question de savoir s'il faut bien connaître son pays d'accueil avant d'immigrer fait débat, surtout à une époque où tant de personnes changent de pays.",
"Pour ma part, je suis convaincu(e) que c'est essentiel, même si on ne peut jamais tout savoir avant d'arriver.",
"D'abord, connaître le pays permet d'éviter de mauvaises surprises. Avant de venir au Canada, je me suis renseigné(e) sur le climat, le coût de la vie et le marché du travail, si bien que j'ai pu préparer mon budget et mes vêtements d'hiver.",
"Ensuite, ce qui facilite vraiment l'intégration, c'est de comprendre la culture et les valeurs du pays. En apprenant les codes sociaux, par exemple la ponctualité ou la façon de saluer, on évite des malentendus et on se fait accepter plus vite.",
"Il est vrai que certaines choses ne s'apprennent que sur place : l'accent, l'humour, les habitudes du quotidien. Cependant, bien qu'on découvre beaucoup en vivant dans le pays, une bonne préparation rend les premiers mois beaucoup moins difficiles.",
"Tout bien considéré, je dirais qu'il est indispensable de se renseigner avant de partir, tout en restant ouvert à ce qu'on découvrira une fois arrivé."],
["le pays d'accueil | host country","immigrer | to immigrate","se renseigner | to find out / research","le coût de la vie | cost of living","l'intégration | integration","les codes sociaux | social norms","un malentendu | a misunderstanding","les valeurs | values","s'adapter | to adapt","sur place | on site"],
["Se renseigner avant de partir évite de mauvaises surprises.","Comprendre la culture facilite l'intégration.","Certaines choses ne s'apprennent que sur place.","Apprendre la langue est la première étape.","Il faut rester ouvert et curieux."],
["Gérondif | En apprenant les codes sociaux, on évite des malentendus.","Mise en relief | Ce qui facilite vraiment l'intégration, c'est de comprendre la culture.","Bien que + subjonctif | Bien qu'on découvre beaucoup sur place, une bonne préparation aide.","Tout en + participe | …tout en restant ouvert à ce qu'on découvrira."])

add(54, [
"On entend souvent dire qu'il ne faut pas mélanger le travail et les relations personnelles. Pourtant, beaucoup d'entreprises familiales fonctionnent très bien.",
"Pour ma part, je pense qu'il vaut mieux éviter de travailler avec des proches, à moins que les règles soient très claires dès le départ.",
"D'abord, le risque principal, c'est le conflit. Si un ami ne fait pas bien son travail, il est très difficile de le lui dire sans abîmer l'amitié. Un de mes cousins a ouvert un restaurant avec son meilleur ami : après deux ans, ils ne se parlaient plus.",
"Ensuite, travailler avec sa famille empêche parfois de séparer vie professionnelle et vie privée. En parlant du travail pendant les repas de famille, on finit par ne plus jamais se reposer.",
"Certes, travailler avec des gens qu'on connaît bien a des avantages : la confiance, la motivation commune et une bonne communication. Il n'en reste pas moins que, quand les choses vont mal, les dégâts sont doubles.",
"En définitive, ce n'est pas impossible, mais il faudrait que les rôles, l'argent et les responsabilités soient fixés par écrit pour que l'amitié survive aux difficultés."],
["une entreprise familiale | family business","un proche | a close friend / relative","un conflit | a conflict","abîmer | to damage","la confiance | trust","séparer vie professionnelle et vie privée | to separate work and private life","les responsabilités | responsibilities","un associé | a business partner","fixer par écrit | to put in writing","les dégâts | damage"],
["Il est difficile de critiquer un ami au travail.","La confiance est un grand avantage.","Il faut fixer les règles dès le départ.","L'argent peut détruire une amitié.","On risque de ne plus séparer travail et vie privée."],
["À moins que + subjonctif | …à moins que les règles soient très claires.","Mise en relief | Le risque principal, c'est le conflit.","Gérondif | En parlant du travail pendant les repas, on ne se repose plus.","Pour que + subjonctif | …pour que l'amitié survive aux difficultés."])

add(56, [
"La question de savoir comment intégrer les nouveaux employés est essentielle, surtout à une époque où les gens changent souvent d'emploi.",
"Selon moi, les entreprises ont tout intérêt à bien accueillir leurs nouvelles recrues, car un employé bien intégré est plus motivé et reste plus longtemps.",
"D'abord, il faudrait que chaque nouvel employé ait un parrain ou une marraine, c'est-à-dire un collègue expérimenté à qui il peut poser ses questions. Dans mon ancienne entreprise, ce système m'a permis de comprendre en une semaine ce qui m'aurait pris un mois seul(e).",
"Ensuite, l'entreprise peut organiser une vraie journée d'accueil : visite des locaux, présentation des équipes, explication des outils. En donnant toutes ces informations dès le début, on évite que le nouveau se sente perdu ou gêné de demander.",
"Certes, l'intégration dépend aussi de l'employé lui-même, qui doit se montrer curieux et ouvert. Toutefois, bien qu'il ait sa part de responsabilité, c'est à l'entreprise de créer un cadre accueillant.",
"En somme, un bon accueil ne coûte pas cher et rapporte beaucoup : des employés plus heureux, plus efficaces et plus fidèles."],
["un nouvel employé | a new employee","une recrue | a recruit","l'accueil | onboarding / welcome","un parrain / une marraine | a mentor (buddy)","les locaux | premises","s'intégrer | to fit in","la formation | training","l'ambiance | atmosphere","fidèle | loyal","un cadre accueillant | a welcoming environment"],
["Un employé bien accueilli reste plus longtemps.","Un collègue référent aide beaucoup au début.","La première semaine est décisive.","Il faut oser poser des questions.","Un bon accueil améliore l'ambiance."],
["Il faudrait que + subjonctif | Il faudrait que chaque nouvel employé ait un parrain.","Pronom relatif « à qui » | …un collègue expérimenté à qui il peut poser ses questions.","Conditionnel passé | …ce qui m'aurait pris un mois seul(e).","Éviter que + subjonctif | On évite que le nouveau se sente perdu."])

add(58, [
"La question de savoir s'il faut une journée consacrée aux droits des femmes revient chaque année le 8 mars, à une époque où l'égalité semble acquise pour certains.",
"Pour ma part, je suis convaincu(e) que cette journée reste importante, même si l'égalité doit évidemment se construire tous les jours.",
"D'abord, ce qui rend cette journée utile, c'est qu'elle rappelle des inégalités dont on parle peu le reste de l'année. Par exemple, les femmes gagnent encore souvent moins que les hommes pour le même travail, et elles sont moins nombreuses aux postes de direction.",
"Ensuite, cette journée permet de penser aux femmes des pays où leurs droits fondamentaux ne sont pas respectés : l'accès à l'école, le droit de travailler ou de choisir son mari. En les mettant en lumière, on peut sensibiliser le public et soutenir les associations.",
"Certes, certains disent qu'une seule journée ne change rien, et qu'elle est parfois devenue commerciale, avec des fleurs et des promotions. Il est vrai que, si elle se limitait à cela, elle perdrait son sens.",
"En définitive, l'essentiel est que cette journée serve de point de départ à des actions concrètes, pour qu'un jour elle ne soit plus nécessaire."],
["les droits des femmes | women's rights","l'égalité | equality","une inégalité | an inequality","l'écart salarial | pay gap","un poste de direction | a management position","les droits fondamentaux | fundamental rights","sensibiliser | to raise awareness","soutenir | to support","une association | an organisation","la discrimination | discrimination"],
["L'égalité n'est pas encore totale.","Cette journée attire l'attention des médias.","Il faut agir toute l'année, pas un seul jour.","Dans certains pays, les femmes n'ont pas accès à l'école.","Les hommes aussi doivent s'engager."],
["Mise en relief + dont | Ce qui rend cette journée utile, c'est qu'elle rappelle des inégalités dont on parle peu.","Gérondif | En les mettant en lumière, on peut sensibiliser le public.","Si + imparfait → conditionnel | Si elle se limitait à cela, elle perdrait son sens.","L'essentiel est que + subjonctif | L'essentiel est que cette journée serve de point de départ."])

add(59, [
"La question de savoir s'il est facile de se faire des amis dans un nouveau pays touche beaucoup d'immigrants, surtout dans les premiers mois.",
"Selon moi, ce n'est pas facile au début, mais c'est tout à fait possible à condition de faire des efforts.",
"D'abord, la langue est souvent un obstacle. Même quand on parle bien français, on ne comprend pas toujours l'humour ou les expressions familières, si bien qu'on se sent un peu à l'écart dans les conversations de groupe.",
"Ensuite, les adultes ont déjà leur cercle d'amis, leur famille et leurs habitudes. Il est donc rare qu'ils cherchent de nouvelles amitiés. Ce qui m'a aidé(e), personnellement, c'est de m'inscrire à un club de randonnée : en partageant une activité, on crée des liens beaucoup plus naturellement.",
"Il est vrai que certaines personnes s'intègrent très vite, surtout si elles ont des enfants qui vont à l'école ou un travail avec une bonne ambiance. Néanmoins, même dans ce cas, il faut du temps pour qu'une simple connaissance devienne un véritable ami.",
"En somme, se faire des amis dans un nouveau pays demande de la patience et de l'initiative, mais c'est l'une des clés d'une intégration réussie."],
["se faire des amis | to make friends","un immigrant | an immigrant","un obstacle | an obstacle","se sentir à l'écart | to feel left out","un cercle d'amis | a circle of friends","créer des liens | to build connections","une connaissance | an acquaintance","s'intégrer | to integrate","le bénévolat | volunteering","l'initiative | initiative"],
["Au début, on se sent souvent seul.","Les activités de groupe facilitent les rencontres.","Il faut oser faire le premier pas.","Le bénévolat est un bon moyen de rencontrer du monde.","Une vraie amitié prend du temps."],
["À condition de + infinitif | …c'est possible à condition de faire des efforts.","Si bien que | …si bien qu'on se sent un peu à l'écart.","Gérondif | En partageant une activité, on crée des liens.","Pour que + subjonctif | Il faut du temps pour qu'une connaissance devienne un ami."])

add(60, [
"La question du rôle économique du tourisme est importante, surtout à une époque où des millions de personnes voyagent chaque année.",
"Pour ma part, je suis convaincu(e) que le tourisme est un moteur essentiel de l'économie, même s'il doit être bien géré.",
"D'abord, le tourisme crée de nombreux emplois : dans les hôtels, les restaurants, les transports, les musées ou les boutiques. Au Québec, par exemple, des régions entières comme la Gaspésie vivent en grande partie grâce aux visiteurs de l'été.",
"Ensuite, l'argent dépensé par les touristes permet de développer les infrastructures. En construisant des routes, des aéroports ou des centres culturels pour les visiteurs, l'État améliore aussi la vie des habitants. De plus, le tourisme fait connaître la culture du pays à l'étranger, ce qui peut attirer des investisseurs.",
"Certes, le tourisme de masse a aussi des inconvénients : la pollution, la hausse des loyers et la perte d'authenticité de certains quartiers. Bien que ces problèmes soient réels, ils peuvent être limités par une bonne politique touristique.",
"En définitive, le tourisme contribue largement au développement d'un pays, à condition qu'il soit durable et qu'il profite vraiment à la population locale."],
["le tourisme | tourism","un moteur économique | an economic driver","créer des emplois | to create jobs","les infrastructures | infrastructure","un investisseur | an investor","le tourisme de masse | mass tourism","la hausse des loyers | rising rents","durable | sustainable","la population locale | local population","les retombées économiques | economic benefits"],
["Le tourisme crée beaucoup d'emplois.","Les touristes dépensent de l'argent dans l'économie locale.","Il faut protéger les sites naturels.","Le tourisme fait connaître la culture du pays.","Un tourisme durable profite à tous."],
["Gérondif | En construisant des routes, l'État améliore la vie des habitants.","Bien que + subjonctif | Bien que ces problèmes soient réels, ils peuvent être limités.","À condition que + subjonctif | …à condition qu'il soit durable.","Relatif « ce qui » | …ce qui peut attirer des investisseurs."])

add(61, [
"La question de savoir si l'État devrait interdire le tabac et l'alcool fait débat, surtout à une époque où ces produits causent encore des millions de morts.",
"Pour ma part, je ne pense pas qu'une interdiction totale soit une bonne solution, même si je suis favorable à des règles plus strictes.",
"D'abord, l'histoire montre que l'interdiction ne fonctionne pas toujours. Pendant la prohibition aux États-Unis, l'alcool n'a pas disparu : il a été vendu illégalement, si bien que les organisations criminelles se sont enrichies. Il est probable que la même chose se produirait aujourd'hui.",
"Ensuite, ce qui me semble plus efficace, c'est la prévention. En augmentant les taxes, en interdisant la publicité et en informant les jeunes dès l'école, on réduit la consommation sans priver les adultes de leur liberté. Au Canada, les paquets de cigarettes neutres avec des images choquantes ont déjà fait baisser le tabagisme.",
"Certes, l'État doit protéger la santé publique, et les soins liés au tabac et à l'alcool coûtent très cher à la société. Toutefois, bien que ces produits soient dangereux, chaque adulte doit garder le droit de faire ses propres choix.",
"En somme, il faudrait que l'État encadre fortement la vente de ces produits, sans aller jusqu'à les interdire."],
["interdire | to ban","le tabac | tobacco","la prohibition | prohibition","illégalement | illegally","la prévention | prevention","le tabagisme | smoking","une taxe | a tax","la santé publique | public health","la liberté individuelle | individual freedom","encadrer | to regulate"],
["L'interdiction crée souvent un marché noir.","La prévention est plus efficace que la répression.","Les taxes font baisser la consommation.","Il faut protéger les jeunes.","Chaque adulte est responsable de ses choix."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'une interdiction totale soit une bonne solution.","Si bien que | …si bien que les organisations criminelles se sont enrichies.","Gérondif | En augmentant les taxes, on réduit la consommation.","Il faudrait que + subjonctif | Il faudrait que l'État encadre fortement la vente."])

add(62, [
"Le développement de l'agriculture biologique est un sujet important, surtout à une époque où l'on s'inquiète de plus en plus de ce qu'on mange et de l'état de la planète.",
"Pour ma part, j'y suis très favorable, même si je pense qu'il faut le rendre plus accessible.",
"D'abord, l'agriculture biologique protège l'environnement. Comme elle n'utilise pas de pesticides chimiques, elle préserve les sols, l'eau et les abeilles, dont nous avons besoin pour polliniser les cultures.",
"Ensuite, elle est meilleure pour la santé des consommateurs et aussi des agriculteurs, qui ne sont plus exposés à des produits toxiques. En achetant bio et local, on soutient en plus les petits producteurs de sa région.",
"Certes, les produits bio coûtent souvent plus cher, si bien que beaucoup de familles ne peuvent pas se les offrir. Il est vrai aussi que les rendements sont parfois plus faibles. Néanmoins, si l'État aidait davantage les agriculteurs bio, les prix pourraient baisser.",
"En définitive, l'agriculture biologique représente l'avenir, à condition qu'elle ne reste pas un luxe réservé à quelques-uns."],
["l'agriculture biologique | organic farming","un pesticide | a pesticide","les sols | soil","polliniser | to pollinate","un agriculteur | a farmer","un producteur local | a local producer","le rendement | yield","le consommateur | consumer","accessible | affordable / accessible","une subvention | a subsidy"],
["Le bio protège la biodiversité.","Les produits bio sont souvent plus chers.","Acheter local soutient les agriculteurs de la région.","L'État devrait aider les agriculteurs bio.","Manger sain est un droit, pas un luxe."],
["Pronom relatif « dont » | …les abeilles, dont nous avons besoin pour polliniser les cultures.","Gérondif | En achetant bio et local, on soutient les petits producteurs.","Si + imparfait → conditionnel | Si l'État aidait davantage les agriculteurs, les prix pourraient baisser.","À condition que + subjonctif | …à condition qu'elle ne reste pas un luxe."])

add(63, [
"La question de savoir si Internet a changé nos comportements au travail paraît presque évidente, surtout à une époque où presque tout passe par un écran.",
"Pour ma part, je suis convaincu(e) qu'Internet a profondément transformé notre façon de travailler, en bien comme en mal.",
"D'abord, Internet a rendu le travail plus rapide et plus flexible. Grâce aux courriels, aux visioconférences et au partage de documents, on peut collaborer avec des collègues à l'autre bout du monde. Le télétravail, qui était rare il y a vingt ans, est devenu courant.",
"Ensuite, ce qui a vraiment changé, c'est notre rapport au temps. Comme on reçoit des messages à toute heure, beaucoup d'employés ont du mal à se déconnecter le soir, si bien que la frontière entre vie privée et vie professionnelle s'efface.",
"Certes, Internet apporte aussi des distractions : les réseaux sociaux ou les vidéos peuvent faire baisser la concentration. Il n'en reste pas moins que, bien utilisé, c'est un outil extraordinaire.",
"En somme, Internet a modifié nos comportements de façon irréversible ; l'essentiel est que nous apprenions à l'utiliser sans en devenir esclaves."],
["le télétravail | remote work","une visioconférence | video call","collaborer | to collaborate","se déconnecter | to disconnect","le droit à la déconnexion | right to disconnect","la frontière | boundary","la concentration | concentration","un outil | a tool","la productivité | productivity","s'effacer | to fade away"],
["Internet permet de travailler à distance.","On reçoit des courriels à toute heure.","Il est difficile de se déconnecter.","Les réseaux sociaux peuvent distraire au travail.","Il faut apprendre à bien utiliser les outils numériques."],
["Mise en relief | Ce qui a vraiment changé, c'est notre rapport au temps.","Si bien que | …si bien que la frontière entre vie privée et vie professionnelle s'efface.","Il n'en reste pas moins que | Il n'en reste pas moins que c'est un outil extraordinaire.","L'essentiel est que + subjonctif | L'essentiel est que nous apprenions à l'utiliser."])

add(64, [
"La question de savoir si nos petits gestes peuvent sauver la planète fait débat, surtout à une époque où le climat change si vite.",
"Pour ma part, je suis convaincu(e) que chacun doit agir, même si je ne pense pas que les individus puissent tout résoudre seuls.",
"D'abord, les petits gestes, multipliés par des millions de personnes, ont un vrai impact. Si chaque famille triait ses déchets, réduisait sa consommation d'eau et prenait moins la voiture, les émissions baisseraient de façon importante.",
"Ensuite, ces gestes changent les mentalités. En apprenant aux enfants à éteindre la lumière ou à éviter le plastique, on forme des citoyens plus conscients, qui exigeront demain des politiques plus ambitieuses.",
"Certes, les plus grands pollueurs sont les industries et les transports internationaux, si bien que les efforts individuels ne suffisent pas. Il est vrai qu'éteindre la lumière ne compensera jamais une centrale à charbon.",
"Tout bien considéré, les petits gestes sont nécessaires mais pas suffisants : il faudrait que les gouvernements et les entreprises agissent aussi, pour que nos efforts aient un véritable sens."],
["un petit geste | a small action","trier ses déchets | to sort one's waste","les émissions de CO2 | CO2 emissions","réduire sa consommation | to reduce consumption","les mentalités | mindsets","un pollueur | a polluter","une centrale à charbon | a coal power plant","le réchauffement climatique | global warming","conscient(e) | aware","l'empreinte carbone | carbon footprint"],
["Chaque geste compte.","Les entreprises polluent plus que les particuliers.","Il faut éduquer les enfants dès le plus jeune âge.","Les gouvernements doivent montrer l'exemple.","Agir ensemble, c'est plus efficace."],
["Je ne pense pas que + subjonctif | Je ne pense pas que les individus puissent tout résoudre seuls.","Si + imparfait → conditionnel | Si chaque famille triait ses déchets, les émissions baisseraient.","Gérondif | En apprenant aux enfants à éteindre la lumière, on forme des citoyens conscients.","Pour que + subjonctif | …pour que nos efforts aient un véritable sens."])

# ---- Batch 2 (5 Dec 2026): questions 65–76 ----
add(65, [
"On entend souvent dire qu'Internet a transformé le monde en un « village global ». Pourtant, la réalité est plus nuancée.",
"Pour ma part, je suis convaincu(e) qu'Internet a rapproché les gens, même si je ne pense pas qu'il ait supprimé toutes les distances.",
"D'abord, Internet permet de communiquer instantanément avec n'importe qui. Grâce aux appels vidéo, je parle chaque semaine avec ma famille restée dans mon pays, ce qui aurait été impossible ou très cher il y a trente ans.",
"Ensuite, l'information circule partout en quelques secondes. Ce qui se passe à l'autre bout du monde est connu immédiatement, si bien qu'on se sent concerné par des événements lointains, comme un village où tout le monde sait tout.",
"Certes, bien qu'Internet nous relie, il n'en reste pas moins que des milliards de personnes n'y ont pas encore accès. De plus, on peut avoir des centaines d'amis en ligne et se sentir seul dans son propre quartier.",
"En définitive, Internet a créé un village, mais un village inégal : l'essentiel est que chacun puisse y avoir accès et que les liens virtuels ne remplacent pas les vrais."],
["le village global | global village","communiquer | to communicate","instantanément | instantly","un appel vidéo | video call","circuler | to circulate","se sentir concerné(e) | to feel involved","la fracture numérique | digital divide","relier | to connect","virtuel(le) | virtual","l'accès à Internet | Internet access"],
["Internet rapproche les familles éloignées.","L'information circule en quelques secondes.","Tout le monde n'a pas accès à Internet.","On peut se sentir seul malgré les réseaux sociaux.","Les liens réels restent indispensables."],
["Je ne pense pas que + subjonctif passé | Je ne pense pas qu'il ait supprimé toutes les distances.","Conditionnel passé | …ce qui aurait été impossible il y a trente ans.","Bien que + subjonctif | Bien qu'Internet nous relie, il n'en reste pas moins que…","L'essentiel est que + subjonctif | L'essentiel est que chacun puisse y avoir accès."])

add(66, [
"La question de savoir si l'on peut choisir de ne pas avoir d'enfants fait débat, surtout à une époque où de plus en plus de couples font ce choix.",
"Pour ma part, je pense que c'est une décision personnelle qui doit être respectée, même si elle surprend encore beaucoup de gens.",
"D'abord, avoir un enfant est un engagement pour toute la vie. Il vaut mieux ne pas en avoir que d'en avoir un sans vraiment le désirer. Une personne qui ne se sent pas prête a raison d'être honnête avec elle-même.",
"Ensuite, les raisons de ce choix sont souvent réfléchies : la carrière, le coût de la vie, ou encore l'inquiétude pour l'avenir de la planète. En consacrant leur temps à d'autres projets, ces personnes peuvent aussi être très utiles à la société, par exemple dans le bénévolat.",
"Certes, dans certaines cultures, ne pas avoir d'enfants est mal vu, et certains disent que ces personnes le regretteront en vieillissant. Il est vrai que la question de la solitude peut se poser. Toutefois, bien que ce risque existe, avoir des enfants ne garantit pas de ne jamais être seul.",
"En somme, il me semble essentiel que chacun puisse choisir librement, sans être jugé, car il n'y a pas une seule façon de réussir sa vie."],
["un choix personnel | a personal choice","un engagement | a commitment","désirer | to want","se sentir prêt(e) | to feel ready","la carrière | career","le coût de la vie | cost of living","être mal vu | to be frowned upon","regretter | to regret","la solitude | loneliness","juger | to judge"],
["C'est un choix qui appartient à chacun.","Avoir un enfant est une grande responsabilité.","La pression sociale reste forte.","On peut être heureux sans enfants.","Il ne faut pas juger les autres."],
["Il vaut mieux … que de … | Il vaut mieux ne pas en avoir que d'en avoir un sans le désirer.","Gérondif | En consacrant leur temps à d'autres projets, ces personnes sont utiles.","Bien que + subjonctif | Bien que ce risque existe, avoir des enfants ne garantit rien.","Il est essentiel que + subjonctif | Il me semble essentiel que chacun puisse choisir librement."])

add(67, [
"La question de savoir si les journaux télévisés doivent montrer des images violentes fait débat, surtout à une époque où ces images circulent déjà partout sur les réseaux sociaux.",
"Pour ma part, je pense qu'il faudrait les limiter fortement, même si je ne crois pas qu'on puisse les supprimer complètement.",
"D'abord, ces images peuvent choquer les enfants, qui regardent souvent le journal avec leurs parents à l'heure du repas. Un enfant qui voit des scènes de guerre ou d'accident peut faire des cauchemars ou devenir anxieux.",
"Ensuite, à force de voir de la violence, on finit par s'y habituer, si bien que les images ne nous touchent plus. Ce qui devait réveiller notre conscience finit par nous rendre indifférents.",
"Certes, certaines images sont nécessaires pour montrer la réalité. Sans les photos de certaines guerres, l'opinion publique n'aurait peut-être pas réagi. Il n'en reste pas moins qu'on peut informer sans tout montrer, par exemple en prévenant les téléspectateurs ou en floutant les scènes les plus dures.",
"Tout bien considéré, l'essentiel est que les journalistes trouvent un équilibre entre le devoir d'informer et le respect des victimes et du public."],
["le journal télévisé | TV news","une image violente | a violent image","choquer | to shock","un cauchemar | a nightmare","s'habituer à | to get used to","indifférent(e) | indifferent","l'opinion publique | public opinion","flouter | to blur","le devoir d'informer | duty to inform","un téléspectateur | a viewer"],
["Les enfants regardent souvent le journal en famille.","Trop de violence nous rend indifférents.","Certaines images ont changé l'histoire.","On peut prévenir avant de montrer une scène choquante.","Il faut respecter les victimes."],
["Il faudrait + conditionnel | Il faudrait les limiter fortement.","Si bien que | …si bien que les images ne nous touchent plus.","Conditionnel passé | Sans ces photos, l'opinion publique n'aurait peut-être pas réagi.","Gérondif | On peut informer en prévenant les téléspectateurs."])

add(68, [
"La question de savoir s'il est bon d'exercer plusieurs métiers dans sa carrière se pose de plus en plus, surtout à une époque où les métiers changent si vite.",
"Pour ma part, je suis convaincu(e) que c'est une bonne chose, à condition que ces changements soient choisis et non subis.",
"D'abord, changer de métier permet d'éviter la routine et l'ennui. Quelqu'un qui fait le même travail pendant quarante ans risque de perdre sa motivation. Mon oncle, par exemple, a été comptable, puis il est devenu enseignant à cinquante ans, et il dit qu'il n'a jamais été aussi heureux.",
"Ensuite, en exerçant plusieurs métiers, on développe des compétences variées qui rendent plus adaptable. Sur un marché du travail incertain, c'est un véritable atout.",
"Certes, changer souvent de métier peut inquiéter les employeurs, qui préfèrent parfois les profils stables. De plus, se reconvertir demande du temps et de l'argent pour se former. Néanmoins, ces obstacles peuvent être surmontés si l'on est bien accompagné.",
"En somme, exercer plusieurs métiers enrichit la vie professionnelle, pourvu que chaque changement corresponde à un vrai projet."],
["exercer un métier | to work in a profession","se reconvertir | to change careers","la routine | routine","l'ennui | boredom","une compétence | a skill","adaptable | adaptable","un atout | an asset","un profil stable | a stable profile","se former | to train","subir | to undergo (unwillingly)"],
["Changer de métier évite la routine.","Chaque expérience apporte de nouvelles compétences.","Une reconversion demande du courage.","Les employeurs apprécient la polyvalence.","Il faut avoir un vrai projet."],
["À condition que + subjonctif | …à condition que ces changements soient choisis.","Gérondif | En exerçant plusieurs métiers, on développe des compétences variées.","Relatif « qui » + conditionnel | …les employeurs, qui préfèrent parfois les profils stables.","Pourvu que + subjonctif | …pourvu que chaque changement corresponde à un vrai projet."])

add(69, [
"On entend souvent dire que l'État devrait tout gérer. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je suis d'accord avec cette affirmation : l'État ne peut pas tout contrôler, et ce n'est d'ailleurs pas souhaitable.",
"D'abord, il est matériellement impossible de tout surveiller. Même avec beaucoup de policiers et d'inspecteurs, l'État ne peut pas vérifier chaque comportement. C'est pourquoi la société repose aussi sur la responsabilité de chaque citoyen.",
"Ensuite, un État qui voudrait tout contrôler menacerait nos libertés. Si le gouvernement décidait de ce qu'on mange, de ce qu'on lit ou de ce qu'on dit, nous vivrions dans un régime autoritaire. Ce qui fait la force d'une démocratie, c'est justement l'équilibre entre règles et liberté.",
"Certes, il y a des domaines dont l'État doit absolument s'occuper : la sécurité, la santé publique ou l'éducation. Bien qu'il ne puisse pas tout faire, il a le devoir de protéger les plus faibles.",
"En définitive, l'État doit fixer un cadre, mais il faudrait que les citoyens, les associations et les entreprises prennent aussi leur part de responsabilité."],
["l'État | the state","contrôler | to control","surveiller | to monitor","la responsabilité | responsibility","un citoyen | a citizen","menacer | to threaten","les libertés | freedoms","un régime autoritaire | an authoritarian regime","la démocratie | democracy","fixer un cadre | to set a framework"],
["L'État ne peut pas être partout.","Trop de contrôle menace la liberté.","Chaque citoyen a sa part de responsabilité.","L'État doit protéger les plus faibles.","Les associations jouent un rôle important."],
["Si + imparfait → conditionnel | Si le gouvernement décidait de tout, nous vivrions dans un régime autoritaire.","Mise en relief | Ce qui fait la force d'une démocratie, c'est l'équilibre.","Pronom relatif « dont » | Il y a des domaines dont l'État doit s'occuper.","Bien que + subjonctif | Bien qu'il ne puisse pas tout faire, il a le devoir de protéger."])

add(70, [
"La question de savoir si les adultes jugent les jeunes de façon pessimiste n'est pas nouvelle : déjà dans l'Antiquité, on se plaignait de « la jeunesse d'aujourd'hui ».",
"Pour ma part, je suis plutôt d'accord : beaucoup d'adultes ont un regard trop négatif sur les jeunes, même si ce n'est pas le cas de tous.",
"D'abord, on reproche souvent aux jeunes de passer leur vie sur leur téléphone et de ne pas faire d'efforts. Pourtant, ce sont eux qui manifestent pour le climat, qui font du bénévolat et qui apprennent seuls des compétences sur Internet.",
"Ensuite, ce pessimisme vient souvent de la peur du changement. Les adultes comparent les jeunes à ce qu'ils étaient eux-mêmes, si bien que tout ce qui est différent leur paraît moins bien.",
"Certes, certaines inquiétudes sont légitimes, comme l'isolement ou la dépendance aux écrans. Il n'en reste pas moins qu'une génération qu'on critique sans arrêt risque de perdre confiance en elle.",
"En somme, il faudrait que les adultes fassent davantage confiance aux jeunes et les écoutent, car c'est eux qui construiront le monde de demain."],
["un regard pessimiste | a pessimistic view","la jeunesse | youth","reprocher à | to criticise","manifester | to demonstrate","le bénévolat | volunteering","la peur du changement | fear of change","légitime | legitimate","la dépendance aux écrans | screen addiction","une génération | a generation","faire confiance à | to trust"],
["Chaque génération critique la suivante.","Les jeunes s'engagent pour le climat.","Il faut écouter les jeunes.","Les écrans posent de vrais problèmes.","Les jeunes construiront le monde de demain."],
["Mise en relief | Ce sont eux qui manifestent pour le climat.","Si bien que | …si bien que tout ce qui est différent leur paraît moins bien.","Il n'en reste pas moins que | Il n'en reste pas moins qu'une génération critiquée perd confiance.","Il faudrait que + subjonctif | Il faudrait que les adultes fassent davantage confiance aux jeunes."])

add(71, [
"L'idée que tout le monde devrait avoir le même salaire dans une entreprise peut sembler juste, surtout à une époque où les écarts de salaire sont parfois énormes.",
"Pour ma part, je ne pense pas que ce soit une bonne idée, même si je suis convaincu(e) que les écarts actuels sont souvent excessifs.",
"D'abord, les postes n'exigent pas tous les mêmes responsabilités ni les mêmes années d'études. Un chirurgien qui a étudié dix ans et qui prend des décisions vitales ne peut pas être payé comme un stagiaire.",
"Ensuite, un salaire identique pour tous risquerait de démotiver les employés. Si l'on gagnait la même chose en travaillant beaucoup ou peu, pourquoi faire des efforts ? La possibilité de progresser est une source importante de motivation.",
"Certes, dans certaines grandes entreprises, le patron gagne trois cents fois plus qu'un ouvrier, ce qui est difficile à justifier. Il est vrai aussi que des salaires plus proches créent un meilleur esprit d'équipe.",
"En définitive, l'égalité totale n'est pas souhaitable, mais il faudrait que les écarts restent raisonnables pour que chacun se sente respecté."],
["le salaire | salary","un écart de salaire | pay gap","exiger | to require","les responsabilités | responsibilities","démotiver | to demotivate","progresser | to advance","un stagiaire | an intern","l'esprit d'équipe | team spirit","justifier | to justify","raisonnable | reasonable"],
["Tous les postes ne demandent pas les mêmes compétences.","Le mérite doit être récompensé.","Certains écarts sont injustes.","Un salaire juste motive les employés.","L'égalité totale est irréaliste."],
["Je ne pense pas que + subjonctif | Je ne pense pas que ce soit une bonne idée.","Si + imparfait → conditionnel | Si l'on gagnait la même chose, pourquoi faire des efforts ?","Relatif « ce qui » | …ce qui est difficile à justifier.","Pour que + subjonctif | …pour que chacun se sente respecté."])

add(72, [
"On entend souvent dire qu'on peut être heureux seul, sans amis. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je ne pense pas qu'on puisse être vraiment heureux sans aucun ami, même si l'on peut très bien vivre avec peu d'amis.",
"D'abord, l'être humain est un être social. Les amis nous écoutent, nous conseillent et nous soutiennent quand tout va mal. Quand j'ai perdu mon emploi, ce sont mes amis qui m'ont redonné confiance.",
"Ensuite, partager ses joies les rend plus fortes. Un voyage, une bonne nouvelle ou un simple repas ont plus de saveur quand on les vit avec des gens qu'on aime. Plusieurs études montrent d'ailleurs que les personnes entourées vivent plus longtemps.",
"Certes, certaines personnes aiment la solitude et trouvent leur bonheur dans la lecture, la nature ou leur famille. Il est vrai aussi que mieux vaut être seul que mal accompagné. Toutefois, même les plus solitaires ont généralement besoin d'un ou deux confidents.",
"En somme, on n'a pas besoin de beaucoup d'amis pour être heureux, mais il me semble essentiel d'en avoir au moins quelques-uns sur qui compter."],
["être heureux(se) | to be happy","un être social | a social being","soutenir | to support","redonner confiance | to restore confidence","partager | to share","être entouré(e) | to have people around","la solitude | solitude","un(e) confident(e) | a confidant","compter sur | to count on","mieux vaut … que | better … than"],
["Les amis nous aident dans les moments difficiles.","Partager rend la joie plus grande.","La qualité compte plus que la quantité.","Certaines personnes aiment être seules.","Il faut avoir quelqu'un sur qui compter."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'on puisse être heureux sans aucun ami.","Mise en relief | Ce sont mes amis qui m'ont redonné confiance.","Mieux vaut … que | Mieux vaut être seul que mal accompagné.","Pronom relatif « sur qui » | …quelques amis sur qui compter."])

add(73, [
"La question de savoir si les voyages dans l'espace sont trop coûteux fait débat, surtout à une époque où des milliardaires s'offrent des vols touristiques en orbite.",
"Pour ma part, je pense que la recherche spatiale est utile, même si je suis convaincu(e) que le tourisme spatial est un luxe inutile.",
"D'abord, la recherche spatiale a apporté de nombreuses découvertes dont nous profitons tous les jours : les satellites pour la météo et le GPS, certains matériaux ou encore des progrès en médecine. Sans elle, notre vie quotidienne serait très différente.",
"Ensuite, observer la Terre depuis l'espace nous aide à comprendre le réchauffement climatique. En mesurant la fonte des glaces ou la déforestation, les satellites fournissent des données essentielles aux scientifiques.",
"Certes, ces programmes coûtent des milliards, alors que des millions de personnes manquent de nourriture ou de soins. Il est vrai aussi que les vols touristiques polluent énormément pour le simple plaisir de quelques riches.",
"Tout bien considéré, il faudrait distinguer la science, qui profite à l'humanité, du tourisme spatial, qui devrait être fortement taxé, voire limité."],
["la recherche spatiale | space research","le tourisme spatial | space tourism","un satellite | a satellite","une découverte | a discovery","un milliardaire | a billionaire","la fonte des glaces | melting ice","la déforestation | deforestation","les données | data","coûteux / coûteuse | costly","voire | or even"],
["Les satellites nous rendent de grands services.","Le tourisme spatial est réservé aux riches.","L'argent pourrait servir à d'autres causes.","La science spatiale aide à protéger la planète.","Il faut distinguer recherche et loisir."],
["Pronom relatif « dont » | …des découvertes dont nous profitons tous les jours.","Gérondif | En mesurant la fonte des glaces, les satellites fournissent des données.","Alors que (opposition) | …alors que des millions de personnes manquent de nourriture.","Voire | …qui devrait être fortement taxé, voire limité."])

add(74, [
"La question de savoir s'il faut interdire le téléphone personnel au travail fait débat, surtout à une époque où nous le consultons des dizaines de fois par jour.",
"Pour ma part, je ne pense pas qu'une interdiction totale soit nécessaire, mais il faudrait que son usage soit encadré.",
"D'abord, le téléphone est une source de distraction importante. Chaque notification interrompt notre concentration, si bien qu'il faut ensuite plusieurs minutes pour se remettre au travail. Dans certains métiers, comme la conduite ou la chirurgie, une seconde d'inattention peut être dangereuse.",
"Ensuite, il est parfois nécessaire de garder son téléphone : un parent doit pouvoir être joint si son enfant est malade à l'école. Interdire complètement le téléphone serait donc injuste et peu réaliste.",
"Certes, certaines entreprises qui ont interdit les téléphones ont vu leur productivité augmenter. Bien que ces résultats soient intéressants, il n'en reste pas moins que la confiance est plus efficace que l'interdiction.",
"En définitive, l'essentiel est que chaque employé utilise son téléphone de façon responsable, par exemple seulement pendant les pauses ou en cas d'urgence."],
["le téléphone portable | mobile phone","interdire | to ban","une distraction | a distraction","une notification | a notification","la concentration | concentration","l'inattention | inattention","être joint(e) | to be reachable","la productivité | productivity","encadrer | to regulate","la confiance | trust"],
["Les notifications nous déconcentrent.","Il faut pouvoir être joint en cas d'urgence.","Les pauses sont faites pour consulter son téléphone.","La confiance vaut mieux que l'interdiction.","Certains métiers exigent une attention totale."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'une interdiction totale soit nécessaire.","Si bien que | …si bien qu'il faut plusieurs minutes pour se remettre au travail.","Conditionnel | Interdire complètement le téléphone serait injuste.","Bien que + subjonctif | Bien que ces résultats soient intéressants, il n'en reste pas moins que…"])

add(75, [
"On entend souvent dire qu'avec Internet et les écrans, le livre est devenu inutile. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je ne suis pas du tout d'accord : je suis convaincu(e) que le livre reste indispensable, même si sa forme évolue.",
"D'abord, la lecture développe la concentration et l'imagination comme aucun autre support. En lisant un roman, on doit imaginer les lieux et les personnages, ce que la télévision ou les vidéos font à notre place.",
"Ensuite, les livres transmettent des connaissances approfondies. Sur Internet, on trouve des informations rapides, mais souvent superficielles, alors qu'un livre permet d'explorer un sujet en détail. C'est d'ailleurs grâce aux livres que j'ai le plus progressé en français.",
"Certes, les jeunes lisent moins de livres papier qu'avant, et les liseuses ou les livres audio remplacent parfois le papier. Néanmoins, bien que le support change, ce qui compte, c'est la lecture elle-même, et elle n'a pas disparu.",
"En somme, le livre n'est pas inutile : il se transforme. Il faudrait simplement que l'école donne aux enfants le goût de lire dès le plus jeune âge."],
["la lecture | reading","un roman | a novel","l'imagination | imagination","un support | a medium","approfondi(e) | in-depth","superficiel(le) | superficial","une liseuse | e-reader","un livre audio | audiobook","transmettre | to pass on","le goût de lire | love of reading"],
["Lire développe l'imagination.","Les écrans ne remplacent pas les livres.","Les livres audio sont une bonne alternative.","On apprend beaucoup en lisant.","Il faut donner aux enfants le goût de la lecture."],
["Gérondif | En lisant un roman, on doit imaginer les lieux.","Alors que (opposition) | …alors qu'un livre permet d'explorer un sujet en détail.","Mise en relief | C'est grâce aux livres que j'ai le plus progressé.","Bien que + subjonctif | Bien que le support change, ce qui compte, c'est la lecture."])

add(76, [
"La question de savoir pourquoi tout le monde veut rester jeune est intéressante, surtout à une époque où la publicité et les réseaux sociaux valorisent sans cesse la jeunesse.",
"Pour ma part, je comprends ce désir, mais je pense qu'il devient excessif quand on refuse de vieillir.",
"D'abord, vouloir rester jeune, c'est souvent vouloir rester en bonne santé. Faire du sport, bien manger et rester curieux sont d'excellentes habitudes, qui permettent de mieux vivre plus longtemps.",
"Ensuite, ce qui me dérange, c'est la pression sur l'apparence. Beaucoup de gens dépensent des fortunes en crèmes ou en chirurgie esthétique, si bien qu'ils finissent par avoir honte de leurs rides. Les réseaux sociaux, avec leurs filtres, aggravent ce phénomène.",
"Certes, il est normal de vouloir paraître en forme, surtout dans un monde du travail où l'âge peut être un obstacle. Toutefois, bien que la jeunesse ait ses avantages, la maturité apporte de l'expérience, de la sagesse et souvent plus de sérénité.",
"En définitive, l'essentiel est que chacun accepte de vieillir tout en prenant soin de soi, car chaque âge a sa beauté."],
["rester jeune | to stay young","vieillir | to grow old","la jeunesse | youth","l'apparence | appearance","la chirurgie esthétique | cosmetic surgery","une ride | a wrinkle","un filtre | a filter","la maturité | maturity","la sagesse | wisdom","prendre soin de soi | to take care of oneself"],
["La publicité valorise la jeunesse.","Rester actif aide à bien vieillir.","Les filtres donnent une image fausse.","Chaque âge a ses avantages.","Il faut accepter de vieillir."],
["Mise en relief | Ce qui me dérange, c'est la pression sur l'apparence.","Si bien que | …si bien qu'ils finissent par avoir honte de leurs rides.","Bien que + subjonctif | Bien que la jeunesse ait ses avantages, la maturité apporte de l'expérience.","Tout en + participe | …accepter de vieillir tout en prenant soin de soi."])

# ---- Batch 3 (6 Dec 2026): questions 77–88 ----
add(77, [
"On entend souvent dire que les voyages forment la jeunesse et nous rendent meilleurs. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense que le voyage peut faire de nous une meilleure personne, à condition qu'on voyage avec curiosité et respect.",
"D'abord, voyager nous oblige à sortir de notre zone de confort. En découvrant d'autres façons de vivre, on comprend que nos habitudes ne sont pas les seules possibles, ce qui nous rend plus tolérants. Lors de mon séjour au Maroc, j'ai été touché(e) par l'hospitalité de familles qui avaient pourtant très peu.",
"Ensuite, les voyages nous apprennent à nous adapter. Quand on se perd dans une ville inconnue ou qu'on ne parle pas la langue, on doit se débrouiller, si bien qu'on gagne en autonomie et en confiance.",
"Certes, certains touristes voyagent sans jamais quitter leur hôtel ni parler aux habitants. Bien qu'ils aient changé de pays, ils ne changent pas d'état d'esprit. Le voyage ne transforme donc pas automatiquement les gens.",
"En somme, ce n'est pas le voyage lui-même qui nous rend meilleurs, mais la manière dont on le vit : avec ouverture, humilité et envie d'apprendre."],
["voyager | to travel","la zone de confort | comfort zone","tolérant(e) | tolerant","l'hospitalité | hospitality","s'adapter | to adapt","se débrouiller | to manage / cope","l'autonomie | independence","l'état d'esprit | mindset","l'ouverture d'esprit | open-mindedness","l'humilité | humility"],
["Voyager ouvre l'esprit.","On apprend beaucoup des autres cultures.","Il faut respecter les habitants.","Le voyage développe l'autonomie.","Tout dépend de la façon de voyager."],
["À condition que + subjonctif | …à condition qu'on voyage avec curiosité.","Gérondif | En découvrant d'autres façons de vivre, on devient plus tolérant.","Bien que + subjonctif passé | Bien qu'ils aient changé de pays, ils ne changent pas d'état d'esprit.","Mise en relief | Ce n'est pas le voyage qui nous rend meilleurs, mais la manière dont on le vit."])

add(78, [
"La question du rôle des animaux de compagnie auprès des personnes âgées est importante, surtout à une époque où la solitude des aînés devient un vrai problème de société.",
"Pour ma part, je suis convaincu(e) qu'un animal peut beaucoup améliorer leur bien-être, même si je ne dirais pas qu'il est essentiel pour tout le monde.",
"D'abord, un animal tient compagnie. Pour une personne âgée qui vit seule, avoir un chat ou un chien, c'est avoir quelqu'un dont on s'occupe et qui nous attend. Ma grand-mère, depuis qu'elle a adopté un chat, se sent beaucoup moins seule.",
"Ensuite, un chien oblige à sortir tous les jours, ce qui permet de faire de l'exercice et de rencontrer des voisins. Plusieurs études montrent d'ailleurs que les animaux font baisser le stress et la tension artérielle.",
"Certes, s'occuper d'un animal demande de l'énergie et de l'argent, et certaines personnes âgées n'en ont plus la force. Il est vrai aussi qu'on peut s'inquiéter de ce que deviendra l'animal si son maître tombe malade.",
"Tout bien considéré, un animal peut être un merveilleux compagnon pour les aînés, à condition qu'il soit adapté à leur santé et à leur mode de vie."],
["un animal de compagnie | pet","une personne âgée / un aîné | elderly person","le bien-être | well-being","la solitude | loneliness","tenir compagnie | to keep company","s'occuper de | to look after","la tension artérielle | blood pressure","le stress | stress","un maître | owner","le mode de vie | lifestyle"],
["Un animal réduit la solitude.","Promener un chien oblige à bouger.","Les animaux apaisent le stress.","Il faut choisir un animal adapté.","S'occuper d'un animal donne un rythme à la journée."],
["Pronom relatif « dont » | …quelqu'un dont on s'occupe et qui nous attend.","Relatif « ce qui » | …ce qui permet de faire de l'exercice.","Futur dans une relative | …ce que deviendra l'animal si son maître tombe malade.","À condition que + subjonctif | …à condition qu'il soit adapté à leur santé."])

add(79, [
"Au Canada comme ailleurs, de plus en plus de jeunes adultes restent chez leurs parents. Cette situation fait débat, surtout à une époque où le logement coûte si cher.",
"Pour ma part, je comprends tout à fait ce choix, même si je pense qu'il ne doit pas durer trop longtemps.",
"D'abord, la raison principale est financière. Avec des loyers très élevés dans les grandes villes, vivre chez ses parents permet d'économiser pour ses études ou pour acheter un logement plus tard. C'est donc souvent un choix raisonnable plutôt qu'un manque d'ambition.",
"Ensuite, ce qui a changé, c'est la relation entre parents et enfants. Aujourd'hui, les familles sont plus ouvertes et plus détendues, si bien que les jeunes s'y sentent bien et n'ont pas forcément envie de partir.",
"Certes, partir de chez ses parents est une étape importante pour devenir autonome : gérer un budget, faire ses courses, prendre des décisions seul. Si l'on reste trop longtemps, on risque de retarder cette indépendance.",
"En somme, rester chez ses parents n'est pas un problème en soi, pourvu que le jeune adulte participe aux tâches et prépare activement son avenir."],
["un jeune adulte | young adult","vivre chez ses parents | to live with one's parents","le loyer | rent","économiser | to save money","se sentir à l'aise | to feel comfortable","devenir autonome | to become independent","gérer un budget | to manage a budget","retarder | to delay","l'indépendance | independence","participer aux tâches | to help with chores"],
["Le logement coûte de plus en plus cher.","Rester chez ses parents permet d'économiser.","Il faut apprendre à être autonome.","Les relations familiales ont changé.","Chaque situation est différente."],
["Mise en relief | Ce qui a changé, c'est la relation entre parents et enfants.","Si bien que | …si bien que les jeunes s'y sentent bien.","Si + présent → futur proche | Si l'on reste trop longtemps, on risque de retarder son indépendance.","Pourvu que + subjonctif | …pourvu que le jeune adulte participe aux tâches."])

add(80, [
"La question de savoir si voyager est vraiment utile peut surprendre, surtout à une époque où l'on peut tout voir sur Internet sans quitter son salon.",
"Pour ma part, je suis convaincu(e) que voyager reste très utile, même si ce n'est pas indispensable pour être heureux.",
"D'abord, voyager nous apprend des choses qu'aucun écran ne peut nous transmettre. Goûter la cuisine locale, entendre une langue dans la rue ou discuter avec les habitants, c'est une expérience bien plus riche qu'une vidéo.",
"Ensuite, le voyage permet de se reposer et de prendre du recul. En sortant de notre routine, on voit notre propre vie autrement. Après un voyage, beaucoup de gens reviennent avec de nouvelles idées ou de nouveaux projets.",
"Certes, voyager coûte cher et pollue, surtout quand on prend l'avion. Il est vrai aussi qu'on peut découvrir beaucoup de choses près de chez soi. Néanmoins, bien que ces critiques soient justes, on peut voyager de façon plus responsable, par exemple en train ou moins souvent mais plus longtemps.",
"En définitive, voyager est utile pour l'esprit, à condition de le faire de manière réfléchie et respectueuse de la planète."],
["voyager | to travel","une expérience | an experience","la cuisine locale | local food","les habitants | locals","prendre du recul | to step back","la routine | routine","polluer | to pollute","responsable | responsible","réfléchi(e) | thoughtful","découvrir | to discover"],
["Voyager enrichit l'esprit.","Rien ne remplace l'expérience réelle.","On peut voyager près de chez soi.","Il faut penser à l'impact sur l'environnement.","Un voyage permet de prendre du recul."],
["Gérondif | En sortant de notre routine, on voit notre vie autrement.","Mise en relief (infinitifs) | Goûter la cuisine locale, c'est une expérience plus riche.","Bien que + subjonctif | Bien que ces critiques soient justes, on peut voyager autrement.","À condition de + infinitif | …à condition de le faire de manière réfléchie."])

add(81, [
"Chaque été, les magazines publient des conseils pour « retrouver la ligne avant la plage ». Cette habitude fait débat, surtout à une époque où l'on parle de plus en plus de santé mentale et d'image du corps.",
"Pour ma part, je pense que ces conseils sont rarement sérieux, et qu'ils peuvent même être dangereux.",
"D'abord, ces régimes promettent souvent des résultats rapides et spectaculaires. Or, les médecins expliquent que les régimes trop stricts provoquent fréquemment l'effet inverse : on reprend ce qu'on a perdu, parfois plus. Ce qui compte vraiment, c'est d'adopter des habitudes équilibrées sur le long terme.",
"Ensuite, ces articles créent une pression sur l'apparence, surtout chez les adolescents. En répétant qu'il faut changer son corps pour l'été, ils peuvent faire naître de la culpabilité ou des troubles alimentaires.",
"Certes, certains articles donnent de bons conseils, comme manger plus de légumes ou bouger davantage. Il n'en reste pas moins qu'un magazine ne connaît ni notre santé ni notre histoire, et ne remplace pas l'avis d'un professionnel.",
"En somme, il vaudrait mieux que ces magazines parlent de bien-être et d'équilibre plutôt que de régimes miracles, et que chacun demande conseil à un médecin ou à un nutritionniste."],
["un régime | a diet","un magazine | magazine","un résultat | result","strict(e) | strict","l'effet inverse | the opposite effect","des habitudes équilibrées | balanced habits","l'apparence | appearance","la culpabilité | guilt","un trouble alimentaire | eating disorder","un nutritionniste | nutritionist"],
["Les régimes miracles n'existent pas.","Il vaut mieux changer ses habitudes sur le long terme.","Ces articles mettent la pression sur les jeunes.","Seul un professionnel peut donner des conseils adaptés.","Le bien-être compte plus que l'apparence."],
["Mise en relief | Ce qui compte vraiment, c'est d'adopter des habitudes équilibrées.","Gérondif | En répétant qu'il faut changer son corps, ils créent de la culpabilité.","Ni … ni | Un magazine ne connaît ni notre santé ni notre histoire.","Il vaudrait mieux que + subjonctif | Il vaudrait mieux que ces magazines parlent de bien-être."])

add(82, [
"Immigrer au Québec est un grand projet qui change toute une vie. Avant de commencer les démarches, il me semble essentiel de se poser les bonnes questions.",
"Pour ma part, je retiendrais trois questions : pourquoi est-ce que je veux partir, est-ce que je pourrai travailler dans mon domaine, et suis-je prêt(e) à vivre en français et en hiver ?",
"D'abord, il faut savoir pourquoi on part. Fuit-on une situation difficile, ou cherche-t-on de nouvelles opportunités ? Ce qui donne de la force pendant les moments difficiles, c'est d'avoir un projet clair. Sans motivation solide, on risque de se décourager.",
"Ensuite, il faut se demander si l'on pourra exercer son métier. Au Québec, certaines professions, comme infirmier ou ingénieur, exigent une reconnaissance des diplômes par un ordre professionnel, si bien qu'il faut parfois reprendre des études. Mieux vaut le savoir avant de partir.",
"Certes, on ne peut pas tout prévoir avant de partir. Néanmoins, une troisième question reste essentielle : est-on prêt à s'adapter à la langue et au climat ? Bien qu'on parle français, l'accent et les expressions québécoises demandent un temps d'adaptation, et l'hiver, avec ses températures très froides, surprend beaucoup de nouveaux arrivants.",
"En somme, ces trois questions — la motivation, le travail et l'adaptation — permettent de préparer son projet de façon réaliste et d'éviter les mauvaises surprises."],
["les démarches d'immigration | immigration process","un nouvel arrivant | newcomer","une opportunité | opportunity","se décourager | to lose heart","exercer son métier | to practise one's profession","la reconnaissance des diplômes | recognition of qualifications","un ordre professionnel | professional order","s'adapter | to adapt","le climat | climate","réaliste | realistic"],
["Il faut avoir un projet clair.","Certains diplômes doivent être reconnus.","L'hiver québécois demande de l'adaptation.","Il vaut mieux se renseigner avant de partir.","La langue est la clé de l'intégration."],
["Interrogation indirecte | Il faut se demander si l'on pourra exercer son métier.","Inversion dans la question | Fuit-on une situation difficile, ou cherche-t-on de nouvelles opportunités ?","Mise en relief | Ce qui donne de la force, c'est d'avoir un projet clair.","Bien que + subjonctif | Bien qu'on parle français, l'accent demande un temps d'adaptation."])

add(83, [
"On entend souvent dire que les réseaux sociaux facilitent les rencontres. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense qu'ils permettent effectivement de rencontrer de nouvelles personnes, mais qu'il est plus difficile d'en faire de vrais amis.",
"D'abord, les réseaux sociaux rapprochent les gens qui partagent les mêmes passions. Grâce à un groupe en ligne, j'ai rencontré d'autres immigrants dans ma ville, avec qui je fais maintenant des sorties. Pour les personnes timides, c'est aussi plus facile de commencer une conversation derrière un écran.",
"Ensuite, ces plateformes permettent de garder contact avec des gens rencontrés en voyage ou à un événement, ce qui aurait été bien plus difficile autrefois.",
"Certes, une amitié virtuelle reste souvent superficielle. On peut avoir des centaines d'« amis » en ligne et se sentir seul le samedi soir. De plus, bien que la plupart des rencontres se passent bien, il faut rester prudent face aux faux profils.",
"En définitive, les réseaux sociaux sont un bon point de départ, à condition que les rencontres virtuelles deviennent un jour de vraies rencontres."],
["les réseaux sociaux | social media","rencontrer | to meet","une passion | a hobby / passion","un groupe en ligne | online group","garder contact | to keep in touch","virtuel(le) | virtual","superficiel(le) | superficial","un faux profil | fake profile","prudent(e) | careful","une amitié | friendship"],
["Les réseaux sociaux rapprochent les gens.","Il est plus facile d'écrire que de parler.","Une vraie amitié demande du temps.","Il faut se méfier des faux profils.","Les rencontres réelles restent essentielles."],
["Pronom relatif « avec qui » | …d'autres immigrants, avec qui je fais maintenant des sorties.","Conditionnel passé | …ce qui aurait été bien plus difficile autrefois.","Bien que + subjonctif | Bien que la plupart des rencontres se passent bien, il faut rester prudent.","À condition que + subjonctif | …à condition que les rencontres virtuelles deviennent réelles."])

add(84, [
"La place des animaux de compagnie dans notre société fait débat, surtout à une époque où l'on dépense parfois plus pour son chien que pour soi-même.",
"Pour ma part, je ne pense pas que leur place soit trop importante, même si certains excès me paraissent étonnants.",
"D'abord, les animaux apportent énormément aux humains : de la compagnie, de l'affection et parfois même une aide précieuse, comme les chiens guides pour les personnes aveugles. Il est donc normal qu'on prenne soin d'eux.",
"Ensuite, reconnaître l'importance des animaux nous rend plus responsables. En les considérant comme des êtres sensibles, on lutte mieux contre les abandons et la maltraitance, qui restent nombreux chaque été.",
"Certes, certaines pratiques sont exagérées : des vêtements de luxe pour chiens, des hôtels cinq étoiles pour chats, alors que tant de personnes vivent dans la pauvreté. Il est vrai qu'on peut se demander si ces dépenses ont du sens.",
"En somme, la place des animaux n'est pas trop importante en soi ; l'essentiel est de les aimer sans oublier les priorités humaines."],
["un animal de compagnie | pet","l'affection | affection","un chien guide | guide dog","prendre soin de | to take care of","un être sensible | sentient being","l'abandon | abandonment","la maltraitance | mistreatment","exagéré(e) | excessive","la pauvreté | poverty","une priorité | priority"],
["Les animaux nous apportent beaucoup.","Il faut lutter contre l'abandon.","Certaines dépenses sont excessives.","Les animaux sont des êtres sensibles.","Il ne faut pas oublier les humains."],
["Je ne pense pas que + subjonctif | Je ne pense pas que leur place soit trop importante.","Il est normal que + subjonctif | Il est normal qu'on prenne soin d'eux.","Gérondif | En les considérant comme des êtres sensibles, on lutte mieux contre l'abandon.","Alors que (opposition) | …alors que tant de personnes vivent dans la pauvreté."])

add(85, [
"La question de savoir s'il faut enseigner l'écologie dès le plus jeune âge est essentielle, surtout à une époque où le changement climatique menace l'avenir des enfants eux-mêmes.",
"Pour ma part, je suis tout à fait d'accord : il faudrait que l'écologie fasse partie de l'éducation dès la maternelle.",
"D'abord, les habitudes se prennent très tôt. Un enfant qui apprend à trier ses déchets, à éteindre la lumière ou à respecter la nature le fera naturellement toute sa vie. Il est beaucoup plus difficile de changer les habitudes d'un adulte.",
"Ensuite, les enfants influencent leurs parents. En revenant de l'école avec ce qu'ils ont appris, ils rappellent à toute la famille de ne pas gaspiller l'eau ou de prendre le vélo. Dans ma famille, c'est ma fille qui nous a convaincus de faire un compost.",
"Certes, certains craignent que cet enseignement fasse peur aux enfants en leur parlant de catastrophes. Il est vrai qu'il faut éviter de les angoisser. C'est pourquoi l'écologie devrait être enseignée de façon positive, par le jeu, les sorties en nature et les projets concrets.",
"En définitive, apprendre l'écologie dès l'enfance, c'est préparer des citoyens responsables, qui sauront protéger la planète demain."],
["l'écologie | ecology","enseigner | to teach","la maternelle | kindergarten","trier ses déchets | to sort waste","gaspiller | to waste","un compost | compost","influencer | to influence","angoisser | to make anxious","un projet concret | hands-on project","un citoyen responsable | responsible citizen"],
["Les bonnes habitudes se prennent tôt.","Les enfants influencent leurs parents.","Il faut éviter de faire peur aux enfants.","L'apprentissage par le jeu est efficace.","Protéger la planète, ça s'apprend."],
["Il faudrait que + subjonctif | Il faudrait que l'écologie fasse partie de l'éducation.","Gérondif | En revenant de l'école, ils rappellent à la famille de ne pas gaspiller.","Craindre que + subjonctif | Certains craignent que cet enseignement fasse peur aux enfants.","Mise en relief | C'est ma fille qui nous a convaincus de faire un compost."])

add(86, [
"On entend souvent dire qu'on vit mieux et en meilleure santé à la campagne qu'en ville. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense que la campagne offre de vrais avantages pour la santé, même si la ville a aussi les siens.",
"D'abord, l'air est généralement plus pur à la campagne. En ville, la pollution due à la circulation provoque des maladies respiratoires, surtout chez les enfants et les personnes âgées. De plus, le calme et la nature réduisent le stress.",
"Ensuite, la vie à la campagne encourage souvent l'activité physique : jardiner, marcher, faire du vélo sur des routes tranquilles. On mange aussi parfois des produits plus frais, achetés directement aux agriculteurs.",
"Certes, en ville, les hôpitaux et les médecins sont beaucoup plus proches, ce qui est essentiel en cas d'urgence. À la campagne, on dépend souvent de la voiture, si bien qu'on marche parfois moins qu'en ville, où tout est accessible à pied.",
"Tout bien considéré, la santé dépend surtout de notre mode de vie : on peut être en forme en ville comme on peut être sédentaire à la campagne."],
["la campagne | countryside","la ville | city","l'air pur | clean air","la pollution | pollution","une maladie respiratoire | respiratory disease","le stress | stress","l'activité physique | physical activity","un produit frais | fresh produce","sédentaire | sedentary","le mode de vie | lifestyle"],
["L'air est plus pur à la campagne.","La nature réduit le stress.","En ville, les soins sont plus proches.","On marche souvent plus en ville.","Tout dépend du mode de vie."],
["Comparatif | L'air est généralement plus pur à la campagne.","Relatif « ce qui » | …ce qui est essentiel en cas d'urgence.","Si bien que | …si bien qu'on marche parfois moins qu'en ville.","Pronom relatif « où » | …en ville, où tout est accessible à pied."])

add(87, [
"L'idée d'autoriser la sieste au travail peut faire sourire, mais elle est sérieusement étudiée, surtout à une époque où le manque de sommeil touche beaucoup de travailleurs.",
"Pour ma part, je trouve que c'est une bonne idée, à condition qu'elle soit bien organisée.",
"D'abord, une courte sieste améliore la concentration et la productivité. Plusieurs études montrent qu'une pause de vingt minutes après le déjeuner réduit la fatigue et les erreurs. Dans certains métiers, comme la conduite ou la santé, cela peut même éviter des accidents.",
"Ensuite, autoriser la sieste montre que l'entreprise se soucie du bien-être de ses employés. Certaines entreprises, comme Google, ont installé des espaces de repos, si bien que leurs employés se disent plus motivés.",
"Certes, tout le monde n'a pas besoin de dormir, et certains collègues pourraient abuser de cette liberté. Il est vrai aussi que dans les petites entreprises, il n'y a pas toujours de place pour un espace de repos.",
"En somme, la sieste au travail pourrait être bénéfique, pourvu qu'elle reste courte, volontaire et encadrée par des règles claires."],
["la sieste | nap","autoriser | to allow","le manque de sommeil | lack of sleep","la concentration | concentration","la productivité | productivity","la fatigue | tiredness","un espace de repos | rest area","le bien-être | well-being","abuser de | to abuse","volontaire | voluntary"],
["Une courte sieste améliore la concentration.","La fatigue cause des erreurs.","Les employés reposés sont plus efficaces.","Il faut fixer des règles claires.","Tout le monde n'en a pas besoin."],
["À condition que + subjonctif | …à condition qu'elle soit bien organisée.","Si bien que | …si bien que leurs employés se disent plus motivés.","Conditionnel | Certains collègues pourraient abuser de cette liberté.","Pourvu que + subjonctif | …pourvu qu'elle reste courte et volontaire."])

add(88, [
"On associe souvent la lecture à la culture. Pourtant, la question de savoir s'il faut lire pour être cultivé mérite réflexion, surtout à une époque où l'on peut apprendre de mille autres façons.",
"Pour ma part, je pense que la lecture est un moyen essentiel de se cultiver, même si ce n'est pas le seul.",
"D'abord, les livres donnent accès à des connaissances profondes et variées : l'histoire, la philosophie, les sciences, mais aussi d'autres cultures à travers les romans. En lisant, on enrichit aussi son vocabulaire et sa façon de s'exprimer.",
"Ensuite, la lecture développe l'esprit critique. Un livre nous oblige à suivre un raisonnement, à imaginer et à réfléchir, ce que les vidéos courtes sur Internet ne font pas toujours.",
"Certes, on peut être cultivé sans lire beaucoup : les documentaires, les podcasts, les musées ou les voyages apportent aussi énormément de connaissances. Mon grand-père lisait très peu, et pourtant il connaissait l'histoire de son pays mieux que personne.",
"En définitive, la lecture n'est pas la seule porte d'entrée vers la culture, mais il me semble difficile d'être vraiment cultivé sans jamais ouvrir un livre."],
["la lecture | reading","être cultivé(e) | to be cultured","se cultiver | to educate oneself","les connaissances | knowledge","enrichir son vocabulaire | to expand one's vocabulary","l'esprit critique | critical thinking","un raisonnement | reasoning","un documentaire | documentary","un podcast | podcast","une porte d'entrée | a way in"],
["Lire enrichit le vocabulaire.","Les livres développent l'esprit critique.","On peut se cultiver autrement.","Les musées et les voyages apportent aussi beaucoup.","La lecture reste essentielle."],
["Gérondif | En lisant, on enrichit son vocabulaire.","Relatif « ce que » | …ce que les vidéos courtes ne font pas toujours.","Et pourtant | Mon grand-père lisait très peu, et pourtant il connaissait l'histoire.","Il me semble difficile de + infinitif | Il me semble difficile d'être cultivé sans jamais ouvrir un livre."])

# ---- Batch 4 (6 Dec 2026): questions 89–100 ----
add(89, [
"La question de savoir si quitter son pays est souvent une décision imposée est importante, surtout à une époque où les migrations n'ont jamais été aussi nombreuses.",
"Pour ma part, je pense que c'est vrai pour une partie des migrants, mais que beaucoup d'autres font un choix libre et réfléchi.",
"D'abord, il est indéniable que de nombreuses personnes partent parce qu'elles n'ont pas le choix. La guerre, la persécution, la pauvreté ou les catastrophes climatiques forcent des familles entières à tout quitter. Pour elles, l'exil est une question de survie.",
"Ensuite, il existe aussi des contraintes moins visibles : le chômage, le manque de perspectives pour les jeunes ou l'impossibilité de faire soigner un enfant. Même si personne ne les oblige à partir, ces personnes se sentent poussées vers l'étranger.",
"Certes, beaucoup d'immigrants, comme moi, choisissent de partir pour découvrir une autre culture, faire des études ou offrir une meilleure qualité de vie à leurs enfants. Bien que ce départ soit difficile, il est voulu et préparé.",
"En somme, la migration est rarement un choix totalement libre ni totalement imposé : c'est souvent un mélange de rêves personnels et de difficultés qu'on cherche à fuir."],
["quitter son pays | to leave one's country","une décision imposée | a forced decision","un migrant | a migrant","la persécution | persecution","l'exil | exile","la survie | survival","le chômage | unemployment","le manque de perspectives | lack of prospects","fuir | to flee","réfléchi(e) | well-considered"],
["Beaucoup de personnes fuient la guerre.","Le chômage pousse les jeunes à partir.","Certains partent par choix.","Partir n'est jamais facile.","Chaque histoire est différente."],
["Il est indéniable que + indicatif | Il est indéniable que de nombreuses personnes partent par obligation.","Même si + indicatif | Même si personne ne les oblige, elles se sentent poussées.","Bien que + subjonctif | Bien que ce départ soit difficile, il est voulu.","Ni … ni | La migration n'est ni totalement libre ni totalement imposée."])

add(90, [
"La liberté d'expression est l'un des piliers de la démocratie. Pourtant, la question de ses limites fait débat, surtout à une époque où chacun peut publier ce qu'il veut sur Internet.",
"Pour ma part, je suis convaincu(e) que la liberté d'expression doit avoir quelques limites, à condition qu'elles soient très claires et décidées par la loi.",
"D'abord, la liberté de chacun s'arrête là où commence celle des autres. On ne peut pas accepter des propos qui appellent à la violence, qui harcèlent une personne ou qui diffusent la haine contre un groupe. Ces paroles peuvent avoir des conséquences dramatiques.",
"Ensuite, la diffusion de fausses informations peut mettre des vies en danger, par exemple pendant une crise sanitaire. Il est donc normal que la loi sanctionne la diffamation ou les mensonges graves.",
"Certes, si les limites sont trop nombreuses ou mal définies, un gouvernement pourrait s'en servir pour faire taire ses opposants ou les journalistes. Il n'en reste pas moins que l'absence totale de règles profite souvent aux plus violents.",
"En définitive, la liberté d'expression doit rester la règle, et les limites l'exception : l'essentiel est qu'on puisse critiquer, débattre et se moquer, sans jamais appeler à la haine."],
["la liberté d'expression | freedom of expression","un pilier | a pillar","la démocratie | democracy","des propos | remarks","harceler | to harass","la haine | hatred","une fausse information | fake news","la diffamation | defamation","faire taire | to silence","débattre | to debate"],
["La liberté d'expression est essentielle en démocratie.","On ne peut pas tout dire.","Les discours de haine doivent être sanctionnés.","Les limites doivent être fixées par la loi.","Il faut protéger les journalistes."],
["À condition que + subjonctif | …à condition qu'elles soient très claires.","Là où | La liberté de chacun s'arrête là où commence celle des autres.","Si + présent → conditionnel | Si les limites sont trop nombreuses, un gouvernement pourrait s'en servir.","L'essentiel est que + subjonctif | L'essentiel est qu'on puisse critiquer et débattre."])

add(91, [
"La chirurgie esthétique est de plus en plus courante, surtout à une époque où l'image et l'apparence prennent une place énorme dans nos vies.",
"Pour ma part, je comprends que certaines personnes y aient recours, mais je pense que vouloir paraître toujours plus jeune est souvent le signe d'une pression sociale excessive.",
"D'abord, chacun est libre de disposer de son corps. Si une opération permet à quelqu'un de se sentir mieux dans sa peau et de retrouver confiance en lui, je ne vois pas pourquoi on le lui reprocherait.",
"Ensuite, ce qui m'inquiète, c'est l'origine de ce désir. Les réseaux sociaux, la publicité et les filtres nous montrent des visages parfaits, si bien que beaucoup de gens finissent par rejeter leurs rides, qui sont pourtant naturelles.",
"Certes, la chirurgie esthétique peut aussi réparer : après un accident ou une maladie, elle rend un grand service. Toutefois, bien que les techniques soient sûres, aucune opération n'est sans risque, et certaines personnes en deviennent presque dépendantes.",
"En somme, la chirurgie esthétique n'est pas mauvaise en soi, mais il faudrait que la société apprenne à accepter le vieillissement plutôt qu'à le cacher."],
["la chirurgie esthétique | cosmetic surgery","avoir recours à | to resort to","paraître jeune | to look young","l'apparence | appearance","se sentir bien dans sa peau | to feel good about oneself","une ride | wrinkle","un filtre | filter","un risque | risk","dépendant(e) | addicted / dependent","le vieillissement | ageing"],
["Chacun est libre de son corps.","Les réseaux sociaux imposent des modèles irréalistes.","Vieillir est naturel.","Toute opération comporte des risques.","La chirurgie peut aussi réparer."],
["Comprendre que + subjonctif | Je comprends que certaines personnes y aient recours.","Si + présent → conditionnel | Si une opération aide quelqu'un, pourquoi le lui reprocherait-on ?","Mise en relief | Ce qui m'inquiète, c'est l'origine de ce désir.","Il faudrait que + subjonctif | Il faudrait que la société apprenne à accepter le vieillissement."])

add(92, [
"La question de savoir s'il est plus difficile de trouver un emploi quand on est jeune revient souvent, surtout à une époque où beaucoup de diplômés cherchent longtemps leur premier poste.",
"Pour ma part, je suis plutôt d'accord : les jeunes rencontrent des obstacles particuliers, même s'ils ont aussi de vrais atouts.",
"D'abord, le principal problème, c'est le manque d'expérience. Beaucoup d'offres demandent deux ou trois ans d'expérience, si bien qu'on se retrouve dans un cercle vicieux : sans expérience, pas d'emploi, et sans emploi, pas d'expérience.",
"Ensuite, les jeunes n'ont souvent pas encore de réseau professionnel. Or, au Canada, une grande partie des postes sont pourvus grâce aux contacts et aux recommandations.",
"Certes, les jeunes ont des qualités que les employeurs recherchent : ils maîtrisent les outils numériques, sont souvent flexibles et apprennent vite. Il est vrai aussi que les stages et les emplois étudiants permettent de gagner de l'expérience tôt.",
"En définitive, entrer sur le marché du travail est plus difficile quand on est jeune, mais il faudrait que les entreprises fassent davantage confiance aux débutants, car ce sont eux qui formeront les équipes de demain."],
["trouver un emploi | to find a job","un diplômé | a graduate","le manque d'expérience | lack of experience","un cercle vicieux | vicious circle","un réseau professionnel | professional network","une recommandation | referral","un stage | internship","un emploi étudiant | student job","flexible | flexible","un débutant | beginner"],
["Le manque d'expérience est un obstacle.","Les stages aident à entrer sur le marché du travail.","Le réseau est très important au Canada.","Les jeunes apprennent vite.","Il faut donner leur chance aux débutants."],
["Mise en relief | Le principal problème, c'est le manque d'expérience.","Si bien que | …si bien qu'on se retrouve dans un cercle vicieux.","Passif | Une grande partie des postes sont pourvus grâce aux contacts.","Il faudrait que + subjonctif | Il faudrait que les entreprises fassent davantage confiance aux débutants."])

add(93, [
"De nombreuses personnes donnent de leur temps pour aider les autres. Parmi toutes ces actions citoyennes, certaines me semblent particulièrement admirables.",
"Pour ma part, j'admire surtout trois types d'engagement : l'aide alimentaire, les visites aux personnes malades ou âgées et les projets écologiques de quartier.",
"D'abord, l'aide alimentaire répond à un besoin vital. Les bénévoles des banques alimentaires permettent à des milliers de familles de manger à leur faim, surtout depuis que le coût de la vie a augmenté. Ce qui me touche, c'est qu'ils agissent sans rien attendre en retour.",
"Ensuite, rendre visite à des malades ou à des personnes âgées isolées demande beaucoup de patience et de cœur. Une simple conversation peut illuminer la journée de quelqu'un qui ne voit personne. Ma voisine fait cela chaque semaine dans un CHSLD, et elle dit qu'elle reçoit autant qu'elle donne.",
"Certes, on pourrait penser que ces gestes sont trop petits pour changer le monde. Pourtant, les projets écologiques, comme les jardins communautaires ou le nettoyage des parcs, améliorent la vie de tout le quartier. En y participant, on crée aussi des liens entre voisins. Bien que ces actions paraissent modestes, elles changent concrètement les choses.",
"En somme, toutes ces actions sont admirables parce qu'elles montrent que chacun, à son échelle, peut rendre la société plus solidaire."],
["une action citoyenne | civic action","l'aide alimentaire | food aid","une banque alimentaire | food bank","un bénévole | volunteer","isolé(e) | isolated","un CHSLD | long-term care home (Québec)","un jardin communautaire | community garden","s'engager | to get involved","solidaire | caring / supportive","à son échelle | in one's own way"],
["Les bénévoles font un travail remarquable.","La solitude des personnes âgées est un vrai problème.","Un petit geste peut changer une journée.","Les projets de quartier créent des liens.","Chacun peut aider à son échelle."],
["Depuis que + indicatif | …surtout depuis que le coût de la vie a augmenté.","Mise en relief | Ce qui me touche, c'est qu'ils agissent sans rien attendre.","Gérondif + y | En y participant, on crée des liens entre voisins.","Bien que + subjonctif | Bien que ces actions paraissent modestes, elles changent les choses."])

add(94, [
"La question de savoir si tout le monde peut s'adapter à un pays étranger touche beaucoup de gens, surtout à une époque où l'immigration est si fréquente.",
"Pour ma part, je pense que la plupart des personnes peuvent s'adapter, mais pas toutes de la même façon ni au même rythme.",
"D'abord, l'adaptation dépend beaucoup de la personnalité. Quelqu'un de curieux et d'ouvert s'intègre souvent plus vite qu'une personne timide ou très attachée à ses habitudes. L'âge joue aussi un rôle : les enfants apprennent une langue beaucoup plus facilement que les adultes.",
"Ensuite, les conditions d'arrivée comptent énormément. Une personne qui parle déjà la langue, qui a un emploi et un réseau s'adaptera plus facilement qu'un réfugié qui a tout perdu. Ce qui aide vraiment, c'est d'être bien accueilli.",
"Certes, certaines personnes ne s'adaptent jamais complètement et souffrent du mal du pays toute leur vie. Il n'en reste pas moins qu'avec du temps, du soutien et de la volonté, la grande majorité finit par trouver sa place.",
"En définitive, tout le monde peut s'adapter, à condition d'être patient avec soi-même et de recevoir l'aide nécessaire."],
["s'adapter | to adapt","un pays étranger | foreign country","la personnalité | personality","s'intégrer | to integrate","attaché(e) à | attached to","un réfugié | refugee","être bien accueilli(e) | to be well received","le mal du pays | homesickness","le soutien | support","trouver sa place | to find one's place"],
["L'adaptation prend du temps.","La langue est essentielle.","Les enfants s'adaptent plus vite.","Un bon accueil change tout.","Il faut être patient avec soi-même."],
["Comparatif | Quelqu'un de curieux s'intègre plus vite qu'une personne timide.","Futur | Une personne qui parle la langue s'adaptera plus facilement.","Mise en relief | Ce qui aide vraiment, c'est d'être bien accueilli.","À condition de + infinitif | …à condition d'être patient avec soi-même."])

add(95, [
"Beaucoup de personnes changent de téléphone portable tous les ans ou tous les deux ans. Cette habitude fait débat, surtout à une époque où l'on parle de plus en plus d'écologie.",
"Pour ma part, je pense que c'est souvent un gaspillage, même si je comprends qu'on ait parfois besoin d'un nouvel appareil.",
"D'abord, fabriquer un téléphone a un coût environnemental énorme. Il faut extraire des métaux rares, souvent dans des conditions difficiles pour les travailleurs, et les vieux téléphones finissent souvent dans des décharges. Si l'on gardait son téléphone plus longtemps, on réduirait considérablement ces déchets.",
"Ensuite, ce désir de nouveauté est largement créé par la publicité. Les marques présentent chaque année un modèle « révolutionnaire », alors que les différences sont souvent minimes. Beaucoup de gens changent de téléphone pour suivre la mode plutôt que par besoin.",
"Certes, certains téléphones deviennent lents ou ne reçoivent plus les mises à jour de sécurité, ce qui oblige à les remplacer. Il est vrai aussi que les fabricants rendent parfois les réparations difficiles. C'est pourquoi il faudrait que les lois imposent des appareils plus faciles à réparer.",
"En somme, changer de téléphone n'est pas un problème quand c'est nécessaire, mais il me semble important de résister à la mode et de privilégier la réparation ou le reconditionné."],
["un téléphone portable | mobile phone","le gaspillage | waste","un métal rare | rare metal","une décharge | landfill","les déchets électroniques | e-waste","la publicité | advertising","une mise à jour | update","réparer | to repair","un appareil reconditionné | refurbished device","l'obsolescence programmée | planned obsolescence"],
["Fabriquer un téléphone pollue beaucoup.","La publicité crée de faux besoins.","Il faut garder son téléphone plus longtemps.","La réparation devrait être plus facile.","Le reconditionné est une bonne solution."],
["Si + imparfait → conditionnel | Si l'on gardait son téléphone plus longtemps, on réduirait les déchets.","Alors que (opposition) | …alors que les différences sont souvent minimes.","Plutôt que | …pour suivre la mode plutôt que par besoin.","Il faudrait que + subjonctif | Il faudrait que les lois imposent des appareils réparables."])

add(96, [
"On entend souvent dire que l'école doit d'abord enseigner le programme : lire, écrire, compter. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense que le programme est essentiel, mais que l'école a aussi le devoir de former des citoyens.",
"D'abord, il est vrai que les connaissances de base sont indispensables. Sans savoir bien lire ou calculer, un enfant aura beaucoup de difficultés dans sa vie professionnelle et personnelle. L'école est souvent le seul lieu où tous les enfants y ont accès de façon égale.",
"Ensuite, l'école apprend aussi à vivre ensemble. C'est en classe que les enfants apprennent à respecter les autres, à travailler en équipe et à résoudre des conflits. Ces compétences sont aussi importantes que les mathématiques pour réussir sa vie.",
"Certes, certains parents estiment que l'éducation aux valeurs relève de la famille, et que les enseignants ont déjà trop de choses à faire. Bien que cette critique soit compréhensible, beaucoup d'enfants ne reçoivent pas ce soutien à la maison.",
"En définitive, l'école doit transmettre le programme, mais elle ne peut pas se limiter à cela : son rôle est aussi de préparer les élèves à devenir des adultes responsables."],
["le programme scolaire | curriculum","les connaissances de base | basic knowledge","calculer | to calculate","former | to educate / train","un citoyen | citizen","vivre ensemble | to live together","résoudre un conflit | to resolve a conflict","les valeurs | values","relever de | to be the responsibility of","un enseignant | teacher"],
["Lire et compter restent essentiels.","L'école apprend aussi à vivre ensemble.","Les compétences sociales sont importantes.","La famille a aussi un rôle à jouer.","L'école prépare à la vie d'adulte."],
["Mise en relief | C'est en classe que les enfants apprennent à respecter les autres.","Pronom « y » | …le seul lieu où tous les enfants y ont accès.","Bien que + subjonctif | Bien que cette critique soit compréhensible, beaucoup d'enfants manquent de soutien.","Futur | Un enfant aura beaucoup de difficultés dans sa vie."])

add(97, [
"Certains pensent qu'il est facile de quitter son pays, surtout aujourd'hui où les voyages et la communication sont si simples. Je ne partage pas du tout cet avis.",
"Pour ma part, je suis convaincu(e) que quitter son pays est l'une des décisions les plus difficiles qu'on puisse prendre.",
"D'abord, partir signifie laisser derrière soi sa famille, ses amis et tous ses repères. Même avec les appels vidéo, on ne peut pas prendre ses parents dans ses bras ou fêter les anniversaires ensemble. Quand j'ai quitté mon pays, la séparation avec ma mère a été le moment le plus dur.",
"Ensuite, il faut recommencer presque de zéro : trouver un logement, un travail, parfois reprendre des études, et souvent apprendre une nouvelle langue. Beaucoup d'immigrants qualifiés acceptent au début des emplois moins bien payés, si bien que le départ est aussi un sacrifice professionnel.",
"Certes, pour certaines personnes jeunes et sans attaches, partir peut sembler une aventure excitante. Il est vrai que la décision est plus simple quand on n'a pas encore de famille. Néanmoins, même dans ce cas, on mesure souvent la difficulté seulement une fois arrivé.",
"En somme, quitter son pays n'est jamais facile ; c'est un choix courageux qui demande de la préparation, de la patience et beaucoup de force intérieure."],
["quitter son pays | to leave one's country","les repères | points of reference","la séparation | separation","recommencer de zéro | to start from scratch","un immigrant qualifié | skilled immigrant","un sacrifice | sacrifice","sans attaches | with no ties","courageux / courageuse | brave","la force intérieure | inner strength","mesurer | to realise / gauge"],
["Quitter sa famille est très douloureux.","Il faut tout reconstruire.","Les premières années sont les plus difficiles.","Il faut beaucoup de courage.","On découvre la difficulté une fois arrivé."],
["Superlatif + subjonctif | …l'une des décisions les plus difficiles qu'on puisse prendre.","Si bien que | …si bien que le départ est aussi un sacrifice professionnel.","Plus-que-parfait / passé | Quand j'ai quitté mon pays, la séparation a été le moment le plus dur.","Une fois + participe | On mesure la difficulté une fois arrivé."])

add(98, [
"L'intégration des étrangers est un enjeu majeur pour de nombreux pays, surtout à une époque où l'immigration est nécessaire pour l'économie et le renouvellement de la population.",
"Selon moi, l'État a un rôle essentiel à jouer, et il peut agir dans trois domaines : la langue, l'emploi et les liens avec la population locale.",
"D'abord, il faudrait que l'État offre des cours de langue gratuits et accessibles à tous, y compris le soir pour ceux qui travaillent. Au Québec, les cours de francisation sont un bon exemple : en apprenant le français, les nouveaux arrivants peuvent trouver plus facilement un emploi et participer à la vie sociale.",
"Ensuite, l'État doit faciliter la reconnaissance des diplômes et de l'expérience acquis à l'étranger. Il est absurde qu'un médecin immigrant travaille comme chauffeur de taxi pendant des années parce que ses qualifications ne sont pas reconnues.",
"Certes, l'État ne peut pas forcer les gens à se rencontrer. Toutefois, l'intégration passe aussi par les rencontres. En finançant des associations, des activités culturelles ou des programmes de jumelage entre nouveaux arrivants et résidents, l'État aide à créer des liens. Bien que l'intégration soit aussi la responsabilité de chacun, ces mesures font une vraie différence.",
"En somme, un État qui investit dans l'intégration en tire des bénéfices pour toute la société : des travailleurs qualifiés, une économie plus dynamique et une population plus unie."],
["l'intégration | integration","un enjeu | an issue / stake","un étranger | foreigner","la francisation | French-language training","un nouvel arrivant | newcomer","la reconnaissance des diplômes | credential recognition","une qualification | qualification","financer | to fund","un programme de jumelage | buddy programme","uni(e) | united"],
["Apprendre la langue est la première étape.","Les diplômes étrangers devraient être reconnus plus vite.","Les associations jouent un grand rôle.","L'intégration profite à toute la société.","Chacun a sa part de responsabilité."],
["Il faudrait que + subjonctif | Il faudrait que l'État offre des cours de langue gratuits.","Il est absurde que + subjonctif | Il est absurde qu'un médecin immigrant travaille comme chauffeur.","Gérondif | En finançant des associations, l'État aide à créer des liens.","Bien que + subjonctif | Bien que l'intégration soit la responsabilité de chacun, ces mesures aident."])

add(99, [
"Certains pensent que l'école devrait se concentrer sur les matières « sérieuses » et abandonner la musique, le dessin ou le théâtre. Je ne partage pas du tout cet avis.",
"Pour ma part, je suis convaincu(e) que les matières culturelles ont toute leur place à l'école.",
"D'abord, ces matières développent des qualités essentielles : la créativité, l'imagination et la confiance en soi. Un enfant timide qui monte sur scène pour une pièce de théâtre apprend à s'exprimer devant les autres, ce qui l'aidera toute sa vie.",
"Ensuite, l'école est souvent le seul endroit où tous les enfants ont accès à l'art. Si les cours de musique ou de dessin disparaissaient, seuls les enfants de familles aisées pourraient en profiter, grâce à des cours privés. Ce serait une injustice.",
"Certes, les mathématiques, les sciences et la langue restent prioritaires, et le temps scolaire est limité. Il n'en reste pas moins que les élèves qui pratiquent des activités artistiques réussissent souvent mieux dans les autres matières, car ils sont plus motivés.",
"En définitive, supprimer les matières culturelles serait une grave erreur : l'école doit former des esprits complets, et non seulement des têtes bien remplies."],
["une matière | school subject","la créativité | creativity","l'imagination | imagination","la confiance en soi | self-confidence","monter sur scène | to go on stage","s'exprimer | to express oneself","l'accès à l'art | access to art","aisé(e) | well-off","une injustice | injustice","prioritaire | top priority"],
["L'art développe la créativité.","Le théâtre donne confiance en soi.","Tous les enfants doivent avoir accès à la culture.","Les élèves motivés réussissent mieux.","Les matières de base restent importantes."],
["Futur | …ce qui l'aidera toute sa vie.","Si + imparfait → conditionnel | Si les cours de musique disparaissaient, seuls les enfants aisés pourraient en profiter.","Il n'en reste pas moins que | Il n'en reste pas moins que ces élèves réussissent mieux.","Conditionnel | Supprimer les matières culturelles serait une grave erreur."])

add(100, [
"La lutte contre la pollution est l'un des grands défis de notre époque. Au Canada, où je vis maintenant, plusieurs mesures ont été prises, et elles méritent qu'on les examine.",
"Pour ma part, je pense que ces mesures vont dans la bonne direction, même si elles ne sont pas encore suffisantes.",
"D'abord, certaines décisions ont déjà des effets concrets. L'interdiction de nombreux plastiques à usage unique, comme les sacs ou les pailles, a réduit les déchets. Au Québec, les subventions pour l'achat de voitures électriques ont aussi encouragé beaucoup de familles à changer de véhicule.",
"Ensuite, la tarification du carbone pousse les entreprises à polluer moins. En faisant payer ceux qui émettent le plus, l'État les incite à investir dans des technologies plus propres.",
"Certes, ces mesures restent insuffisantes face à l'ampleur du problème. Le pays dépend encore beaucoup du pétrole, et les transports en commun sont peu développés en dehors des grandes villes, si bien que beaucoup de gens n'ont pas d'autre choix que la voiture.",
"En somme, les efforts sont réels, mais il faudrait que le gouvernement aille plus loin, notamment en développant les transports collectifs et les énergies renouvelables."],
["la pollution | pollution","une mesure | measure","le plastique à usage unique | single-use plastic","une subvention | subsidy","une voiture électrique | electric car","la tarification du carbone | carbon pricing","émettre | to emit","une technologie propre | clean technology","le pétrole | oil","les énergies renouvelables | renewable energy"],
["Les plastiques à usage unique sont interdits.","Les voitures électriques sont encouragées.","Faire payer les pollueurs est efficace.","Les transports en commun doivent être développés.","Les efforts restent insuffisants."],
["Passif | Plusieurs mesures ont été prises.","Gérondif | En faisant payer ceux qui émettent le plus, l'État les incite à investir.","Si bien que | …si bien que beaucoup de gens n'ont pas d'autre choix que la voiture.","Il faudrait que + subjonctif | Il faudrait que le gouvernement aille plus loin."])

# ---- Batch 5 (6 Dec 2026): questions 101–114 ----
add(101, [
"La question de la gratuité des soins de santé fait débat dans de nombreux pays, surtout à une époque où les dépenses médicales ne cessent d'augmenter.",
"Pour ma part, je suis convaincu(e) que les soins essentiels doivent être gratuits pour tous, même si cela pose des défis financiers.",
"D'abord, la santé est un droit fondamental. Personne ne devrait renoncer à se soigner parce qu'il n'a pas assez d'argent. Au Canada, grâce à l'assurance maladie publique, une famille modeste peut être opérée sans s'endetter, ce qui n'est pas le cas partout.",
"Ensuite, un système gratuit est aussi plus efficace pour la société. En se faisant soigner tôt, les gens évitent que de petits problèmes deviennent graves et coûteux. Une population en bonne santé travaille mieux et coûte moins cher à long terme.",
"Certes, la gratuité a un prix : il faut des impôts élevés, et les délais d'attente peuvent être longs, comme on le voit dans les urgences canadiennes. Il n'en reste pas moins qu'un système imparfait mais accessible vaut mieux qu'un système excellent réservé aux riches.",
"En définitive, il faudrait que les soins restent gratuits, tout en améliorant l'organisation pour réduire l'attente et en encourageant la prévention."],
["les soins de santé | health care","la gratuité | free access","un droit fondamental | fundamental right","l'assurance maladie | health insurance","s'endetter | to go into debt","se faire soigner | to get treatment","les impôts | taxes","un délai d'attente | waiting time","les urgences | emergency room","la prévention | prevention"],
["La santé ne devrait pas dépendre de l'argent.","Un système public protège les plus pauvres.","Les délais d'attente sont un vrai problème.","La prévention coûte moins cher que les soins.","Il faut améliorer l'organisation du système."],
["Conditionnel | Personne ne devrait renoncer à se soigner.","Éviter que + subjonctif | Les gens évitent que de petits problèmes deviennent graves.","Il n'en reste pas moins que | Il n'en reste pas moins qu'un système accessible vaut mieux.","Tout en + participe | …tout en améliorant l'organisation."])

add(102, [
"La vie des célébrités fascine le public : leurs mariages, leurs vacances ou leurs disputes font la une des magazines et des réseaux sociaux.",
"Selon moi, cet intérêt s'explique surtout par le rêve, la curiosité et le besoin de se comparer aux autres.",
"D'abord, les célébrités incarnent une vie que la plupart des gens ne vivront jamais : le luxe, les voyages, la beauté. En suivant leur quotidien, on s'évade un peu de sa propre routine, un peu comme en regardant un film.",
"Ensuite, ce qui attire, c'est de découvrir que ces stars ont aussi des problèmes. Quand une actrice divorce ou qu'un chanteur traverse une dépression, le public se sent plus proche d'eux, si bien qu'on a l'impression de les connaître personnellement.",
"Certes, cet intérêt peut devenir excessif. Les paparazzis ne respectent pas toujours la vie privée, et certaines personnes passent plus de temps à suivre les stars qu'à vivre leur propre vie. Bien que ce soit un divertissement, il faut savoir garder une distance.",
"En somme, la vie des célébrités nous attire parce qu'elle mélange le rêve et la réalité ; l'essentiel est de ne pas oublier que ce qu'on voit est souvent une image soigneusement construite."],
["une célébrité | celebrity","faire la une | to make the headlines","incarner | to embody","s'évader | to escape","le luxe | luxury","la vie privée | private life","un paparazzi | paparazzo","un divertissement | entertainment","garder une distance | to keep a distance","une image construite | carefully built image"],
["Les célébrités font rêver.","On aime savoir qu'elles ont des problèmes aussi.","La vie privée doit être respectée.","Les réseaux sociaux amplifient ce phénomène.","Ce qu'on voit n'est pas toujours la réalité."],
["Gérondif | En suivant leur quotidien, on s'évade de sa routine.","Mise en relief | Ce qui attire, c'est de découvrir que ces stars ont des problèmes.","Si bien que | …si bien qu'on a l'impression de les connaître.","Bien que + subjonctif | Bien que ce soit un divertissement, il faut garder une distance."])

add(103, [
"On dit souvent que la gentillesse est une qualité, mais certains pensent qu'elle peut aussi être prise pour de la faiblesse. La question est donc de savoir si elle aide vraiment à se faire respecter.",
"Pour ma part, je pense que la gentillesse aide beaucoup, à condition qu'elle s'accompagne de fermeté.",
"D'abord, une personne aimable crée un climat de confiance. Au travail, un responsable qui écoute et remercie son équipe obtient souvent plus d'efforts qu'un chef autoritaire. Les gens ont envie d'aider ceux qui les traitent bien.",
"Ensuite, la gentillesse permet de mieux résoudre les conflits. En restant calme et respectueux, on évite que la discussion devienne une dispute, et l'autre est plus disposé à écouter nos arguments.",
"Certes, il arrive que les personnes trop gentilles soient exploitées : on leur demande toujours plus parce qu'on sait qu'elles ne diront jamais non. Il est vrai que la gentillesse seule ne suffit pas toujours.",
"En définitive, la gentillesse aide à se faire écouter, mais elle doit aller de pair avec la capacité de dire non et de défendre ses limites."],
["la gentillesse | kindness","se faire respecter | to earn respect","la faiblesse | weakness","la fermeté | firmness","aimable | kind","un climat de confiance | atmosphere of trust","autoritaire | authoritarian","résoudre un conflit | to resolve a conflict","exploiter | to take advantage of","aller de pair avec | to go hand in hand with"],
["La gentillesse crée la confiance.","On peut être gentil et ferme.","Il faut savoir dire non.","Le respect se gagne avec le temps.","Un bon chef écoute son équipe."],
["À condition que + subjonctif | …à condition qu'elle s'accompagne de fermeté.","Éviter que + subjonctif | On évite que la discussion devienne une dispute.","Il arrive que + subjonctif | Il arrive que les personnes trop gentilles soient exploitées.","Futur dans une relative | …parce qu'on sait qu'elles ne diront jamais non."])

add(104, [
"De plus en plus de personnes consacrent leur temps libre à des associations pour aider les autres. Ce choix mérite qu'on s'y intéresse, surtout à une époque où l'individualisme semble progresser.",
"Pour ma part, je trouve cet engagement admirable et très utile, à la fois pour la société et pour les bénévoles eux-mêmes.",
"D'abord, sans les bénévoles, beaucoup de services n'existeraient pas. Les banques alimentaires, l'aide aux devoirs ou les visites aux personnes âgées reposent en grande partie sur des gens qui donnent leur temps gratuitement.",
"Ensuite, le bénévolat apporte beaucoup à ceux qui le pratiquent. On se sent utile, on rencontre des gens et on développe des compétences. Pour un nouvel arrivant, c'est même un excellent moyen de pratiquer la langue et d'obtenir une première expérience canadienne.",
"Certes, tout le monde n'a pas le temps de s'engager, surtout les parents qui travaillent ou ceux qui ont deux emplois. Il est vrai aussi que l'État ne devrait pas compter uniquement sur les bénévoles pour des services essentiels.",
"En somme, s'engager dans une association est une belle façon de rendre la société plus solidaire, et il faudrait que les entreprises encouragent davantage leurs employés à le faire."],
["le temps libre | free time","s'engager | to get involved","une association | non-profit","un bénévole | volunteer","le bénévolat | volunteering","l'individualisme | individualism","l'aide aux devoirs | homework help","se sentir utile | to feel useful","une expérience canadienne | Canadian experience","solidaire | caring"],
["Les bénévoles rendent des services essentiels.","Le bénévolat permet de rencontrer du monde.","On se sent utile en aidant les autres.","Tout le monde n'a pas le temps.","Les entreprises devraient encourager le bénévolat."],
["Conditionnel | Sans les bénévoles, beaucoup de services n'existeraient pas.","À la fois … et | …à la fois pour la société et pour les bénévoles.","Il est vrai que | Il est vrai que l'État ne devrait pas compter uniquement sur eux.","Il faudrait que + subjonctif | Il faudrait que les entreprises encouragent leurs employés."])

add(105, [
"La question de savoir à quel âge il vaut mieux émigrer touche beaucoup de familles, surtout à une époque où tant de personnes envisagent de s'installer à l'étranger.",
"Pour ma part, je pense qu'il est préférable d'émigrer jeune, entre vingt et trente-cinq ans environ, même si chaque âge présente des avantages.",
"D'abord, à cet âge, on s'adapte plus facilement. On apprend une langue plus vite, on accepte mieux de recommencer à zéro et on a souvent moins d'obligations familiales. De plus, les programmes d'immigration du Canada donnent plus de points aux candidats jeunes.",
"Ensuite, émigrer jeune laisse le temps de construire une carrière dans le nouveau pays. Si l'on arrive à cinquante ans, il est plus difficile de faire reconnaître son expérience et de retrouver un poste équivalent.",
"Certes, les personnes plus âgées ont des atouts : de l'expérience, des économies et une plus grande maturité. Il est vrai aussi que les enfants s'adaptent encore plus vite que les jeunes adultes. Néanmoins, bien qu'on puisse réussir à tout âge, la jeunesse reste un avantage.",
"En somme, il n'y a pas d'âge idéal pour tout le monde, mais plus on part tôt, plus on a de temps pour s'intégrer et réaliser ses projets."],
["émigrer | to emigrate","s'adapter | to adapt","recommencer à zéro | to start from scratch","une obligation familiale | family obligation","un programme d'immigration | immigration programme","un candidat | applicant","faire reconnaître | to have recognised","un poste équivalent | equivalent job","les économies | savings","la maturité | maturity"],
["Les jeunes s'adaptent plus vite.","L'âge compte dans les programmes d'immigration.","L'expérience est aussi un atout.","On peut réussir à tout âge.","Plus on part tôt, plus on a de temps."],
["Si + présent | Si l'on arrive à cinquante ans, il est plus difficile de retrouver un poste.","Bien que + subjonctif | Bien qu'on puisse réussir à tout âge, la jeunesse reste un avantage.","Plus … plus | Plus on part tôt, plus on a de temps pour s'intégrer.","Comparatif | À cet âge, on apprend une langue plus vite et on s'adapte plus facilement."])

add(106, [
"La question de savoir si les parents doivent contrôler les fréquentations de leurs enfants inquiète beaucoup de familles, surtout à une époque où les jeunes rencontrent aussi des gens en ligne.",
"Pour ma part, je pense que les parents doivent rester attentifs, mais que le contrôle doit diminuer avec l'âge.",
"D'abord, les jeunes enfants ne savent pas toujours reconnaître une mauvaise influence. Il est donc normal que les parents sachent avec qui ils jouent, chez qui ils vont et à qui ils parlent sur Internet. C'est une question de sécurité.",
"Ensuite, à l'adolescence, il faut surtout dialoguer. Un adolescent à qui l'on interdit tout risque de mentir ou de se rebeller. En discutant avec lui et en invitant ses amis à la maison, les parents peuvent mieux connaître son entourage sans l'espionner.",
"Certes, certains parents trop protecteurs empêchent leurs enfants de faire leurs propres expériences. Il est vrai que se tromper d'ami fait aussi partie de l'apprentissage. Toutefois, bien que l'autonomie soit importante, les parents ne doivent jamais fermer les yeux sur un danger réel.",
"En définitive, plutôt que de contrôler, il faudrait que les parents accompagnent leurs enfants, en leur apprenant à choisir eux-mêmes des amis qui leur font du bien."],
["les fréquentations | the people one spends time with","contrôler | to control","une mauvaise influence | bad influence","l'adolescence | adolescence","dialoguer | to talk things through","se rebeller | to rebel","l'entourage | circle of friends","espionner | to spy on","surprotecteur / surprotectrice | overprotective","accompagner | to guide"],
["Les parents doivent rester attentifs.","Le dialogue vaut mieux que l'interdiction.","L'autonomie s'apprend.","Il faut connaître les amis de ses enfants.","Internet pose de nouveaux risques."],
["Il est normal que + subjonctif | Il est normal que les parents sachent avec qui ils jouent.","Pronom relatif « à qui » | Un adolescent à qui l'on interdit tout risque de mentir.","Gérondif | En discutant avec lui, les parents connaissent mieux son entourage.","Il faudrait que + subjonctif | Il faudrait que les parents accompagnent leurs enfants."])

add(107, [
"On entend souvent dire que les jeunes sont de moins en moins polis. Pourtant, cette critique existe depuis des siècles, ce qui invite à la prudence.",
"Pour ma part, je ne suis pas vraiment d'accord : je pense que les jeunes ne sont pas moins polis, mais que les codes de politesse ont changé.",
"D'abord, la communication est devenue plus directe et plus informelle. Les jeunes tutoient plus facilement, écrivent des messages courts et utilisent moins de formules comme « je vous prie d'agréer ». Ce qui peut sembler impoli aux adultes est souvent simplement une autre façon de parler.",
"Ensuite, beaucoup de jeunes font preuve d'un grand respect sur des sujets que leurs parents négligeaient : le respect des différences, de l'environnement ou des personnes vulnérables. Ma nièce de seize ans, par exemple, cède toujours sa place dans le bus aux personnes âgées.",
"Certes, il est vrai que le téléphone peut rendre certains jeunes moins attentifs aux autres, par exemple quand ils ne disent pas bonjour parce qu'ils ont les yeux sur leur écran. Bien que ce comportement existe, il touche aussi beaucoup d'adultes.",
"En somme, plutôt que de critiquer, il faudrait que chaque génération fasse un effort pour comprendre les codes de l'autre, car la politesse reste une valeur partagée."],
["poli(e) | polite","la politesse | politeness","les codes | conventions","informel(le) | informal","tutoyer | to use 'tu'","une formule de politesse | polite phrase","le respect | respect","céder sa place | to give up one's seat","attentif / attentive | attentive","une génération | generation"],
["Les codes de politesse changent.","Chaque génération critique la suivante.","Les jeunes respectent les différences.","Le téléphone rend parfois moins attentif.","La politesse reste importante pour tous."],
["Mise en relief | Ce qui peut sembler impoli est souvent une autre façon de parler.","Relatif « que » | …des sujets que leurs parents négligeaient.","Bien que + subjonctif | Bien que ce comportement existe, il touche aussi les adultes.","Il faudrait que + subjonctif | Il faudrait que chaque génération fasse un effort."])

add(108, [
"Quand on s'installe à l'étranger, la question se pose souvent : faut-il rester proche de la communauté de son pays d'origine ? Ce sujet est important, surtout pour les nouveaux arrivants.",
"Pour ma part, je ne pense pas que ce soit indispensable, même si ces liens peuvent être très précieux au début.",
"D'abord, la communauté d'origine apporte un soutien rassurant. Dans les premiers mois, elle aide à trouver un logement, un emploi ou un médecin, et elle permet de parler sa langue et de partager ses traditions. Quand je suis arrivé(e), des compatriotes m'ont beaucoup aidé(e).",
"Ensuite, rester uniquement dans sa communauté peut freiner l'intégration. Si l'on ne parle que sa langue maternelle et qu'on ne fréquente que des compatriotes, on apprend moins vite la langue du pays et on comprend mal sa culture.",
"Certes, certaines personnes ont besoin de ce lien pour ne pas souffrir du mal du pays, et c'est tout à fait compréhensible. Il n'en reste pas moins que l'équilibre est essentiel.",
"En définitive, l'idéal est de garder des liens avec sa communauté tout en s'ouvrant à la société d'accueil, pour profiter du meilleur des deux mondes."],
["la communauté | community","le pays d'origine | home country","un compatriote | fellow countryman","le soutien | support","freiner | to slow down","l'intégration | integration","la langue maternelle | mother tongue","fréquenter | to spend time with","le mal du pays | homesickness","la société d'accueil | host society"],
["La communauté d'origine aide au début.","Il faut aussi s'ouvrir à la société d'accueil.","Parler seulement sa langue freine l'intégration.","Garder ses traditions est important.","L'équilibre est la clé."],
["Je ne pense pas que + subjonctif | Je ne pense pas que ce soit indispensable.","Si + présent | Si l'on ne parle que sa langue, on apprend moins vite.","Ne … que | On ne fréquente que des compatriotes.","Tout en + participe | …tout en s'ouvrant à la société d'accueil."])

add(109, [
"On dit souvent que la cuisine est l'âme d'un pays. La question de savoir si elle permet de faire connaître sa culture est intéressante, surtout à une époque où l'on trouve des restaurants du monde entier dans chaque ville.",
"Pour ma part, je suis tout à fait d'accord : la cuisine est l'un des meilleurs ambassadeurs d'un pays.",
"D'abord, la nourriture est accessible à tous. On n'a pas besoin de parler la langue pour apprécier un plat. Beaucoup de Canadiens ont découvert le Liban, le Vietnam ou l'Éthiopie grâce aux restaurants tenus par des immigrants.",
"Ensuite, un plat raconte une histoire. En expliquant pourquoi on mange tel plat pendant une fête ou d'où viennent ses ingrédients, on transmet des traditions, une géographie et même une mémoire familiale. Quand j'invite mes collègues à goûter la cuisine de mon pays, la conversation dure toute la soirée.",
"Certes, la cuisine ne montre qu'une partie de la culture : la littérature, la musique ou l'histoire sont aussi importantes. De plus, dans les restaurants, les recettes sont souvent adaptées aux goûts locaux, si bien qu'elles perdent parfois leur authenticité.",
"En somme, la cuisine est une porte d'entrée idéale vers une culture, à condition qu'elle donne envie d'aller plus loin et de découvrir le reste."],
["la cuisine | cooking / cuisine","l'âme | soul","un ambassadeur | ambassador","un plat | dish","un ingrédient | ingredient","une tradition | tradition","transmettre | to pass on","une recette | recipe","l'authenticité | authenticity","une porte d'entrée | a way in"],
["La cuisine rapproche les cultures.","On découvre un pays en goûtant ses plats.","Chaque plat a une histoire.","Les recettes sont parfois adaptées.","La culture, c'est aussi la musique et l'histoire."],
["Superlatif | La cuisine est l'un des meilleurs ambassadeurs d'un pays.","Gérondif | En expliquant d'où viennent les ingrédients, on transmet des traditions.","Si bien que | …si bien qu'elles perdent parfois leur authenticité.","À condition que + subjonctif | …à condition qu'elle donne envie d'aller plus loin."])

add(110, [
"La question de savoir s'il faut encourager les enfants à participer aux compétitions sportives fait débat, surtout à une époque où la pression de la performance touche même les plus jeunes.",
"Pour ma part, je suis plutôt d'accord, à condition que la compétition reste un plaisir et non une obligation.",
"D'abord, la compétition apprend des valeurs importantes : l'effort, la discipline et l'esprit d'équipe. En se préparant pour un match, un enfant comprend que les progrès demandent du travail régulier.",
"Ensuite, elle apprend à gérer la victoire et la défaite. Perdre un match permet de comprendre qu'un échec n'est pas une catastrophe et qu'on peut se relever. Ce sont des leçons utiles pour toute la vie, à l'école comme au travail.",
"Certes, certains parents ou entraîneurs mettent trop de pression sur les enfants, si bien que le sport devient une source de stress. Il arrive aussi que des enfants moins doués se sentent exclus. Il est donc essentiel que chacun puisse jouer, quel que soit son niveau.",
"En définitive, la compétition est bénéfique si elle est vécue comme un jeu ; l'important n'est pas de gagner, mais de progresser et de s'amuser ensemble."],
["une compétition | competition","encourager | to encourage","l'effort | effort","la discipline | discipline","l'esprit d'équipe | team spirit","la victoire / la défaite | win / loss","un échec | failure","se relever | to bounce back","un entraîneur | coach","doué(e) | talented"],
["La compétition apprend l'effort.","Perdre fait partie de l'apprentissage.","Il ne faut pas trop de pression.","Chaque enfant doit pouvoir jouer.","L'important, c'est de s'amuser."],
["À condition que + subjonctif | …à condition que la compétition reste un plaisir.","Gérondif | En se préparant pour un match, un enfant comprend l'effort.","Il est essentiel que + subjonctif | Il est essentiel que chacun puisse jouer.","Quel que soit | …quel que soit son niveau."])

add(111, [
"Internet occupe une place croissante dans la vie des enfants, y compris à l'école. La question de son impact sur leur éducation est donc essentielle.",
"Pour ma part, je pense qu'Internet a un impact globalement positif, à condition qu'il soit bien encadré par les parents et les enseignants.",
"D'abord, Internet donne accès à une quantité extraordinaire de connaissances. Un enfant curieux peut regarder une vidéo sur les volcans, visiter un musée en ligne ou apprendre une langue avec une application. Pendant la pandémie, c'est grâce à Internet que les élèves ont pu continuer à apprendre.",
"Ensuite, Internet prépare les enfants au monde de demain. En apprenant tôt à faire des recherches, à utiliser des outils numériques et à vérifier les sources, ils développent des compétences dont ils auront besoin dans leur future vie professionnelle.",
"Certes, Internet comporte aussi des dangers : les fausses informations, les contenus inappropriés, le cyberharcèlement ou la dépendance aux écrans. Bien que ces risques soient réels, interdire Internet ne serait pas une solution.",
"En somme, Internet peut être un formidable outil éducatif, mais il faudrait que les adultes apprennent aux enfants à l'utiliser de façon critique et raisonnable."],
["un impact | impact","l'éducation | education","les connaissances | knowledge","une application | app","les outils numériques | digital tools","vérifier les sources | to check sources","un contenu inapproprié | inappropriate content","le cyberharcèlement | cyberbullying","la dépendance aux écrans | screen addiction","encadrer | to supervise"],
["Internet ouvre l'accès au savoir.","Les enfants doivent apprendre à vérifier les sources.","Il faut limiter le temps d'écran.","Les dangers sont réels.","Les adultes doivent accompagner les enfants."],
["Mise en relief | C'est grâce à Internet que les élèves ont pu continuer à apprendre.","Pronom relatif « dont » | …des compétences dont ils auront besoin.","Bien que + subjonctif | Bien que ces risques soient réels, interdire Internet ne serait pas une solution.","Il faudrait que + subjonctif | Il faudrait que les adultes apprennent aux enfants à l'utiliser."])

add(112, [
"De plus en plus de jeunes adultes vivent encore chez leurs parents après vingt-cinq ans. Cette situation, autrefois mal vue, est aujourd'hui assez fréquente.",
"Pour ma part, je pense que cela peut être très pratique, à condition que ce soit une étape et non une solution définitive.",
"D'abord, l'avantage financier est évident. Avec le prix des loyers, vivre chez ses parents permet d'économiser pour acheter un logement, rembourser ses études ou lancer un projet. Un de mes amis a pu acheter un condo à trente ans grâce à ces années d'économie.",
"Ensuite, la vie en famille peut être agréable et solidaire. Les jeunes aident leurs parents à la maison, et les parents profitent de la compagnie de leurs enfants. Dans beaucoup de cultures, c'est d'ailleurs tout à fait normal.",
"Certes, rester trop longtemps peut retarder l'autonomie. Il est plus difficile de devenir adulte quand on n'a jamais géré un budget ou payé de factures. De plus, la cohabitation peut créer des tensions si chacun n'a pas son espace.",
"En définitive, vivre chez ses parents après vingt-cinq ans peut être un choix intelligent, pourvu que le jeune adulte participe aux dépenses et prépare son indépendance."],
["vivre chez ses parents | to live with one's parents","pratique | practical","économiser | to save","un loyer | rent","rembourser | to pay back","un condo | condominium","solidaire | supportive","l'autonomie | independence","la cohabitation | living together","les dépenses | expenses"],
["Rester chez ses parents permet d'économiser.","Dans certaines cultures, c'est normal.","Il faut participer aux tâches et aux dépenses.","L'autonomie s'apprend.","Chacun a besoin de son espace."],
["À condition que + subjonctif | …à condition que ce soit une étape.","Quand + présent | Il est difficile de devenir adulte quand on n'a jamais géré un budget.","Si + présent | La cohabitation peut créer des tensions si chacun n'a pas son espace.","Pourvu que + subjonctif | …pourvu que le jeune adulte participe aux dépenses."])

add(113, [
"Le théâtre et le cinéma racontent tous les deux des histoires, mais ils nous font vivre des expériences très différentes.",
"Pour ma part, j'ai une préférence pour le théâtre, même si j'aime aussi beaucoup le cinéma.",
"D'abord, ce qui me touche au théâtre, c'est la présence réelle des acteurs. Chaque représentation est unique : les comédiens entendent les rires et réagissent au public. Il se crée une émotion partagée qu'on ne ressent pas devant un écran.",
"Ensuite, le théâtre demande plus d'imagination. Avec un décor simple, le spectateur doit imaginer les lieux, ce qui le rend plus actif. Après une pièce, j'ai souvent envie d'en discuter pendant des heures.",
"Certes, le cinéma a de grands avantages : il est moins cher, plus accessible, et ses effets spéciaux nous transportent dans des mondes impossibles à recréer sur scène. Il est vrai aussi qu'au cinéma, on peut voir des films du monde entier, ce qui est plus rare au théâtre.",
"En somme, je préfère le théâtre pour l'émotion et la proximité, mais les deux arts se complètent : l'idéal serait de profiter des deux."],
["une pièce de théâtre | play","un film | film","un comédien / une comédienne | actor","une représentation | performance","le public | audience","une émotion partagée | shared emotion","un décor | set","un spectateur | spectator","les effets spéciaux | special effects","se compléter | to complement each other"],
["Chaque représentation est unique.","Le théâtre demande plus d'imagination.","Le cinéma est plus accessible.","Les effets spéciaux nous font rêver.","Les deux arts se complètent."],
["Mise en relief | Ce qui me touche au théâtre, c'est la présence des acteurs.","Il se crée … que | Il se crée une émotion partagée qu'on ne ressent pas devant un écran.","Relatif « ce qui » | …ce qui le rend plus actif.","Conditionnel | L'idéal serait de profiter des deux."])

add(114, [
"Beaucoup de foyers ont un chat, un chien ou un autre animal. La question de savoir pourquoi on veut un animal de compagnie est intéressante, car les raisons sont très variées.",
"Selon moi, on adopte un animal surtout pour l'affection qu'il apporte, mais aussi pour des raisons de santé et d'éducation.",
"D'abord, un animal offre une compagnie fidèle et un amour sans conditions. Pour une personne seule ou âgée, c'est une présence rassurante. Quand on rentre du travail, être accueilli par un chien heureux rend la journée plus belle.",
"Ensuite, un animal a des effets positifs sur la santé. Promener son chien oblige à marcher tous les jours, et caresser un chat réduit le stress. Pour les enfants, s'occuper d'un animal apprend aussi la responsabilité et le respect des êtres vivants.",
"Certes, certaines personnes adoptent un animal sur un coup de tête, parce qu'il est mignon, sans penser aux contraintes : les frais de vétérinaire, les vacances ou le temps nécessaire. Ce sont souvent ces animaux qui sont abandonnés plus tard.",
"En somme, les raisons d'avoir un animal sont nombreuses et belles, mais il faudrait que chacun réfléchisse bien avant de s'engager, car un animal n'est pas un jouet."],
["un animal de compagnie | pet","un foyer | household","l'affection | affection","fidèle | loyal","un amour sans conditions | unconditional love","caresser | to stroke","la responsabilité | responsibility","sur un coup de tête | on a whim","les frais de vétérinaire | vet bills","abandonner | to abandon"],
["Un animal apporte de l'affection.","Promener un chien fait faire de l'exercice.","Les enfants apprennent la responsabilité.","Il faut penser aux contraintes.","Un animal n'est pas un jouet."],
["Pronom relatif « que » | …pour l'affection qu'il apporte.","Infinitif sujet | Promener son chien oblige à marcher tous les jours.","Mise en relief | Ce sont souvent ces animaux qui sont abandonnés.","Il faudrait que + subjonctif | Il faudrait que chacun réfléchisse bien avant de s'engager."])

# ---- Batch 6 (6 Dec 2026): questions 115–128 ----
add(115, [
"La question de savoir s'il faut faire de longues études pour réussir sa vie se pose à beaucoup de jeunes, surtout à une époque où les études coûtent de plus en plus cher.",
"Pour ma part, je ne pense pas que de longues études soient indispensables, même si elles aident beaucoup dans certains domaines.",
"D'abord, tout dépend de ce qu'on entend par « réussir sa vie ». Pour certains, c'est gagner beaucoup d'argent ; pour d'autres, c'est avoir une famille heureuse ou faire un métier qu'on aime. Un artisan passionné peut être bien plus épanoui qu'un avocat surmené.",
"Ensuite, il existe de nombreux métiers bien payés qui ne demandent pas de longues études : électricien, plombier ou technicien, par exemple. Au Canada, ces métiers manquent de travailleurs, si bien que les formations courtes offrent d'excellentes perspectives.",
"Certes, pour devenir médecin, ingénieur ou chercheur, de longues études restent obligatoires. Il est vrai aussi qu'en moyenne, les diplômés universitaires gagnent plus. Néanmoins, bien qu'un diplôme ouvre des portes, il ne garantit ni le bonheur ni le succès.",
"En somme, ce qui compte vraiment, c'est de choisir une voie qui nous correspond et de continuer à apprendre toute sa vie, quelle que soit la durée de nos études."],
["réussir sa vie | to succeed in life","de longues études | long studies","un artisan | craftsperson","épanoui(e) | fulfilled","surmené(e) | overworked","un métier manuel | trade","une formation courte | short training","les perspectives | prospects","un diplômé | graduate","une voie | path"],
["Réussir sa vie, c'est différent pour chacun.","Les métiers manuels offrent de bonnes perspectives.","Certaines professions exigent de longues études.","Un diplôme ne garantit pas le bonheur.","Il faut continuer à apprendre toute sa vie."],
["Je ne pense pas que + subjonctif | Je ne pense pas que de longues études soient indispensables.","Si bien que | …si bien que les formations courtes offrent d'excellentes perspectives.","Ni … ni | Il ne garantit ni le bonheur ni le succès.","Quel que soit | …quelle que soit la durée de nos études."])

add(116, [
"On entend parfois dire que tout le monde peut devenir responsable d'une équipe ou d'un service. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je ne crois pas que tout le monde soit capable d'occuper ces fonctions, même si beaucoup de gens peuvent apprendre à le faire.",
"D'abord, être responsable demande des qualités particulières : savoir prendre des décisions, gérer les conflits, motiver les autres et accepter la pression. Certaines personnes très compétentes dans leur travail n'aiment pas du tout diriger, et elles sont plus heureuses sans cette responsabilité.",
"Ensuite, le rôle de responsable exige souvent de faire des choix difficiles, comme refuser une demande ou annoncer une mauvaise nouvelle. Quelqu'un qui veut plaire à tout le monde risque d'être malheureux dans ce poste.",
"Certes, beaucoup de compétences de leadership s'apprennent, grâce à la formation et à l'expérience. Il arrive aussi que des personnes timides deviennent d'excellents responsables, justement parce qu'elles savent écouter.",
"En définitive, ce n'est pas une question de capacité seulement, mais aussi d'envie : il faudrait que chacun puisse essayer, sans qu'on oblige ceux qui préfèrent rester experts dans leur domaine."],
["un(e) responsable | manager","diriger | to lead","prendre des décisions | to make decisions","gérer un conflit | to manage a conflict","motiver | to motivate","la pression | pressure","le leadership | leadership","plaire | to please","un expert | expert","une fonction | role"],
["Diriger demande des qualités particulières.","Le leadership peut s'apprendre.","Tout le monde n'a pas envie de diriger.","Savoir écouter est essentiel.","On peut réussir sans être responsable."],
["Je ne crois pas que + subjonctif | Je ne crois pas que tout le monde soit capable de diriger.","Il arrive que + subjonctif | Il arrive que des personnes timides deviennent d'excellents responsables.","Il faudrait que + subjonctif | Il faudrait que chacun puisse essayer.","Sans que + subjonctif | …sans qu'on oblige ceux qui préfèrent rester experts."])

add(117, [
"On entend souvent dire que, grâce à Internet, nous n'avons jamais été aussi bien informés. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense qu'Internet nous donne accès à plus d'informations, mais pas forcément à une meilleure information.",
"D'abord, il est indéniable qu'Internet a démocratisé l'accès au savoir. En quelques secondes, on peut lire des journaux du monde entier, consulter des études scientifiques ou suivre l'actualité en direct. Autrefois, il fallait acheter un journal ou aller à la bibliothèque.",
"Ensuite, Internet permet d'entendre des voix différentes. Des citoyens peuvent témoigner d'événements que les grands médias ignorent, ce qui enrichit notre vision du monde.",
"Certes, Internet est aussi plein de fausses informations, de rumeurs et de théories du complot. Les algorithmes nous montrent surtout ce qui confirme nos opinions, si bien qu'on peut s'enfermer dans une bulle. Bien que l'information soit partout, encore faut-il savoir la trier.",
"En somme, Internet peut nous rendre mieux informés, à condition qu'on apprenne à vérifier les sources et à développer son esprit critique."],
["être informé(e) | to be informed","l'accès au savoir | access to knowledge","l'actualité | current events","témoigner | to bear witness","les grands médias | mainstream media","une fausse information | fake news","une théorie du complot | conspiracy theory","un algorithme | algorithm","une bulle | bubble","vérifier les sources | to check sources"],
["Internet donne accès à beaucoup d'informations.","Il faut vérifier les sources.","Les fausses nouvelles circulent vite.","Les algorithmes renforcent nos opinions.","L'esprit critique est essentiel."],
["Il est indéniable que | Il est indéniable qu'Internet a démocratisé l'accès au savoir.","Si bien que | …si bien qu'on peut s'enfermer dans une bulle.","Encore faut-il (inversion) | Encore faut-il savoir la trier.","À condition que + subjonctif | …à condition qu'on apprenne à vérifier les sources."])

add(118, [
"L'avion est l'un des moyens de transport les plus polluants. La question de savoir si les gouvernements devraient limiter nos trajets aériens fait donc débat, surtout à une époque où le climat se réchauffe.",
"Pour ma part, je pense qu'il faudrait réduire les vols, mais je ne suis pas favorable à une limitation imposée à chaque citoyen.",
"D'abord, il est urgent d'agir. Un seul aller-retour transatlantique émet autant de CO2 que des mois de chauffage. Si personne ne change ses habitudes, les objectifs climatiques ne seront jamais atteints.",
"Ensuite, il existe des solutions moins autoritaires qu'un quota par personne. L'État pourrait taxer davantage les billets d'avion, développer les trains rapides pour les courtes distances ou interdire les vols quand un train fait le même trajet en moins de trois heures, comme c'est le cas en France.",
"Certes, limiter les vols poserait des problèmes, notamment pour les immigrants qui veulent revoir leur famille ou pour les régions qui vivent du tourisme. Il serait injuste que seuls les riches puissent encore voyager.",
"En définitive, je pense qu'il faut réduire les vols de manière juste : encourager les alternatives et taxer surtout ceux qui prennent l'avion très souvent, plutôt que d'interdire."],
["un trajet en avion | flight","polluant(e) | polluting","émettre | to emit","un aller-retour | round trip","un objectif climatique | climate target","un quota | quota","taxer | to tax","un train rapide | high-speed train","une alternative | alternative","autoritaire | authoritarian"],
["L'avion pollue énormément.","Le train peut remplacer l'avion sur les courtes distances.","Il faut éviter les mesures injustes.","Les grands voyageurs devraient payer plus.","Chacun peut voyager moins souvent."],
["Si + présent → futur | Si personne ne change ses habitudes, les objectifs ne seront jamais atteints.","Conditionnel | L'État pourrait taxer davantage les billets.","Il serait injuste que + subjonctif | Il serait injuste que seuls les riches puissent voyager.","Plutôt que de + infinitif | …plutôt que d'interdire."])

add(119, [
"L'idée d'un monde sans frontières, sans passeports ni visas fait rêver beaucoup de gens, surtout à une époque où tant de personnes voudraient pouvoir circuler librement.",
"Pour ma part, je trouve cette idée très belle, mais je ne pense pas qu'elle soit réalisable aujourd'hui.",
"D'abord, il existe déjà des exemples encourageants. Dans l'espace Schengen, en Europe, on peut voyager d'un pays à l'autre sans contrôle. Cela montre que des pays qui se font confiance peuvent ouvrir leurs frontières.",
"Ensuite, un monde sans frontières permettrait à chacun de travailler et d'étudier où il veut. Les talents circuleraient librement, et les familles séparées pourraient se retrouver plus facilement.",
"Certes, les différences entre les pays sont encore énormes : de salaires, de sécurité, de systèmes de santé. Si toutes les frontières disparaissaient du jour au lendemain, certains pays seraient débordés, si bien que les services publics ne pourraient plus fonctionner. De plus, les États veulent garder le contrôle pour des raisons de sécurité.",
"En somme, un monde sans frontières reste un idéal ; pour qu'il devienne possible un jour, il faudrait d'abord réduire les inégalités entre les pays."],
["une frontière | border","un passeport | passport","un visa | visa","circuler librement | to move freely","l'espace Schengen | Schengen area","se faire confiance | to trust each other","les talents | talented people","débordé(e) | overwhelmed","les inégalités | inequalities","un idéal | ideal"],
["L'espace Schengen montre que c'est possible à petite échelle.","Les inégalités entre pays sont trop grandes.","La sécurité reste une priorité pour les États.","Circuler librement est un beau rêve.","Il faut réduire les inégalités d'abord."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'elle soit réalisable.","Conditionnel | Les talents circuleraient librement.","Si + imparfait → conditionnel | Si toutes les frontières disparaissaient, certains pays seraient débordés.","Pour que + subjonctif | Pour qu'il devienne possible un jour, il faudrait réduire les inégalités."])

add(120, [
"Les caméras de surveillance se multiplient dans les rues, les gares et les magasins. La question de savoir si elles améliorent vraiment la sécurité fait débat, surtout à une époque où l'on parle beaucoup de vie privée.",
"Pour ma part, je pense qu'elles peuvent être utiles, mais qu'elles ne suffisent pas à garantir la sécurité.",
"D'abord, les caméras aident la police à résoudre des crimes. Grâce aux images, on peut identifier un voleur ou reconstituer un accident. Dans le métro de Montréal, par exemple, elles ont permis de retrouver rapidement des enfants perdus.",
"Ensuite, elles peuvent avoir un effet dissuasif. Une personne qui sait qu'elle est filmée hésitera davantage avant de commettre un délit, ce qui rassure aussi les passants.",
"Certes, plusieurs études montrent que les caméras déplacent souvent la délinquance vers d'autres quartiers plutôt que de la faire disparaître. De plus, bien qu'elles protègent, elles menacent notre vie privée si les images sont mal utilisées.",
"En définitive, les caméras sont un outil parmi d'autres ; il faudrait qu'elles soient strictement encadrées par la loi et accompagnées de prévention et de présence humaine."],
["une caméra de surveillance | CCTV camera","un lieu public | public place","la sécurité | safety","résoudre un crime | to solve a crime","identifier | to identify","un effet dissuasif | deterrent effect","commettre un délit | to commit an offence","la délinquance | crime","la vie privée | privacy","encadrer | to regulate"],
["Les caméras aident la police.","Elles ont un effet dissuasif.","Elles ne remplacent pas la présence humaine.","La vie privée doit être protégée.","Il faut des règles claires."],
["Futur | Une personne qui sait qu'elle est filmée hésitera davantage.","Plutôt que de + infinitif | …plutôt que de la faire disparaître.","Bien que + subjonctif | Bien qu'elles protègent, elles menacent notre vie privée.","Il faudrait que + subjonctif | Il faudrait qu'elles soient strictement encadrées."])

add(121, [
"La question de savoir s'il est essentiel d'apprendre des langues étrangères est importante, surtout à une époque où les traducteurs automatiques deviennent de plus en plus performants.",
"Pour ma part, je suis convaincu(e) qu'apprendre des langues reste essentiel, même avec ces outils.",
"D'abord, parler plusieurs langues ouvre des portes professionnelles. Au Canada, être bilingue français-anglais est un énorme atout sur le marché du travail, surtout dans la fonction publique. C'est d'ailleurs pour cette raison que j'apprends le français.",
"Ensuite, une langue n'est pas seulement un outil : c'est une porte d'entrée vers une culture. En apprenant le français, on découvre l'humour, les chansons et la façon de penser des francophones, ce qu'aucune application de traduction ne peut nous transmettre.",
"Certes, apprendre une langue demande beaucoup de temps et d'efforts, et l'anglais permet déjà de communiquer presque partout. Il est vrai aussi que les traducteurs rendent de grands services en voyage. Néanmoins, bien qu'ils soient pratiques, ils ne remplacent pas une vraie conversation.",
"En somme, apprendre des langues étrangères enrichit à la fois notre carrière et notre esprit, et il faudrait que l'école commence le plus tôt possible."],
["une langue étrangère | foreign language","un traducteur automatique | machine translator","bilingue | bilingual","un atout | asset","la fonction publique | public service","une porte d'entrée | gateway","transmettre | to convey","l'humour | humour","communiquer | to communicate","enrichir | to enrich"],
["Le bilinguisme est un atout au Canada.","Une langue ouvre sur une culture.","Les traducteurs ne remplacent pas la conversation.","Apprendre une langue demande des efforts.","Il faut commencer tôt."],
["Mise en relief | C'est pour cette raison que j'apprends le français.","Gérondif | En apprenant le français, on découvre l'humour des francophones.","Bien que + subjonctif | Bien qu'ils soient pratiques, ils ne remplacent pas une conversation.","Il faudrait que + subjonctif | Il faudrait que l'école commence le plus tôt possible."])

add(122, [
"La question du financement des universités est importante, surtout à une époque où les frais de scolarité augmentent et où la recherche devient un enjeu économique majeur.",
"Pour ma part, je suis convaincu(e) que les universités devraient recevoir davantage de financements publics.",
"D'abord, un meilleur financement permettrait de réduire les frais de scolarité. Aujourd'hui, beaucoup d'étudiants terminent leurs études avec des dettes énormes, si bien que certains jeunes talentueux renoncent tout simplement à l'université.",
"Ensuite, la recherche universitaire profite à toute la société. Les vaccins, les nouvelles technologies ou les solutions contre le changement climatique naissent souvent dans les laboratoires des universités. En investissant dans la recherche, un pays prépare son avenir.",
"Certes, l'argent public n'est pas illimité, et les hôpitaux ou les écoles primaires en ont aussi besoin. Il est vrai également que certaines universités pourraient mieux gérer leur budget. Toutefois, bien que les besoins soient nombreux, l'éducation supérieure reste un investissement rentable à long terme.",
"En définitive, il faudrait que l'État augmente le financement des universités, tout en exigeant une gestion transparente et un accès plus égal pour tous les étudiants."],
["le financement | funding","une université | university","les frais de scolarité | tuition fees","une dette | debt","renoncer à | to give up on","la recherche | research","un laboratoire | laboratory","investir | to invest","rentable | profitable","transparent(e) | transparent"],
["Les étudiants s'endettent trop.","La recherche profite à toute la société.","L'argent public est limité.","L'éducation est un investissement.","L'accès doit être égal pour tous."],
["Conditionnel | Un meilleur financement permettrait de réduire les frais de scolarité.","Si bien que | …si bien que certains jeunes renoncent à l'université.","Gérondif | En investissant dans la recherche, un pays prépare son avenir.","Il faudrait que + subjonctif | Il faudrait que l'État augmente le financement."])

add(123, [
"Faire découvrir son pays à un touriste étranger est un vrai plaisir. Puisque je vis maintenant au Canada, je vais parler de ce que je proposerais à quelqu'un qui découvre ce pays pour la première fois.",
"Pour ma part, je lui proposerais trois expériences : une ville historique, la nature sauvage et une activité typique de l'hiver.",
"D'abord, je l'emmènerais à Québec. Le Vieux-Québec, avec ses rues pavées et ses fortifications, est le seul ensemble fortifié d'Amérique du Nord au nord du Mexique. On y comprend l'histoire francophone du pays, et la cuisine y est délicieuse.",
"Ensuite, je lui ferais découvrir la nature, qui est la plus grande richesse du Canada. Une randonnée dans un parc national, une excursion pour observer les baleines à Tadoussac ou une nuit au bord d'un lac lui montreraient des paysages qu'on ne trouve nulle part ailleurs.",
"Certes, s'il venait en été, il ne pourrait pas vivre l'hiver canadien. Pourtant, c'est ce qui rend le pays unique : si possible, je lui conseillerais de revenir en février pour faire du patin sur un lac gelé ou participer au Carnaval de Québec.",
"En somme, ces activités permettraient au touriste de découvrir à la fois l'histoire, la nature et le mode de vie des Canadiens, ce qui est la meilleure façon de comprendre un pays."],
["faire découvrir | to show around","un touriste | tourist","une ville historique | historic city","les fortifications | fortifications","une rue pavée | cobbled street","la nature sauvage | wilderness","un parc national | national park","observer les baleines | to watch whales","un lac gelé | frozen lake","le Carnaval de Québec | Québec Winter Carnival"],
["Le Vieux-Québec raconte l'histoire du pays.","La nature est la grande richesse du Canada.","L'hiver rend le pays unique.","On découvre un pays par ses habitants.","Il faut goûter la cuisine locale."],
["Conditionnel | Je l'emmènerais à Québec.","Superlatif | …la plus grande richesse du Canada.","Si + imparfait → conditionnel | S'il venait en été, il ne pourrait pas vivre l'hiver.","Mise en relief | C'est ce qui rend le pays unique."])

add(124, [
"Le manque d'activité physique est devenu un vrai problème de santé publique, surtout à une époque où l'on passe des heures assis devant des écrans.",
"Selon moi, on pourrait encourager les gens à faire plus de sport en agissant sur trois choses : le prix, la facilité d'accès et le plaisir.",
"D'abord, il faudrait que le sport soit moins cher. Beaucoup de familles renoncent aux activités sportives parce que les abonnements et l'équipement coûtent trop cher. Des installations municipales gratuites ou à bas prix permettraient à tout le monde d'en profiter.",
"Ensuite, il faut intégrer le sport dans la vie quotidienne. Si les villes construisaient plus de pistes cyclables et de parcs, les gens iraient au travail à vélo ou marcheraient davantage, sans même y penser. Les entreprises pourraient aussi offrir des pauses actives ou des salles de sport.",
"Certes, certaines personnes n'aiment tout simplement pas le sport, et on ne peut pas les forcer. C'est pourquoi il faut surtout insister sur le plaisir : la danse, la randonnée ou le jardinage sont aussi des activités physiques. En trouvant une activité qu'on aime, on la pratique plus longtemps.",
"En somme, pour encourager le sport, il ne suffit pas de répéter que c'est bon pour la santé : il faut le rendre accessible, pratique et amusant."],
["l'activité physique | physical activity","la santé publique | public health","sédentaire | sedentary","un abonnement | membership","une installation sportive | sports facility","une piste cyclable | bike lane","une pause active | active break","le jardinage | gardening","accessible | accessible","amusant(e) | fun"],
["Le sport doit être abordable.","Les villes doivent favoriser la marche et le vélo.","Le plaisir est la meilleure motivation.","Les entreprises peuvent aider.","Toute activité physique compte."],
["Il faudrait que + subjonctif | Il faudrait que le sport soit moins cher.","Si + imparfait → conditionnel | Si les villes construisaient plus de pistes cyclables, les gens marcheraient davantage.","Gérondif | En trouvant une activité qu'on aime, on la pratique plus longtemps.","Il ne suffit pas de | Il ne suffit pas de répéter que c'est bon pour la santé."])

add(125, [
"Dans un monde du travail qui change très vite, la formation continue devient essentielle. La question est de savoir si les employeurs doivent l'offrir à tous, et si elle est utile pour chacun.",
"Pour ma part, je suis convaincu(e) que la formation tout au long de la vie est utile à tous, et que les employeurs ont intérêt à l'offrir.",
"D'abord, les métiers évoluent constamment. Avec l'intelligence artificielle et les nouvelles technologies, des compétences qui étaient indispensables il y a dix ans deviennent dépassées. Sans formation, un employé risque de perdre son emploi.",
"Ensuite, la formation profite aussi à l'entreprise. Un employé qui apprend de nouvelles choses est plus motivé, plus efficace et reste plus longtemps. En investissant dans ses équipes, l'entreprise évite de devoir recruter sans cesse.",
"Certes, toutes les formations ne sont pas utiles : certaines sont trop théoriques ou ne correspondent pas aux besoins réels. Il est vrai aussi que certains employés n'ont pas envie de se former. Néanmoins, bien que l'envie varie, l'occasion doit être offerte à chacun.",
"En définitive, il faudrait que la formation continue devienne un droit pour tous les travailleurs, adapté à leurs besoins et à leur rythme."],
["la formation continue | continuing education","tout au long de la vie | lifelong","un employeur | employer","évoluer | to evolve","une compétence | skill","dépassé(e) | outdated","l'intelligence artificielle | AI","investir | to invest","recruter | to hire","un droit | right"],
["Les métiers changent vite.","Se former permet de garder son emploi.","La formation motive les employés.","Toutes les formations ne se valent pas.","Chacun devrait y avoir droit."],
["Relatif « qui » + imparfait | Des compétences qui étaient indispensables deviennent dépassées.","Gérondif | En investissant dans ses équipes, l'entreprise évite de recruter sans cesse.","Bien que + subjonctif | Bien que l'envie varie, l'occasion doit être offerte.","Il faudrait que + subjonctif | Il faudrait que la formation continue devienne un droit."])

add(126, [
"On entend souvent dire que, pour évoluer dans son entreprise, il suffit d'être compétent. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense que la compétence est indispensable, mais qu'elle ne suffit pas toujours pour obtenir une promotion.",
"D'abord, il est évident qu'un employé qui fait bien son travail a plus de chances d'être remarqué. Un employeur fait confiance à quelqu'un de fiable, et c'est la compétence qui permet de gagner le respect de ses collègues.",
"Ensuite, les relations humaines jouent un rôle très important. Savoir communiquer, travailler en équipe et se faire connaître de ses supérieurs compte autant que les compétences techniques. Ma collègue, par exemple, a obtenu une promotion surtout parce qu'elle savait présenter ses idées en réunion.",
"Certes, dans certaines entreprises, le réseau ou les relations personnelles comptent malheureusement plus que le mérite, ce qui crée de l'injustice. Il est vrai que des personnes très compétentes restent parfois au même poste parce qu'elles sont trop discrètes.",
"En somme, être compétent est la base, mais il faudrait aussi que chacun apprenne à valoriser son travail et à développer ses compétences relationnelles."],
["évoluer | to progress","une promotion | promotion","compétent(e) | competent","fiable | reliable","un supérieur | superior","les compétences techniques | hard skills","les compétences relationnelles | soft skills","le mérite | merit","discret / discrète | discreet","valoriser | to showcase"],
["La compétence est la base.","Savoir communiquer est essentiel.","Le réseau compte parfois trop.","Il faut valoriser son travail.","Les personnes discrètes sont parfois oubliées."],
["Mise en relief | C'est la compétence qui permet de gagner le respect.","Infinitifs sujets | Savoir communiquer compte autant que les compétences techniques.","Relatif « ce qui » | …ce qui crée de l'injustice.","Il faudrait que + subjonctif | Il faudrait que chacun apprenne à valoriser son travail."])

add(127, [
"Le commerce en ligne s'est énormément développé, surtout depuis la pandémie. La question de savoir si l'on peut tout acheter sur Internet se pose donc sérieusement.",
"Pour ma part, je pense qu'on peut acheter presque tout en ligne, mais que ce n'est pas toujours souhaitable.",
"D'abord, Internet offre un choix immense et des prix souvent plus bas. On peut comparer les produits, lire les avis des clients et recevoir sa commande à la maison en quelques jours. Pour les personnes âgées ou celles qui vivent loin des magasins, c'est un service très précieux.",
"Ensuite, certains achats sont même plus pratiques en ligne : les billets de train, les livres ou les produits introuvables dans sa ville. En commandant sur Internet, on gagne aussi beaucoup de temps.",
"Certes, il y a des produits qu'on préfère voir ou essayer avant d'acheter : les vêtements, les chaussures ou les fruits et légumes frais. De plus, si tout le monde achetait en ligne, les petits commerces de quartier disparaîtraient, et les livraisons augmentent la pollution.",
"En définitive, Internet est un outil pratique, mais il me semble important de continuer à soutenir les commerces locaux, qui font vivre nos quartiers."],
["le commerce en ligne | e-commerce","une commande | order","un avis client | customer review","comparer | to compare","la livraison | delivery","introuvable | impossible to find","essayer | to try on","un commerce de quartier | local shop","soutenir | to support","faire vivre | to keep alive"],
["Internet offre un grand choix.","On gagne du temps en achetant en ligne.","Certains produits doivent être essayés.","Les petits commerces sont menacés.","Les livraisons polluent."],
["Gérondif | En commandant sur Internet, on gagne du temps.","Pronom relatif « qu' » | Il y a des produits qu'on préfère voir avant d'acheter.","Si + imparfait → conditionnel | Si tout le monde achetait en ligne, les petits commerces disparaîtraient.","Il me semble important de | Il me semble important de soutenir les commerces locaux."])

add(128, [
"La question de savoir si la vie en ville est plus facile pour les personnes âgées qu'à la campagne est importante, surtout à une époque où la population vieillit rapidement.",
"Pour ma part, je pense que la ville offre plus de facilités pratiques, mais que la campagne peut offrir une meilleure qualité de vie.",
"D'abord, en ville, tout est proche : les hôpitaux, les pharmacies, les commerces et les transports en commun. Une personne âgée qui ne conduit plus peut rester autonome beaucoup plus longtemps. C'est d'ailleurs pour cette raison que mes grands-parents ont déménagé en ville à soixante-quinze ans.",
"Ensuite, la ville propose de nombreuses activités : des clubs, des cours, des spectacles, ce qui aide à rompre la solitude et à garder l'esprit actif.",
"Certes, la campagne a aussi des avantages : le calme, l'air pur, un jardin et souvent des voisins qui se connaissent et s'entraident. Il est vrai que la ville peut être stressante et bruyante. Toutefois, bien que la campagne soit agréable, l'isolement y devient un vrai danger quand la santé se dégrade.",
"En somme, la ville est plus pratique pour les personnes âgées, mais l'idéal serait de vivre dans une petite ville ou un village bien desservi, qui combine services et tranquillité."],
["une personne âgée | elderly person","la qualité de vie | quality of life","autonome | independent","les transports en commun | public transport","rompre la solitude | to break isolation","garder l'esprit actif | to stay mentally active","s'entraider | to help each other","bruyant(e) | noisy","l'isolement | isolation","bien desservi(e) | well served"],
["En ville, tout est proche.","La campagne est plus calme.","L'isolement est dangereux avec l'âge.","Les activités aident à rester actif.","Chaque choix a ses avantages."],
["Mise en relief | C'est pour cette raison que mes grands-parents ont déménagé.","Relatif « ce qui » | …ce qui aide à rompre la solitude.","Bien que + subjonctif | Bien que la campagne soit agréable, l'isolement y devient un danger.","Conditionnel | L'idéal serait de vivre dans une petite ville."])

# ---- Batch 7 (6 Dec 2026): questions 129–142 ----
add(129, [
"La question de savoir s'il faut obliger les enfants à faire du sport fait débat, surtout à une époque où beaucoup d'enfants passent des heures devant les écrans.",
"Pour ma part, je pense qu'il faut encourager fortement les enfants à bouger, mais sans les forcer à pratiquer un sport qu'ils n'aiment pas.",
"D'abord, l'activité physique est indispensable à leur santé. Elle aide à prévenir l'obésité, renforce les os et améliore le sommeil. C'est pourquoi l'éducation physique à l'école doit rester obligatoire.",
"Ensuite, le sport apprend des valeurs importantes, comme l'effort, le respect des règles et l'esprit d'équipe. Un enfant qui s'entraîne régulièrement apprend aussi à persévérer, ce qui lui servira toute sa vie.",
"Certes, si on oblige un enfant à faire un sport qu'il déteste, il risque de s'en dégoûter pour toujours. Il est donc préférable qu'il puisse essayer plusieurs activités — natation, danse, escalade — jusqu'à trouver celle qui lui plaît.",
"En somme, il ne faut pas obliger les enfants à pratiquer un sport précis, mais il faudrait que chaque enfant ait une activité physique régulière qu'il a choisie lui-même."],
["une activité sportive | sports activity","obliger | to force","bouger | to move","l'obésité | obesity","l'éducation physique | PE","persévérer | to persevere","l'esprit d'équipe | team spirit","se dégoûter de | to be put off","l'escalade | climbing","régulier / régulière | regular"],
["Bouger est essentiel pour la santé.","Le sport apprend l'effort.","Il ne faut pas forcer un enfant.","Chaque enfant doit trouver son activité.","L'école a un rôle à jouer."],
["Futur | …ce qui lui servira toute sa vie.","Si + présent | Si on oblige un enfant, il risque de s'en dégoûter.","Il est préférable que + subjonctif | Il est préférable qu'il puisse essayer plusieurs activités.","Il faudrait que + subjonctif | Il faudrait que chaque enfant ait une activité régulière."])

add(130, [
"La question de la contribution des immigrés à un pays est souvent débattue, surtout à une époque où l'immigration est au cœur des discussions politiques.",
"Pour ma part, je suis convaincu(e) que les immigrés apportent une valeur importante, sur le plan économique comme culturel.",
"D'abord, les immigrés comblent des besoins de main-d'œuvre. Au Canada, la population vieillit, si bien que de nombreux secteurs, comme la santé, la construction ou l'agriculture, manquent de travailleurs. Sans les immigrés, beaucoup d'entreprises ne pourraient pas fonctionner.",
"Ensuite, ils enrichissent la culture du pays d'accueil. Leur cuisine, leur musique, leurs langues et leurs traditions rendent les villes plus vivantes et plus ouvertes. Montréal et Toronto, par exemple, doivent une grande partie de leur dynamisme à leur diversité.",
"Certes, une immigration mal préparée peut créer des difficultés, comme la pression sur le logement ou les services publics. Il est vrai aussi que l'intégration demande des efforts de part et d'autre. Il n'en reste pas moins que ces défis peuvent être relevés par de bonnes politiques.",
"En définitive, les immigrés sont une richesse pour un pays, à condition qu'on leur donne les moyens de s'intégrer et de mettre leurs compétences au service de tous."],
["un immigré | immigrant","une contribution | contribution","la main-d'œuvre | labour force","vieillir | to age","un secteur | sector","le pays d'accueil | host country","la diversité | diversity","le dynamisme | dynamism","de part et d'autre | on both sides","relever un défi | to meet a challenge"],
["Les immigrés comblent des pénuries de main-d'œuvre.","La diversité enrichit la culture.","L'intégration demande des efforts.","Il faut reconnaître leurs compétences.","Les immigrés sont une richesse."],
["Si bien que | …si bien que de nombreux secteurs manquent de travailleurs.","Conditionnel | Sans les immigrés, beaucoup d'entreprises ne pourraient pas fonctionner.","Il n'en reste pas moins que | Il n'en reste pas moins que ces défis peuvent être relevés.","À condition que + subjonctif | …à condition qu'on leur donne les moyens de s'intégrer."])

add(131, [
"On oppose souvent croissance économique et protection de l'environnement. Pourtant, la question de savoir si l'on peut concilier les deux est essentielle pour notre avenir.",
"Pour ma part, je suis convaincu(e) que c'est possible, même si cela demande de profonds changements.",
"D'abord, l'économie verte crée déjà des millions d'emplois : dans les énergies renouvelables, la rénovation des bâtiments, le recyclage ou les transports en commun. Au Québec, l'hydroélectricité permet de produire une énergie propre tout en soutenant l'économie.",
"Ensuite, protéger l'environnement est aussi un calcul économique. Les catastrophes climatiques, comme les incendies de forêt ou les inondations, coûtent des milliards. En investissant aujourd'hui dans la transition écologique, on évite des dépenses bien plus lourdes demain.",
"Certes, certaines industries, comme le pétrole, perdront des emplois, et la transition coûte cher à court terme. Il est vrai aussi que les pays pauvres ont besoin de se développer rapidement. C'est pourquoi il faudrait que les pays riches les aident à adopter des technologies propres.",
"En somme, économie et environnement ne sont pas forcément ennemis : l'enjeu est de construire une croissance durable, qui profite à tous sans détruire la planète."],
["la croissance économique | economic growth","concilier | to reconcile","l'économie verte | green economy","les énergies renouvelables | renewables","l'hydroélectricité | hydroelectricity","la transition écologique | green transition","un incendie de forêt | wildfire","une inondation | flood","à court terme | in the short term","durable | sustainable"],
["L'économie verte crée des emplois.","Les catastrophes climatiques coûtent cher.","La transition demande des investissements.","Les pays riches doivent aider les autres.","Une croissance durable est possible."],
["Tout en + participe | …produire une énergie propre tout en soutenant l'économie.","Gérondif | En investissant aujourd'hui, on évite des dépenses demain.","Futur | Certaines industries perdront des emplois.","Il faudrait que + subjonctif | Il faudrait que les pays riches les aident."])

add(132, [
"On entend souvent dire qu'apprendre une langue étrangère est très difficile. En tant que personne qui apprend le français, je me suis souvent posé la question.",
"Pour ma part, je suis plutôt d'accord : c'est un apprentissage exigeant, mais pas impossible, à condition d'avoir de la méthode et de la motivation.",
"D'abord, une langue demande beaucoup de temps. Il faut apprendre des milliers de mots, une grammaire parfois compliquée — les accords du participe passé en français, par exemple — et une prononciation nouvelle. Cela ne se fait pas en quelques mois.",
"Ensuite, ce qui rend l'apprentissage difficile, c'est la peur de se tromper. Beaucoup d'adultes n'osent pas parler, si bien qu'ils progressent lentement à l'oral, même s'ils comprennent bien.",
"Certes, certaines conditions facilitent les choses : vivre dans le pays, avoir des amis qui parlent la langue ou commencer jeune. Les applications et les séries permettent aussi d'apprendre en s'amusant. Bien que ce soit difficile, des millions de personnes y arrivent chaque année.",
"En définitive, apprendre une langue est difficile, mais la difficulté fait partie du plaisir : chaque conversation réussie est une petite victoire."],
["une langue étrangère | foreign language","un apprentissage | learning process","exigeant(e) | demanding","la prononciation | pronunciation","l'accord du participe passé | past participle agreement","oser | to dare","se tromper | to make mistakes","à l'oral | in speaking","s'amuser | to have fun","une victoire | victory"],
["Apprendre une langue prend du temps.","Il faut oser parler.","Les erreurs font partie de l'apprentissage.","Vivre dans le pays aide beaucoup.","Chaque progrès est une victoire."],
["À condition de + infinitif | …à condition d'avoir de la méthode.","Mise en relief | Ce qui rend l'apprentissage difficile, c'est la peur de se tromper.","Si bien que | …si bien qu'ils progressent lentement à l'oral.","Bien que + subjonctif | Bien que ce soit difficile, des millions de personnes y arrivent."])

add(133, [
"Chaque année, des millions de personnes quittent leur pays pour s'installer ailleurs. La question de leurs motivations est essentielle pour comprendre ce phénomène.",
"Selon moi, les principales motivations sont économiques, familiales et liées à la sécurité.",
"D'abord, beaucoup de personnes émigrent pour trouver un meilleur emploi et un meilleur salaire. Dans certains pays, même les diplômés ne trouvent pas de travail, alors qu'au Canada, de nombreux secteurs recrutent. C'est souvent la raison principale des immigrants économiques.",
"Ensuite, la famille joue un rôle important. Certains partent pour rejoindre un conjoint ou des enfants déjà installés à l'étranger. D'autres veulent offrir à leurs enfants une meilleure éducation et un avenir plus stable. C'est d'ailleurs ce qui m'a poussé(e) à venir ici.",
"Certes, il existe aussi des départs forcés : la guerre, les persécutions ou les catastrophes naturelles obligent des familles à fuir. Pour elles, il ne s'agit pas d'un choix mais d'une question de survie.",
"En somme, les motivations sont variées, mais elles ont toutes un point commun : l'espoir d'une vie meilleure, pour soi et pour ses proches."],
["une motivation | motivation","émigrer | to emigrate","un immigrant économique | economic immigrant","recruter | to hire","rejoindre | to join","un conjoint | spouse","un avenir stable | stable future","un départ forcé | forced departure","la survie | survival","l'espoir | hope"],
["Beaucoup partent pour trouver du travail.","La famille est une grande motivation.","Certains fuient la guerre.","Tous espèrent une vie meilleure.","Offrir un avenir à ses enfants compte beaucoup."],
["Alors que (opposition) | …alors qu'au Canada, de nombreux secteurs recrutent.","Mise en relief | C'est ce qui m'a poussé(e) à venir ici.","Il ne s'agit pas de … mais de | Il ne s'agit pas d'un choix mais d'une question de survie.","Pronoms toniques | …pour soi et pour ses proches."])

add(134, [
"La question de savoir si les parents doivent éduquer leurs filles et leurs garçons de la même manière fait débat, surtout à une époque où l'égalité entre les sexes progresse.",
"Pour ma part, je suis convaincu(e) qu'il faut leur offrir les mêmes chances et les mêmes valeurs, même si chaque enfant est unique.",
"D'abord, une éducation différente renforce les stéréotypes. Si l'on demande aux filles d'aider à la maison et qu'on laisse les garçons jouer dehors, on leur apprend dès l'enfance que les rôles sont différents. Ces habitudes influencent ensuite leurs choix d'études et de métier.",
"Ensuite, éduquer de la même manière permet à chacun de développer tous ses talents. Une fille peut aimer les mathématiques et le football, un garçon peut aimer la danse et la cuisine. En leur offrant les mêmes jouets et les mêmes activités, on leur laisse la liberté de choisir.",
"Certes, chaque enfant a sa personnalité, et il est normal d'adapter l'éducation au caractère de chacun. Il ne s'agit pas de nier les différences, mais de ne pas les imposer selon le sexe.",
"En définitive, il faudrait que les parents éduquent leurs enfants selon leur personnalité, et non selon leur sexe, pour construire une société plus juste."],
["éduquer | to raise","l'égalité entre les sexes | gender equality","un stéréotype | stereotype","les tâches ménagères | household chores","un rôle | role","un talent | talent","un jouet | toy","la personnalité | personality","nier | to deny","imposer | to impose"],
["Filles et garçons doivent avoir les mêmes chances.","Les stéréotypes commencent dans l'enfance.","Chaque enfant est unique.","Les tâches ménagères doivent être partagées.","L'éducation construit la société de demain."],
["Si + présent | Si l'on demande aux filles d'aider, on leur apprend que les rôles sont différents.","Gérondif | En leur offrant les mêmes activités, on leur laisse le choix.","Il ne s'agit pas de … mais de | Il ne s'agit pas de nier les différences, mais de ne pas les imposer.","Il faudrait que + subjonctif | Il faudrait que les parents éduquent selon la personnalité."])

add(135, [
"La question du développement des énergies renouvelables est l'un des grands enjeux de notre époque, alors que le réchauffement climatique s'accélère.",
"Pour ma part, je suis convaincu(e) qu'il est indispensable de les développer, et le plus rapidement possible.",
"D'abord, les énergies fossiles, comme le pétrole, le charbon ou le gaz, sont les principales responsables des émissions de gaz à effet de serre. En les remplaçant par le solaire, l'éolien ou l'hydroélectricité, on peut réduire fortement la pollution.",
"Ensuite, les énergies renouvelables rendent un pays plus indépendant. Un État qui produit sa propre énergie dépend moins des importations et des crises internationales, si bien que les prix sont plus stables pour les consommateurs.",
"Certes, ces énergies ont aussi des limites : le soleil et le vent ne sont pas toujours disponibles, et les barrages ou les éoliennes peuvent transformer des paysages. Il est vrai également que la transition coûte cher. Néanmoins, bien que ces défis soient réels, les technologies progressent très vite et les coûts baissent chaque année.",
"En somme, développer les énergies renouvelables n'est plus un choix, mais une nécessité, et il faudrait que les gouvernements accélèrent cette transition."],
["les énergies renouvelables | renewable energy","les énergies fossiles | fossil fuels","le charbon | coal","les gaz à effet de serre | greenhouse gases","le solaire | solar power","l'éolien | wind power","une éolienne | wind turbine","un barrage | dam","indépendant(e) | independent","une nécessité | necessity"],
["Les énergies fossiles polluent.","Le solaire et l'éolien sont de plus en plus abordables.","Produire son énergie rend plus indépendant.","La transition a un coût.","Il faut accélérer le changement."],
["Gérondif | En les remplaçant par le solaire, on réduit la pollution.","Si bien que | …si bien que les prix sont plus stables.","Bien que + subjonctif | Bien que ces défis soient réels, les technologies progressent.","Ne plus … mais | Ce n'est plus un choix, mais une nécessité."])

add(136, [
"On entend parfois dire que seules les associations et les ONG peuvent vraiment aider les plus pauvres. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je ne pense pas qu'elles soient les seules, même si leur rôle est essentiel.",
"D'abord, il est vrai que les associations agissent au plus près du terrain. Les banques alimentaires, les refuges ou les organismes d'aide aux sans-abri connaissent bien les besoins des personnes et réagissent rapidement, souvent plus vite que l'administration.",
"Ensuite, l'État a des moyens bien plus importants. Les allocations, le logement social, l'assurance maladie ou l'éducation gratuite permettent de sortir des millions de personnes de la pauvreté. Aucune association, aussi généreuse soit-elle, ne peut remplacer ces politiques.",
"Certes, les entreprises et les citoyens ont aussi un rôle à jouer : en créant des emplois, en payant des salaires justes ou en donnant de leur temps. C'est pourquoi la lutte contre la pauvreté doit être collective.",
"En définitive, les associations sont indispensables, mais il faudrait que l'État, les entreprises et les citoyens travaillent ensemble pour s'attaquer aux causes de la pauvreté, et pas seulement à ses conséquences."],
["une ONG | NGO","les plus pauvres | the poorest","sur le terrain | on the ground","un refuge | shelter","un sans-abri | homeless person","une allocation | benefit","le logement social | social housing","la pauvreté | poverty","collectif / collective | collective","s'attaquer à | to tackle"],
["Les associations connaissent le terrain.","L'État a plus de moyens.","Tout le monde a un rôle à jouer.","Il faut agir sur les causes.","La lutte contre la pauvreté est collective."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'elles soient les seules.","Aussi + adjectif + subjonctif (inversion) | Aucune association, aussi généreuse soit-elle, ne peut remplacer ces politiques.","Gérondif | En créant des emplois, les entreprises aident.","Il faudrait que + subjonctif | Il faudrait que l'État, les entreprises et les citoyens travaillent ensemble."])

add(137, [
"On dit souvent que la langue est la clé de l'intégration. La question est de savoir si elle suffit, surtout pour ceux qui s'installent au Québec ou ailleurs au Canada.",
"Pour ma part, je pense que parler la langue est indispensable, mais que ce n'est pas suffisant pour bien s'intégrer.",
"D'abord, sans la langue, il est presque impossible de trouver un emploi qualifié, de comprendre son médecin ou d'aider ses enfants à l'école. C'est pourquoi j'apprends le français : je veux pouvoir participer pleinement à la vie de la société.",
"Ensuite, l'intégration demande aussi de comprendre la culture. On peut parler un français parfait et ne pas connaître les habitudes, l'humour ou les valeurs du pays. Ce qui fait vraiment la différence, ce sont les relations : avoir des amis, des voisins ou des collègues avec qui partager son quotidien.",
"Certes, certaines personnes s'intègrent très bien malgré un niveau de langue moyen, grâce à leur ouverture d'esprit et à leur réseau. Il n'en reste pas moins que la langue facilite tout.",
"En somme, la langue est la porte d'entrée de l'intégration, mais pour vraiment se sentir chez soi, il faut aussi un emploi, des liens sociaux et une compréhension de la culture."],
["l'intégration | integration","s'intégrer | to integrate","le pays d'accueil | host country","un emploi qualifié | skilled job","participer pleinement | to fully take part","les valeurs | values","l'humour | humour","les liens sociaux | social ties","l'ouverture d'esprit | open-mindedness","se sentir chez soi | to feel at home"],
["La langue est la clé de l'intégration.","Comprendre la culture est aussi important.","Les relations font la différence.","Un emploi aide à s'intégrer.","Il faut du temps pour se sentir chez soi."],
["Mise en relief | Ce qui fait vraiment la différence, ce sont les relations.","Pronom relatif « avec qui » | …des collègues avec qui partager son quotidien.","Malgré + nom | …malgré un niveau de langue moyen.","Pour + infinitif | Pour vraiment se sentir chez soi, il faut aussi un emploi."])

add(138, [
"On entend souvent dire qu'il faut faire de longues études pour bien gagner sa vie. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense que les études aident à gagner plus, en moyenne, mais qu'elles ne sont ni nécessaires ni suffisantes pour devenir riche.",
"D'abord, les statistiques montrent qu'en général, les diplômés universitaires ont des salaires plus élevés et sont moins touchés par le chômage. Certains métiers très bien payés, comme médecin ou ingénieur, exigent de longues études.",
"Ensuite, de nombreuses personnes gagnent très bien leur vie sans diplôme universitaire. Les électriciens, les plombiers ou les techniciens spécialisés sont très demandés au Canada, si bien que leurs revenus dépassent parfois ceux de nombreux diplômés. Et certains entrepreneurs célèbres n'ont même pas fini leurs études.",
"Certes, les longues études coûtent cher, et beaucoup d'étudiants commencent leur vie active avec des dettes. Il est vrai aussi que l'argent n'est pas le seul critère : un métier passionnant compte autant qu'un gros salaire.",
"En définitive, il n'est pas indispensable de faire de longues études pour bien gagner sa vie ; ce qui compte, c'est de choisir un domaine où l'on a des compétences recherchées et de continuer à se former."],
["gagner sa vie | to earn a living","un diplômé | graduate","le chômage | unemployment","un métier manuel | trade","très demandé(e) | in high demand","les revenus | income","un entrepreneur | entrepreneur","une dette | debt","un critère | criterion","se former | to keep learning"],
["Les études aident, mais ne garantissent rien.","Les métiers manuels sont bien payés.","L'argent n'est pas tout.","Les études coûtent cher.","Il faut continuer à se former."],
["Ni … ni | Elles ne sont ni nécessaires ni suffisantes.","Si bien que | …si bien que leurs revenus dépassent parfois ceux de nombreux diplômés.","Pronom démonstratif « ceux de » | …ceux de nombreux diplômés.","Mise en relief | Ce qui compte, c'est de choisir un domaine recherché."])

add(139, [
"La question de savoir si l'on peut être ami avec quelqu'un dont les convictions sont opposées aux nôtres est importante, surtout à une époque où les débats politiques divisent tant de familles.",
"Pour ma part, je suis convaincu(e) que c'est possible, et même enrichissant, à condition qu'il y ait du respect de part et d'autre.",
"D'abord, une amitié ne repose pas seulement sur les opinions. On peut partager des souvenirs, des passions ou un humour commun avec quelqu'un qui vote différemment. J'ai un ami très croyant alors que je ne le suis pas, et cela ne nous a jamais empêchés de nous entendre.",
"Ensuite, discuter avec quelqu'un qui pense autrement nous oblige à réfléchir. En écoutant ses arguments, on comprend mieux le monde et on évite de s'enfermer dans ses certitudes.",
"Certes, lorsque les convictions touchent à des valeurs fondamentales, comme le respect des droits humains, l'amitié peut devenir difficile. Il est vrai aussi que certains sujets provoquent des disputes ; il vaut parfois mieux les éviter.",
"En somme, l'amitié est possible malgré des convictions opposées, pourvu que chacun accepte que l'autre ait le droit de penser différemment."],
["nouer une amitié | to form a friendship","une conviction | belief","opposé(e) | opposite","enrichissant(e) | enriching","de part et d'autre | on both sides","croyant(e) | religious","s'entendre | to get along","une certitude | certainty","les valeurs fondamentales | core values","une dispute | argument"],
["On peut être ami malgré les différences.","Le respect est indispensable.","Discuter fait réfléchir.","Certains sujets sont sensibles.","Chacun a le droit de penser différemment."],
["Pronom relatif « dont » | …quelqu'un dont les convictions sont opposées aux nôtres.","À condition que + subjonctif | …à condition qu'il y ait du respect.","Gérondif | En écoutant ses arguments, on comprend mieux le monde.","Pourvu que + subjonctif | …pourvu que chacun accepte que l'autre ait le droit de penser différemment."])

add(140, [
"Les enfants grandissent aujourd'hui entourés d'écrans. La question de savoir s'il faut leur apprendre très tôt à utiliser Internet et les réseaux sociaux est donc essentielle.",
"Pour ma part, je pense qu'il faut les initier tôt aux nouvelles technologies, mais de façon progressive et encadrée.",
"D'abord, le numérique fait partie du monde dans lequel ils vivront. Savoir faire une recherche, utiliser un traitement de texte ou programmer sont des compétences indispensables pour leurs études et leur futur métier. Plus ils commencent tôt, plus ils seront à l'aise.",
"Ensuite, les enfants utilisent déjà ces outils, souvent sans que personne ne leur explique les dangers. Il vaut donc mieux leur apprendre tôt à protéger leurs données, à reconnaître une fausse information ou à réagir en cas de cyberharcèlement.",
"Certes, les réseaux sociaux ne sont pas adaptés aux jeunes enfants, et un usage excessif des écrans nuit au sommeil, à la concentration et aux relations. C'est pourquoi l'apprentissage doit être adapté à l'âge : d'abord des outils éducatifs, puis Internet, et les réseaux sociaux seulement à l'adolescence.",
"En définitive, il faudrait que l'école et les parents apprennent aux enfants à utiliser la technologie de façon critique, plutôt que de les laisser la découvrir seuls."],
["les nouvelles technologies | new technologies","initier à | to introduce to","le numérique | digital technology","un traitement de texte | word processor","programmer | to code","les données personnelles | personal data","le cyberharcèlement | cyberbullying","nuire à | to harm","progressif / progressive | gradual","encadré(e) | supervised"],
["Le numérique fait partie de leur avenir.","Il faut leur apprendre les dangers.","Les réseaux sociaux ne sont pas pour les jeunes enfants.","Trop d'écrans nuit au sommeil.","L'apprentissage doit être adapté à l'âge."],
["Plus … plus + futur | Plus ils commencent tôt, plus ils seront à l'aise.","Sans que + subjonctif | …sans que personne ne leur explique les dangers.","Il vaut mieux | Il vaut mieux leur apprendre tôt à protéger leurs données.","Il faudrait que + subjonctif | Il faudrait que l'école et les parents apprennent aux enfants."])

add(141, [
"On passe une grande partie de sa vie au travail. La question de savoir si le plus important est d'y être heureux mérite donc réflexion.",
"Pour ma part, je pense que le bonheur au travail est très important, mais que ce n'est pas le plus important dans la vie.",
"D'abord, il est vrai qu'un travail qui nous déplaît peut gâcher toute notre vie. Le stress, l'ennui ou un mauvais chef ont des conséquences sur notre santé, notre humeur et même nos relations familiales. Être heureux au travail permet donc d'être plus serein en général.",
"Ensuite, un métier qui a du sens nous donne de la motivation et de la fierté. Quand on aime ce qu'on fait, on est plus efficace et on progresse plus vite.",
"Certes, pour beaucoup de gens, le travail est surtout un moyen de gagner sa vie. Ce qui compte le plus pour eux, c'est la famille, la santé, les amis ou les loisirs. D'ailleurs, quelqu'un qui consacre toute son énergie à son travail risque de négliger ses proches.",
"En somme, être heureux au travail est essentiel, mais le vrai bonheur vient de l'équilibre entre vie professionnelle et vie personnelle."],
["être heureux au travail | to be happy at work","gâcher | to spoil","l'ennui | boredom","un chef | boss","serein(e) | calm","avoir du sens | to be meaningful","la fierté | pride","gagner sa vie | to earn a living","négliger | to neglect","l'équilibre | balance"],
["Un mauvais travail peut gâcher la vie.","Un métier qui a du sens motive.","La famille compte aussi beaucoup.","Il faut trouver un équilibre.","Le travail n'est pas toute la vie."],
["Relatif « qui » | Un métier qui a du sens nous donne de la motivation.","Quand + présent | Quand on aime ce qu'on fait, on est plus efficace.","Mise en relief | Ce qui compte le plus pour eux, c'est la famille.","Infinitif sujet | Être heureux au travail permet d'être plus serein."])

add(142, [
"De nombreux étudiants travaillent pendant leurs études pour payer leurs frais de scolarité, leur loyer ou leur nourriture. La question est de savoir si c'est normal.",
"Pour ma part, je pense que travailler un peu pendant ses études peut être très formateur, mais que ce ne devrait pas être une obligation pour pouvoir étudier.",
"D'abord, un emploi étudiant apporte de l'expérience et de l'autonomie. On apprend à gérer son temps, à respecter des horaires et à travailler en équipe. Au Canada, beaucoup d'employeurs apprécient les candidats qui ont déjà travaillé pendant leurs études.",
"Ensuite, gagner son propre argent responsabilise. Un étudiant qui paie une partie de ses études comprend la valeur de l'argent et évite de trop s'endetter.",
"Certes, lorsque l'étudiant travaille trop d'heures, ses études en souffrent. Il dort moins, a moins de temps pour réviser, si bien que ses résultats baissent. Il est injuste que certains doivent travailler trente heures par semaine alors que d'autres sont aidés par leurs parents.",
"En définitive, un petit emploi est une bonne expérience, mais il faudrait que l'État offre plus de bourses pour que personne ne soit obligé de choisir entre travailler et réussir ses études."],
["financer ses études | to fund one's studies","un emploi étudiant | student job","les frais de scolarité | tuition fees","formateur / formatrice | educational","l'autonomie | independence","responsabiliser | to make responsible","s'endetter | to get into debt","réviser | to study for exams","une bourse | grant / scholarship","injuste | unfair"],
["Un petit boulot apporte de l'expérience.","On apprend à gérer son temps.","Trop travailler nuit aux études.","Tous les étudiants ne sont pas égaux.","L'État devrait offrir plus de bourses."],
["Si bien que | …si bien que ses résultats baissent.","Il est injuste que + subjonctif | Il est injuste que certains doivent travailler trente heures.","Alors que (opposition) | …alors que d'autres sont aidés par leurs parents.","Pour que + subjonctif | …pour que personne ne soit obligé de choisir."])

# ---- Batch 8 (6 Dec 2026): questions 143–156 ----
add(143, [
"On entend souvent dire que les jeunes apprennent les langues plus facilement que les adultes. Comme j'apprends moi-même le français à l'âge adulte, cette question m'intéresse beaucoup.",
"Pour ma part, je suis plutôt d'accord : les jeunes ont de vrais avantages, même si l'apprentissage reste un effort à tout âge.",
"D'abord, les enfants imitent naturellement les sons, si bien qu'ils acquièrent souvent un accent presque parfait. Ils ont aussi moins peur de se tromper : ils parlent, font des erreurs et recommencent sans se sentir ridicules.",
"Ensuite, les jeunes vivent souvent dans un environnement favorable. À l'école, ils entendent la langue tous les jours, jouent avec d'autres enfants et ont plus de temps libre pour regarder des séries ou écouter de la musique dans cette langue.",
"Certes, les adultes ont aussi des atouts : ils comprennent mieux la grammaire, savent s'organiser et sont souvent très motivés, par exemple pour trouver un emploi ou réussir un examen comme le TCF. Bien qu'ils apprennent autrement, ils peuvent atteindre un excellent niveau.",
"En somme, les jeunes apprennent souvent plus facilement, surtout pour la prononciation, mais il n'est jamais trop tard pour apprendre une langue."],
["apprendre une langue | to learn a language","imiter | to imitate","acquérir | to acquire","un accent | accent","se tromper | to make mistakes","ridicule | silly","un environnement favorable | supportive environment","la grammaire | grammar","atteindre un niveau | to reach a level","il n'est jamais trop tard | it's never too late"],
["Les enfants imitent facilement les sons.","Les adultes comprennent mieux la grammaire.","La motivation compte beaucoup.","Il ne faut pas avoir peur des erreurs.","On peut apprendre à tout âge."],
["Si bien que | …si bien qu'ils acquièrent un accent presque parfait.","Sans + infinitif | …sans se sentir ridicules.","Bien que + subjonctif | Bien qu'ils apprennent autrement, ils peuvent atteindre un excellent niveau.","Il n'est jamais trop tard pour | Il n'est jamais trop tard pour apprendre une langue."])

add(144, [
"On entend souvent dire que la vie en ville est plus stressante qu'à la campagne. Pourtant, la réalité est plus nuancée.",
"Pour ma part, je pense que la ville crée plus de stress au quotidien, même si la campagne a aussi ses sources d'inquiétude.",
"D'abord, la ville impose un rythme rapide. Les embouteillages, le bruit, la foule dans les transports et le manque d'espaces verts fatiguent beaucoup. Quand je prends le métro à l'heure de pointe, j'arrive souvent au travail déjà épuisé(e).",
"Ensuite, la vie en ville coûte plus cher, notamment le logement, si bien que beaucoup de familles vivent sous pression financière. À la campagne, on profite souvent de plus d'espace et d'un environnement plus calme.",
"Certes, la campagne peut aussi être stressante : l'isolement, les longues distances pour aller travailler ou voir un médecin, et le manque de services. Il est vrai également que certaines personnes s'ennuient loin de l'animation des villes.",
"En définitive, la ville est souvent plus stressante, mais tout dépend de la personnalité de chacun et de la façon dont on organise sa vie."],
["stressant(e) | stressful","un rythme | pace","un embouteillage | traffic jam","l'heure de pointe | rush hour","la foule | crowd","un espace vert | green space","épuisé(e) | exhausted","l'isolement | isolation","s'ennuyer | to be bored","l'animation | buzz"],
["La ville va trop vite.","Le bruit fatigue.","La campagne offre plus de calme.","L'isolement peut aussi être stressant.","Tout dépend de la personnalité."],
["Quand + présent | Quand je prends le métro à l'heure de pointe, j'arrive épuisé(e).","Si bien que | …si bien que beaucoup de familles vivent sous pression.","Il est vrai également que | Il est vrai également que certaines personnes s'ennuient.","Pronom relatif « dont » | …la façon dont on organise sa vie."])

add(145, [
"Beaucoup de personnes disent qu'elles ne s'intéressent pas à la politique et ne suivent pas l'actualité. Ce choix fait débat, surtout à une époque où la confiance envers les politiciens diminue.",
"Pour ma part, je comprends ce désintérêt, mais je pense qu'il est risqué de se détourner complètement de la politique.",
"D'abord, je comprends que certains en aient assez. Les débats sont souvent agressifs, les promesses ne sont pas toujours tenues, et l'actualité politique peut être décourageante. Certaines personnes préfèrent donc se concentrer sur leur vie quotidienne.",
"Cependant, la politique a un impact direct sur notre vie : le prix du logement, les impôts, l'école de nos enfants ou l'immigration. Ce qui m'inquiète, c'est que si les citoyens ne s'informent plus, les décisions seront prises sans eux.",
"Certes, on peut s'engager autrement, par exemple dans une association ou dans son quartier. Il n'en reste pas moins que voter et comprendre les grands enjeux restent essentiels en démocratie.",
"En somme, on n'est pas obligé de suivre la politique tous les jours, mais il faudrait que chacun s'informe suffisamment pour faire des choix éclairés."],
["la politique | politics","l'actualité | news","le désintérêt | lack of interest","se détourner de | to turn away from","une promesse | promise","décourageant(e) | discouraging","les impôts | taxes","s'informer | to keep informed","voter | to vote","un choix éclairé | informed choice"],
["La politique nous concerne tous.","Les débats sont parfois décourageants.","Voter est un droit et un devoir.","On peut s'engager autrement.","Il faut s'informer pour bien choisir."],
["Comprendre que + subjonctif | Je comprends que certains en aient assez.","Mise en relief | Ce qui m'inquiète, c'est que les décisions seront prises sans eux.","Si + présent → futur | Si les citoyens ne s'informent plus, les décisions seront prises sans eux.","Il faudrait que + subjonctif | Il faudrait que chacun s'informe suffisamment."])

add(146, [
"La question de savoir si la famille est ce qu'il y a de plus important dans la vie touche chacun d'entre nous, surtout quand on vit loin des siens, comme beaucoup d'immigrants.",
"Pour ma part, je pense que la famille est l'une des choses les plus importantes, mais pas forcément la seule.",
"D'abord, la famille nous apporte un amour et un soutien inconditionnels. Quand on traverse une période difficile — une maladie, la perte d'un emploi — ce sont souvent nos proches qui nous aident. Depuis que je vis au Canada, je mesure à quel point ma famille me manque.",
"Ensuite, la famille transmet des valeurs, une langue et des traditions. C'est elle qui nous construit pendant l'enfance et qui nous donne nos racines.",
"Certes, toutes les familles ne sont pas harmonieuses : certaines personnes ont grandi dans des familles difficiles et trouvent ailleurs leur équilibre. Pour elles, les amis, la passion ou le travail peuvent compter davantage. On parle d'ailleurs de « famille choisie ».",
"En définitive, la famille est essentielle pour la plupart d'entre nous, mais ce qui compte vraiment, ce sont les relations sincères, qu'elles soient familiales ou amicales."],
["la famille | family","les siens / les proches | one's loved ones","un soutien | support","inconditionnel(le) | unconditional","manquer à | to be missed by","transmettre | to pass on","les racines | roots","harmonieux / harmonieuse | harmonious","la famille choisie | chosen family","sincère | sincere"],
["La famille nous soutient dans les moments difficiles.","Elle transmet des valeurs.","Toutes les familles ne sont pas harmonieuses.","Les amis peuvent devenir une famille.","Les relations sincères comptent le plus."],
["Mise en relief | Ce sont souvent nos proches qui nous aident.","Depuis que + indicatif | Depuis que je vis au Canada, ma famille me manque.","À quel point | Je mesure à quel point ma famille me manque.","Qu'elles soient … ou … (subjonctif) | …qu'elles soient familiales ou amicales."])

add(147, [
"Pour rester en bonne santé, on entend souvent dire qu'il suffit de bien manger. Pourtant, la santé dépend de nombreux facteurs.",
"Pour ma part, je pense qu'une alimentation équilibrée est très importante, mais qu'elle n'est pas le seul élément essentiel.",
"D'abord, ce que nous mangeons influence directement notre énergie et notre santé à long terme. Une alimentation variée, avec des fruits, des légumes et des produits peu transformés, aide à prévenir de nombreuses maladies.",
"Ensuite, d'autres habitudes sont tout aussi importantes. L'activité physique renforce le cœur et le moral, le sommeil permet au corps de récupérer, et la gestion du stress joue un grand rôle. Quelqu'un qui mange sainement mais qui dort mal et ne bouge jamais ne sera pas forcément en forme.",
"Certes, il est plus facile de changer son alimentation que d'autres choses, comme son travail ou son environnement. Il est vrai aussi que la génétique et l'accès aux soins comptent énormément, si bien que la santé n'est pas uniquement une question de volonté.",
"En somme, bien manger est un pilier de la santé, mais il faut l'associer à l'exercice, au repos et à un bon équilibre de vie."],
["une alimentation équilibrée | balanced diet","un produit transformé | processed food","prévenir | to prevent","l'activité physique | physical activity","le moral | mood","le sommeil | sleep","récupérer | to recover","la gestion du stress | stress management","la génétique | genetics","un pilier | pillar"],
["Bien manger est important, mais pas suffisant.","Le sommeil est essentiel.","Il faut bouger régulièrement.","Le stress a un impact sur la santé.","La santé dépend de plusieurs facteurs."],
["Relatif « ce que » | Ce que nous mangeons influence notre énergie.","Futur | Quelqu'un qui dort mal ne sera pas forcément en forme.","Si bien que | …si bien que la santé n'est pas uniquement une question de volonté.","Tout aussi + adjectif | D'autres habitudes sont tout aussi importantes."])

add(148, [
"Le tourisme est une source importante de revenus pour de nombreux pays. La question de savoir s'il faudrait le développer davantage au Canada, où je vis maintenant, mérite réflexion.",
"Pour ma part, je pense qu'il faudrait le développer, mais de façon responsable et en dehors des lieux déjà très fréquentés.",
"D'abord, le Canada a un potentiel énorme : des paysages spectaculaires, des villes accueillantes et une culture riche, notamment autochtone et francophone. Pourtant, beaucoup de touristes ne connaissent que Niagara, Montréal ou Vancouver.",
"Ensuite, le tourisme pourrait dynamiser les régions éloignées. En faisant connaître la Gaspésie, le Yukon ou les Maritimes, on créerait des emplois là où les jeunes partent faute de travail.",
"Certes, le tourisme de masse peut abîmer la nature et faire augmenter les prix du logement, comme on le voit dans certaines villes. Il est vrai aussi que certaines communautés autochtones souhaitent garder le contrôle de leurs territoires. Bien que ces risques soient réels, ils peuvent être limités par un tourisme durable.",
"En définitive, développer le tourisme serait une bonne chose pour le pays, à condition de respecter l'environnement et les populations locales."],
["le tourisme | tourism","un potentiel | potential","un paysage | landscape","la culture autochtone | Indigenous culture","dynamiser | to boost","une région éloignée | remote region","faute de | for lack of","le tourisme de masse | mass tourism","un territoire | territory","durable | sustainable"],
["Le Canada a un grand potentiel touristique.","Le tourisme crée des emplois en région.","Il faut protéger la nature.","Le tourisme durable est la solution.","Il faut respecter les communautés locales."],
["Conditionnel | Le tourisme pourrait dynamiser les régions éloignées.","Gérondif + conditionnel | En faisant connaître la Gaspésie, on créerait des emplois.","Bien que + subjonctif | Bien que ces risques soient réels, ils peuvent être limités.","À condition de + infinitif | …à condition de respecter l'environnement."])

add(149, [
"La question de savoir s'il est plus simple de s'expatrier en famille ou seul(e) se pose à beaucoup de futurs immigrants, et je me la suis moi-même posée.",
"Pour ma part, je pense que partir en famille est plus rassurant sur le plan affectif, mais plus compliqué sur le plan pratique.",
"D'abord, partir en famille permet de ne pas affronter seul(e) les difficultés. Quand on se sent perdu(e) ou qu'on a le mal du pays, on peut compter sur son conjoint et ses enfants. Les enfants, en allant à l'école, aident aussi à créer des liens avec d'autres familles.",
"Ensuite, l'organisation est beaucoup plus lourde. Il faut trouver un logement plus grand, inscrire les enfants à l'école, et parfois que les deux parents trouvent un emploi. Le budget nécessaire est donc bien plus élevé.",
"Certes, partir seul(e) donne plus de liberté : on peut changer de ville, accepter un emploi n'importe où ou partager un appartement. Il n'en reste pas moins que la solitude peut devenir très pesante les premiers mois.",
"En somme, aucune option n'est vraiment plus simple : partir en famille apporte du soutien, partir seul(e) apporte de la flexibilité. L'essentiel est de bien se préparer."],
["s'expatrier | to move abroad","sur le plan affectif | emotionally","sur le plan pratique | practically","affronter | to face","le mal du pays | homesickness","un conjoint | spouse","créer des liens | to build ties","lourd(e) | heavy / demanding","la flexibilité | flexibility","pesant(e) | burdensome"],
["Partir en famille rassure.","L'organisation est plus complexe en famille.","Partir seul donne plus de liberté.","La solitude peut être difficile.","Il faut bien se préparer."],
["Gérondif | Les enfants, en allant à l'école, aident à créer des liens.","Il faut que + subjonctif | Il faut parfois que les deux parents trouvent un emploi.","Il n'en reste pas moins que | Il n'en reste pas moins que la solitude peut devenir pesante.","Aucun(e) … ne | Aucune option n'est vraiment plus simple."])

add(150, [
"Les réseaux sociaux nous permettent aujourd'hui de nous faire des amis partout dans le monde. La question est de savoir si ces amitiés sont aussi solides que les liens familiaux.",
"Pour ma part, je ne pense pas qu'elles le soient en général, même si certaines amitiés en ligne deviennent très profondes.",
"D'abord, les relations familiales reposent sur une histoire commune et un engagement durable. Une famille se soutient dans les moments difficiles, souvent sans conditions. Il est rare qu'un ami rencontré en ligne soit prêt à traverser le pays pour nous aider.",
"Ensuite, les amitiés virtuelles restent souvent superficielles. On partage des passions ou des opinions, mais on ne se voit pas, on ne connaît pas vraiment le quotidien de l'autre, et il est facile de disparaître du jour au lendemain.",
"Certes, certaines amitiés nées sur Internet deviennent très solides, surtout quand elles se transforment en rencontres réelles. Il est vrai aussi que toutes les familles ne sont pas unies. Pour une personne isolée ou immigrée, un ami en ligne peut être un soutien précieux.",
"En définitive, les amitiés sur Internet peuvent être sincères, mais elles ont rarement la solidité des liens familiaux, à moins qu'elles ne deviennent aussi des amitiés dans la vraie vie."],
["une amitié en ligne | online friendship","un lien familial | family bond","une histoire commune | shared history","un engagement | commitment","se soutenir | to support each other","virtuel(le) | virtual","superficiel(le) | superficial","disparaître | to disappear","uni(e) | close-knit","solide | strong"],
["Les liens familiaux reposent sur l'histoire.","Les amitiés en ligne sont souvent fragiles.","Certaines amitiés virtuelles deviennent réelles.","Toutes les familles ne sont pas unies.","Un ami en ligne peut aider une personne isolée."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'elles le soient en général.","Il est rare que + subjonctif | Il est rare qu'un ami rencontré en ligne soit prêt à nous aider.","Quand + présent | …surtout quand elles se transforment en rencontres réelles.","À moins que + subjonctif | …à moins qu'elles ne deviennent des amitiés réelles."])

add(151, [
"Certains parents récompensent les bonnes notes de leurs enfants avec de l'argent. Cette pratique fait débat, surtout à une époque où la réussite scolaire est très valorisée.",
"Pour ma part, je ne pense pas que ce soit une bonne idée, même si je comprends l'intention des parents.",
"D'abord, payer un enfant pour ses résultats risque de changer sa motivation. Il travaille pour l'argent, et non pour le plaisir d'apprendre. Le jour où la récompense disparaît, il risque de ne plus faire d'efforts.",
"Ensuite, cette pratique peut créer de l'injustice et de la pression. Un enfant qui fait de son mieux mais qui a des difficultés ne recevra rien, si bien qu'il se sentira puni. Ce qui devrait compter, c'est l'effort, pas seulement la note.",
"Certes, une petite récompense peut parfois encourager un enfant découragé, et elle lui apprend aussi à gérer de l'argent. Il est vrai que certains enfants ont besoin d'un objectif concret. Toutefois, d'autres récompenses existent : une sortie, du temps ensemble ou des félicitations sincères.",
"En somme, il vaudrait mieux que les parents valorisent les efforts et la curiosité de leurs enfants plutôt que de transformer l'école en travail rémunéré."],
["récompenser | to reward","une note | grade","les résultats scolaires | school results","la motivation | motivation","le plaisir d'apprendre | love of learning","une récompense | reward","l'injustice | unfairness","l'effort | effort","découragé(e) | discouraged","rémunéré(e) | paid"],
["L'argent change la motivation.","L'effort compte plus que la note.","Il existe d'autres récompenses.","Il faut encourager la curiosité.","Les félicitations sincères motivent aussi."],
["Je ne pense pas que + subjonctif | Je ne pense pas que ce soit une bonne idée.","Futur + si bien que | …ne recevra rien, si bien qu'il se sentira puni.","Mise en relief | Ce qui devrait compter, c'est l'effort.","Il vaudrait mieux que + subjonctif | Il vaudrait mieux que les parents valorisent les efforts."])

add(152, [
"On dit souvent que les livres font voyager. Mais peut-on vraiment connaître un pays seulement en lisant ? La question est intéressante, surtout pour quelqu'un qui, comme moi, a découvert le Canada d'abord à travers des livres.",
"Pour ma part, je pense que les livres permettent de bien comprendre un pays, mais qu'ils ne remplacent pas l'expérience réelle.",
"D'abord, les livres offrent une connaissance profonde. Les romans nous font entrer dans la vie quotidienne des habitants, et les livres d'histoire expliquent les événements qui ont façonné le pays. Avant de venir, j'avais lu des romans québécois qui m'ont beaucoup appris sur la culture d'ici.",
"Ensuite, les livres permettent de découvrir des pays où l'on ne pourra peut-être jamais aller, par manque d'argent ou à cause de la guerre. C'est déjà une façon de s'ouvrir aux autres.",
"Certes, aucun livre ne peut transmettre l'odeur d'un marché, l'accent des gens ou le froid de janvier. Ce n'est qu'en vivant dans un pays qu'on comprend vraiment ses habitudes et ses codes. De plus, un livre reflète toujours le regard d'un seul auteur.",
"En somme, les livres sont une excellente préparation pour connaître un pays, mais il faudrait, si possible, compléter cette lecture par un voyage et des rencontres."],
["connaître un pays | to know a country","à travers | through","un roman | novel","la vie quotidienne | daily life","façonner | to shape","s'ouvrir aux autres | to open up to others","une odeur | smell","les codes | social norms","refléter | to reflect","le regard | point of view"],
["Les livres font voyager.","Ils permettent de comprendre l'histoire d'un pays.","Rien ne remplace l'expérience réelle.","Un livre reflète un seul point de vue.","Lire prépare bien au voyage."],
["Plus-que-parfait | Avant de venir, j'avais lu des romans québécois.","Pronom relatif « où » | …des pays où l'on ne pourra peut-être jamais aller.","Ne … que + gérondif | Ce n'est qu'en vivant dans un pays qu'on comprend vraiment ses habitudes.","Il faudrait + infinitif | Il faudrait compléter cette lecture par un voyage."])

add(153, [
"La question de savoir si une entreprise doit faire du bien-être de ses employés une priorité est de plus en plus discutée, surtout depuis la pandémie et la montée du télétravail.",
"Pour ma part, je suis convaincu(e) que le bien-être des employés est une condition essentielle du bon fonctionnement d'une entreprise.",
"D'abord, des employés heureux sont plus productifs. Quand on se sent respecté, écouté et en bonne santé, on est plus motivé et plus créatif. À l'inverse, le stress et l'épuisement professionnel provoquent des absences et des erreurs.",
"Ensuite, le bien-être permet de garder les bons employés. Dans un marché du travail où les entreprises ont du mal à recruter, celles qui offrent des horaires flexibles, du télétravail ou une bonne ambiance attirent et fidélisent les meilleurs talents.",
"Certes, une entreprise doit aussi être rentable, et elle ne peut pas tout accepter. Il est vrai que certaines mesures, comme une salle de sport ou des fruits gratuits, ne changent rien si la charge de travail est trop lourde. Le bien-être réel passe surtout par une bonne organisation et un management respectueux.",
"En définitive, investir dans le bien-être des employés n'est pas un luxe : c'est un choix intelligent, qui profite à la fois aux salariés et à l'entreprise."],
["le bien-être | well-being","une priorité | priority","productif / productive | productive","l'épuisement professionnel | burnout","une absence | absence","fidéliser | to retain","un talent | talent","rentable | profitable","la charge de travail | workload","le management | management"],
["Des employés heureux sont plus productifs.","Le stress coûte cher aux entreprises.","Les bonnes conditions attirent les talents.","Une entreprise doit aussi être rentable.","Le respect est la base du bien-être."],
["Quand + présent | Quand on se sent respecté, on est plus motivé.","Pronom démonstratif « celles qui » | …celles qui offrent des horaires flexibles attirent les meilleurs talents.","Il est vrai que | Il est vrai que certaines mesures ne changent rien.","À la fois … et | …qui profite à la fois aux salariés et à l'entreprise."])

add(154, [
"La question de savoir s'il faut toujours dire la vérité aux enfants préoccupe beaucoup de parents, surtout face à des sujets difficiles comme la maladie, le divorce ou la mort.",
"Pour ma part, je pense qu'il ne faut pas mentir aux enfants, mais qu'il faut adapter la vérité à leur âge.",
"D'abord, mentir à un enfant risque de détruire sa confiance. S'il découvre plus tard qu'on lui a caché quelque chose d'important, il pourrait ne plus croire ses parents. De plus, les enfants sentent très bien quand quelque chose ne va pas.",
"Ensuite, dire la vérité aide l'enfant à comprendre et à exprimer ses émotions. Quand ses parents divorcent, par exemple, il vaut mieux lui expliquer simplement la situation et le rassurer, plutôt que de le laisser imaginer le pire.",
"Certes, certaines vérités sont trop lourdes pour un jeune enfant, et il n'est pas nécessaire de tout dire dans les détails. Il est vrai aussi que certains petits mensonges, comme le père Noël, font partie de la magie de l'enfance.",
"En somme, il faudrait que les parents disent la vérité avec des mots adaptés, sans tout cacher ni tout dévoiler, pour que l'enfant se sente à la fois protégé et respecté."],
["dire la vérité | to tell the truth","mentir | to lie","un mensonge | lie","la confiance | trust","cacher | to hide","exprimer ses émotions | to express emotions","rassurer | to reassure","le divorce | divorce","adapter | to adapt","dévoiler | to reveal"],
["Mentir détruit la confiance.","Il faut adapter la vérité à l'âge.","Les enfants sentent quand ça ne va pas.","Certains petits mensonges sont innocents.","Un enfant doit se sentir protégé."],
["Si + passé composé → conditionnel | S'il découvre qu'on lui a caché quelque chose, il pourrait ne plus croire ses parents.","Il vaut mieux … plutôt que de | Il vaut mieux expliquer simplement plutôt que de le laisser imaginer le pire.","Ni … ni | …sans tout cacher ni tout dévoiler.","Pour que + subjonctif | …pour que l'enfant se sente protégé et respecté."])

add(155, [
"On entend souvent dire que manger bio est un luxe réservé aux riches. Cette idée mérite d'être discutée, surtout à une époque où le prix de l'épicerie a beaucoup augmenté.",
"Pour ma part, je pense que c'est en partie vrai, mais qu'il existe des moyens de consommer bio avec un budget modeste.",
"D'abord, il est indéniable que les produits bio coûtent souvent plus cher. Leur production demande plus de travail et donne parfois de plus petites récoltes. Pour une famille qui a du mal à payer son loyer, acheter tout en bio est presque impossible.",
"Ensuite, certaines stratégies réduisent la différence de prix. En achetant des produits de saison, en allant directement chez les producteurs ou en participant à un jardin communautaire, on peut manger bio sans dépenser une fortune. Certaines personnes choisissent aussi de mettre le bio en priorité sur quelques aliments seulement.",
"Certes, ces solutions demandent du temps et de l'organisation, ce que beaucoup de familles n'ont pas. C'est pourquoi il faudrait que l'État soutienne l'agriculture biologique pour faire baisser les prix.",
"En définitive, le bio est encore plus accessible aux personnes aisées, mais avec de bonnes politiques et quelques astuces, il pourrait devenir accessible à tous."],
["les produits bio | organic products","consommer | to consume","un luxe | luxury","l'épicerie | groceries","une récolte | harvest","de saison | seasonal","un producteur | grower","un jardin communautaire | community garden","aisé(e) | well-off","une astuce | tip"],
["Le bio coûte souvent plus cher.","Acheter de saison réduit les prix.","Les jardins communautaires aident.","L'État devrait soutenir le bio.","Manger sainement devrait être accessible à tous."],
["Il est indéniable que | Il est indéniable que les produits bio coûtent plus cher.","Gérondif | En achetant des produits de saison, on peut manger bio.","Relatif « ce que » | …ce que beaucoup de familles n'ont pas.","Il faudrait que + subjonctif | Il faudrait que l'État soutienne l'agriculture biologique."])

add(156, [
"Les jeux vidéo occupent une place importante dans la vie de nombreux enfants. Leurs effets inquiètent souvent les parents, surtout à une époque où les écrans sont partout.",
"Pour ma part, je pense que les jeux vidéo peuvent avoir des effets positifs comme négatifs, selon le type de jeu et le temps qu'on y passe.",
"D'abord, certains jeux développent des compétences utiles : la réflexion, la logique, la coordination ou la capacité à résoudre des problèmes. Les jeux en équipe apprennent aussi à coopérer. Mon neveu, par exemple, a amélioré son anglais en jouant en ligne.",
"Ensuite, un usage excessif peut nuire à l'enfant. Lorsqu'il joue des heures chaque jour, il dort moins, bouge moins et peut devenir irritable. Certains jeux violents ou conçus pour rendre dépendant posent aussi problème.",
"Certes, on accuse souvent les jeux vidéo de tous les maux, alors que la télévision ou les réseaux sociaux ont parfois des effets plus graves. Il est vrai aussi que l'accompagnement des parents change tout.",
"En somme, les jeux vidéo ne sont ni bons ni mauvais en soi : il faudrait que les parents choisissent des jeux adaptés à l'âge de leurs enfants et fixent des limites claires."],
["un jeu vidéo | video game","un écran | screen","la logique | logic","la coordination | coordination","coopérer | to cooperate","un usage excessif | excessive use","irritable | irritable","dépendant(e) | addicted","accuser de tous les maux | to blame for everything","fixer des limites | to set limits"],
["Certains jeux développent la logique.","Trop d'écran nuit au sommeil.","Il faut choisir des jeux adaptés.","Les parents doivent fixer des limites.","Les jeux en équipe apprennent à coopérer."],
["Gérondif | Mon neveu a amélioré son anglais en jouant en ligne.","Lorsque + présent | Lorsqu'il joue des heures chaque jour, il dort moins.","Ni … ni | Les jeux vidéo ne sont ni bons ni mauvais en soi.","Il faudrait que + subjonctif | Il faudrait que les parents choisissent des jeux adaptés."])

# ---- Batch 9 (6 Dec 2026): questions 157–176 ----
add(157, [
"La question de savoir jusqu'à quel âge on peut travailler se pose de plus en plus, surtout à une époque où l'on vit plus longtemps et où les régimes de retraite coûtent cher.",
"Pour ma part, je pense qu'il ne devrait pas y avoir d'âge fixe : chacun devrait pouvoir travailler tant qu'il en a l'envie et la capacité.",
"D'abord, beaucoup de personnes de plus de soixante-cinq ans sont encore en pleine forme et ont une expérience précieuse. Les obliger à s'arrêter serait un gâchis, d'autant plus que de nombreux secteurs manquent de main-d'œuvre.",
"Ensuite, le travail apporte du lien social et un sentiment d'utilité. Un retraité qui continue à temps partiel reste actif, si bien qu'il vieillit souvent en meilleure santé.",
"Certes, certains métiers physiques, comme maçon ou infirmière, deviennent très difficiles avec l'âge. Il serait injuste d'obliger ces travailleurs à continuer jusqu'à soixante-dix ans. Il faut donc tenir compte de la pénibilité.",
"En somme, l'âge de fin de carrière devrait être flexible : il faudrait que chacun puisse choisir, selon sa santé, son métier et ses envies."],
["la retraite | retirement","un retraité | retiree","la main-d'œuvre | workforce","l'expérience | experience","le lien social | social connection","un sentiment d'utilité | sense of purpose","à temps partiel | part-time","la pénibilité | physical hardship","un métier physique | manual job","flexible | flexible"],
["Les seniors ont une expérience précieuse.","Le travail garde actif.","Certains métiers sont trop durs avec l'âge.","Il faut tenir compte de la santé.","La retraite devrait être flexible."],
["Tant que | …tant qu'il en a l'envie et la capacité.","D'autant plus que | …d'autant plus que de nombreux secteurs manquent de main-d'œuvre.","Si bien que | …si bien qu'il vieillit en meilleure santé.","Il faudrait que + subjonctif | Il faudrait que chacun puisse choisir."])

add(158, [
"Internet est devenu omniprésent dans notre quotidien. La question de savoir si l'on peut encore vivre sans lui est donc légitime.",
"Pour ma part, je pense qu'il est possible de vivre sans Internet, mais que c'est devenu très difficile, surtout en ville et au travail.",
"D'abord, de nombreux services n'existent presque plus qu'en ligne : les démarches administratives, les paiements, les réservations ou même la recherche d'emploi. Une personne sans connexion se retrouve souvent exclue.",
"Ensuite, Internet est devenu notre principal moyen de communication. Pour un immigrant comme moi, c'est grâce aux appels vidéo que je reste en contact avec ma famille. Sans Internet, cette séparation serait beaucoup plus douloureuse.",
"Certes, certaines personnes âgées ou des gens qui vivent à la campagne vivent encore très bien sans Internet. Il est vrai aussi qu'une déconnexion temporaire peut faire beaucoup de bien. Néanmoins, bien qu'on puisse s'en passer quelque temps, il est difficile de s'en priver complètement.",
"En définitive, vivre sans Internet est encore possible, mais il faudrait que les services publics restent accessibles à ceux qui ne sont pas connectés."],
["omniprésent(e) | everywhere","une connexion | connection","les démarches administratives | paperwork","en ligne | online","exclu(e) | excluded","un appel vidéo | video call","la déconnexion | disconnecting","se passer de | to do without","se priver de | to deprive oneself of","accessible | accessible"],
["Beaucoup de services sont en ligne.","Internet permet de garder le contact.","Une pause numérique fait du bien.","Certaines personnes sont exclues.","Les services publics doivent rester accessibles."],
["Ne … plus que | Certains services n'existent presque plus qu'en ligne.","Mise en relief | C'est grâce aux appels vidéo que je reste en contact.","Bien que + subjonctif | Bien qu'on puisse s'en passer quelque temps, il est difficile de s'en priver.","Il faudrait que + subjonctif | Il faudrait que les services publics restent accessibles."])

add(159, [
"On entend souvent dire que, pour protéger l'environnement, il faut acheter des produits locaux et de saison. Cette idée mérite d'être examinée.",
"Pour ma part, je suis plutôt d'accord, même si ce n'est pas toujours simple, surtout dans un pays au climat froid comme le Canada.",
"D'abord, les produits locaux parcourent moins de kilomètres, si bien que leur transport pollue moins. Une fraise du Québec en juillet a un impact bien plus faible qu'une fraise importée en avion en plein hiver.",
"Ensuite, acheter local soutient les agriculteurs de la région et l'économie locale. En allant au marché, on connaît aussi l'origine des produits, qui sont souvent plus frais et plus savoureux.",
"Certes, en hiver, il est presque impossible de manger uniquement local au Canada. De plus, certains produits locaux cultivés en serre chauffée consomment beaucoup d'énergie. Il est donc important de ne pas être trop rigide.",
"En somme, consommer local et de saison est un geste utile pour la planète, à condition de le faire avec bon sens et sans culpabiliser."],
["un produit local | local product","de saison | seasonal","parcourir | to travel","importé(e) | imported","un agriculteur | farmer","l'économie locale | local economy","un marché | market","une serre | greenhouse","savoureux / savoureuse | tasty","culpabiliser | to feel guilty"],
["Les produits locaux voyagent moins.","Acheter local aide les agriculteurs.","Les produits de saison sont plus savoureux.","En hiver, c'est plus difficile.","Il faut garder du bon sens."],
["Si bien que | …si bien que leur transport pollue moins.","Gérondif | En allant au marché, on connaît l'origine des produits.","Pronom relatif « qui » | …l'origine des produits, qui sont souvent plus frais.","À condition de + infinitif | …à condition de le faire avec bon sens."])

add(160, [
"Si je pouvais tester un métier pendant quelques semaines, je choisirais sans hésiter celui de guide touristique.",
"Ce métier m'attire parce qu'il combine trois choses que j'aime : les voyages, les langues et les rencontres.",
"D'abord, un guide passe ses journées à faire découvrir des lieux magnifiques. J'aimerais beaucoup raconter l'histoire du Vieux-Québec à des touristes du monde entier, ce qui me permettrait aussi d'apprendre énormément.",
"Ensuite, ce métier permet de pratiquer plusieurs langues tous les jours. Comme j'apprends le français, ce serait une excellente façon de progresser, tout en utilisant ma langue maternelle avec certains groupes.",
"Certes, le métier de guide a aussi ses difficultés : les horaires irréguliers, la fatigue de marcher toute la journée et parfois des clients difficiles. Il est vrai aussi que les revenus ne sont pas toujours stables. C'est justement pour cela que j'aimerais le tester avant de me lancer.",
"En somme, tester ce métier serait pour moi une expérience enrichissante, qui me permettrait de savoir si je pourrais en faire ma carrière."],
["tester un métier | to try out a job","un guide touristique | tour guide","faire découvrir | to show","raconter | to tell","une rencontre | encounter","la langue maternelle | mother tongue","les horaires irréguliers | irregular hours","les revenus | income","se lancer | to go for it","enrichissant(e) | enriching"],
["J'aimerais faire découvrir mon pays.","Ce métier permet de pratiquer les langues.","Les horaires sont irréguliers.","Il faut aimer les gens.","Tester avant de se lancer, c'est prudent."],
["Si + imparfait → conditionnel | Si je pouvais tester un métier, je choisirais celui de guide.","Pronom démonstratif « celui de » | …celui de guide touristique.","Tout en + participe | …tout en utilisant ma langue maternelle.","Mise en relief | C'est justement pour cela que j'aimerais le tester."])

add(161, [
"Chaque année, de nouvelles espèces disparaissent à cause de l'activité humaine. La question de savoir s'il faut protéger tous les animaux en danger est donc essentielle.",
"Pour ma part, je suis convaincu(e) qu'il faut les protéger, même si les moyens sont limités et qu'il faut parfois faire des choix.",
"D'abord, chaque espèce joue un rôle dans l'équilibre de la nature. La disparition des abeilles, par exemple, menacerait une grande partie de nos cultures. Protéger les animaux, c'est donc aussi protéger l'humanité.",
"Ensuite, nous avons une responsabilité morale. Ce sont nos activités — la déforestation, la pollution, la chasse — qui mettent ces espèces en danger. Il est normal que nous réparions nos erreurs.",
"Certes, il est impossible de sauver toutes les espèces avec le même budget, et certaines protections créent des conflits avec les populations locales, par exemple les agriculteurs face aux loups. Il faut donc trouver des solutions équilibrées.",
"En définitive, protéger les animaux en danger est un devoir ; il faudrait que les États investissent davantage dans la protection des habitats naturels."],
["une espèce en danger | endangered species","disparaître | to disappear","l'équilibre de la nature | balance of nature","une abeille | bee","une culture | crop","la déforestation | deforestation","la chasse | hunting","une responsabilité morale | moral duty","un habitat naturel | natural habitat","un loup | wolf"],
["Chaque espèce a un rôle.","L'homme est responsable de nombreuses disparitions.","Il faut protéger les habitats.","Les moyens sont limités.","Il faut concilier humains et animaux."],
["Mise en relief (infinitif) | Protéger les animaux, c'est aussi protéger l'humanité.","Mise en relief | Ce sont nos activités qui mettent ces espèces en danger.","Il est normal que + subjonctif | Il est normal que nous réparions nos erreurs.","Il faudrait que + subjonctif | Il faudrait que les États investissent davantage."])

add(162, [
"Dans de nombreux pays, l'État aide les personnes en difficulté grâce aux aides sociales. Certains pensent que ces aides affaiblissent la solidarité familiale.",
"Pour ma part, je ne pense pas qu'elles la réduisent vraiment ; elles la complètent plutôt.",
"D'abord, les aides sociales permettent d'aider ceux qui n'ont pas de famille, ou dont la famille n'a pas les moyens. Sans elles, beaucoup de personnes âgées ou malades se retrouveraient seules et sans ressources.",
"Ensuite, elles soulagent les familles. Quand l'État finance une partie des soins d'un parent âgé, les enfants peuvent continuer à travailler et à s'occuper de lui sans s'épuiser. La solidarité familiale devient alors un choix et non une obligation écrasante.",
"Certes, dans certains cas, les aides peuvent donner l'impression que la famille n'a plus besoin d'intervenir. Il est vrai aussi que, dans les sociétés modernes, les familles vivent plus éloignées les unes des autres. Mais ce n'est pas la faute des aides sociales.",
"En somme, les aides sociales et la solidarité familiale ne s'opposent pas : il faudrait que les deux travaillent ensemble pour protéger les plus fragiles."],
["les aides sociales | social benefits","la solidarité familiale | family support","affaiblir | to weaken","compléter | to complement","les ressources | means","soulager | to relieve","s'épuiser | to wear oneself out","écrasant(e) | overwhelming","intervenir | to step in","fragile | vulnerable"],
["Les aides sociales protègent les plus fragiles.","Elles soulagent les familles.","Tout le monde n'a pas de famille.","Les familles vivent plus éloignées.","L'État et la famille sont complémentaires."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'elles la réduisent vraiment.","Pronom relatif « dont » | …ceux dont la famille n'a pas les moyens.","Conditionnel | Sans elles, beaucoup de personnes se retrouveraient seules.","Il faudrait que + subjonctif | Il faudrait que les deux travaillent ensemble."])

add(163, [
"On dit souvent que « qui se ressemble s'assemble ». Pourtant, la question de savoir si deux personnes très différentes peuvent rester amies toute leur vie mérite réflexion.",
"Pour ma part, je suis convaincu(e) que c'est possible, et que ces amitiés sont même souvent les plus riches.",
"D'abord, les différences peuvent être complémentaires. Une personne calme et une personne énergique, par exemple, peuvent s'équilibrer. Ma meilleure amie est très organisée alors que je suis plutôt spontané(e), et nous nous apportons beaucoup.",
"Ensuite, une amitié durable repose surtout sur des valeurs communes : la confiance, la loyauté et le respect. Deux personnes peuvent avoir des goûts ou des vies très différents tout en partageant ces valeurs essentielles.",
"Certes, les différences peuvent aussi créer des malentendus ou des conflits, surtout si l'un des deux veut imposer sa façon de voir. Il est vrai aussi que la vie peut éloigner des amis très différents.",
"En définitive, deux personnes différentes peuvent être amies pour la vie, pourvu qu'elles acceptent leurs différences et qu'elles se respectent."],
["une amitié | friendship","différent(e) | different","complémentaire | complementary","s'équilibrer | to balance each other","spontané(e) | spontaneous","durable | lasting","la loyauté | loyalty","un malentendu | misunderstanding","imposer | to impose","éloigner | to drift apart"],
["Les différences peuvent enrichir une amitié.","La confiance est essentielle.","Il faut accepter l'autre tel qu'il est.","Les valeurs communes comptent plus que les goûts.","La vie peut éloigner les amis."],
["Alors que (opposition) | Ma meilleure amie est très organisée alors que je suis spontané(e).","Tout en + participe | …tout en partageant ces valeurs essentielles.","Si + présent | …surtout si l'un des deux veut imposer sa façon de voir.","Pourvu que + subjonctif | …pourvu qu'elles acceptent leurs différences."])

add(164, [
"Les outils numériques sont partout : applications bancaires, agendas en ligne, GPS, achats sur Internet. La question est de savoir s'ils nous font vraiment gagner du temps.",
"Pour ma part, je pense qu'ils nous en font gagner beaucoup, mais qu'ils nous en font aussi perdre si on ne fait pas attention.",
"D'abord, de nombreuses tâches sont devenues beaucoup plus rapides. Payer une facture, réserver un rendez-vous chez le médecin ou trouver un itinéraire prend aujourd'hui quelques secondes, alors qu'il fallait autrefois se déplacer ou attendre au téléphone.",
"Ensuite, le numérique nous permet de travailler à distance et d'éviter des trajets inutiles. Grâce au télétravail, je gagne deux heures par jour.",
"Certes, ces mêmes outils peuvent devenir de vrais voleurs de temps. Les notifications, les réseaux sociaux ou les vidéos nous distraient sans arrêt, si bien qu'on passe parfois des heures sur son téléphone sans s'en rendre compte.",
"En somme, les outils numériques sont un formidable gain de temps, à condition qu'on apprenne à les maîtriser au lieu de se laisser dominer par eux."],
["un outil numérique | digital tool","gagner du temps | to save time","une application | app","une facture | bill","un itinéraire | route","le télétravail | remote work","un trajet | commute","une notification | notification","distraire | to distract","maîtriser | to master"],
["Le numérique simplifie la vie.","On évite des déplacements inutiles.","Les notifications nous distraient.","Il faut savoir se déconnecter.","Bien utilisés, ces outils font gagner du temps."],
["Alors que (opposition) | …alors qu'il fallait autrefois se déplacer.","Mise en relief | Grâce au télétravail, je gagne deux heures par jour.","Si bien que | …si bien qu'on passe des heures sur son téléphone.","Au lieu de + infinitif | …au lieu de se laisser dominer par eux."])

add(165, [
"Apprendre une langue étrangère dès l'enfance est de plus en plus encouragé. La question est de savoir quels en sont les avantages et si cela aide plus tard dans la vie.",
"Pour ma part, je suis convaincu(e) que c'est un atout énorme, autant pour l'intégration que pour la carrière.",
"D'abord, les enfants apprennent naturellement, en jouant et en imitant. Ils acquièrent une meilleure prononciation et n'ont pas peur de parler. Ce qu'un enfant apprend sans effort demande souvent des années à un adulte.",
"Ensuite, à l'âge adulte, être bilingue ouvre de nombreuses portes. Au Canada, une personne qui parle français et anglais trouve plus facilement un emploi, en particulier dans la fonction publique. Si j'avais appris le français enfant, mon intégration aurait été beaucoup plus rapide.",
"Certes, apprendre une langue jeune ne suffit pas : sans pratique régulière, on l'oublie. Il est vrai aussi que certains adultes atteignent un excellent niveau en commençant tard.",
"En définitive, apprendre une langue tôt facilite vraiment l'intégration et l'évolution professionnelle, à condition de continuer à la pratiquer tout au long de la vie."],
["dès l'enfance | from childhood","un atout | asset","imiter | to imitate","la prononciation | pronunciation","bilingue | bilingual","ouvrir des portes | to open doors","la fonction publique | public service","l'intégration | integration","l'évolution professionnelle | career growth","pratiquer | to practise"],
["Les enfants apprennent naturellement.","Le bilinguisme ouvre des portes.","Il faut pratiquer régulièrement.","On peut aussi apprendre tard.","Une langue facilite l'intégration."],
["Relatif « ce que » | Ce qu'un enfant apprend sans effort demande des années à un adulte.","Si + plus-que-parfait → conditionnel passé | Si j'avais appris le français enfant, mon intégration aurait été plus rapide.","Gérondif | …en commençant tard.","À condition de + infinitif | …à condition de continuer à la pratiquer."])

add(166, [
"Les jeux de hasard, comme la loterie, les casinos ou les paris sportifs en ligne, attirent des millions de personnes. Ils suscitent pourtant de nombreuses inquiétudes.",
"Pour ma part, je pense qu'ils peuvent être un simple divertissement, mais qu'ils présentent de vrais dangers.",
"D'abord, jouer de temps en temps une petite somme peut être amusant. Acheter un billet de loterie, c'est s'offrir un peu de rêve, et une partie de l'argent finance parfois des projets publics.",
"Ensuite, les jeux de hasard peuvent créer une véritable dépendance. Avec les applications de paris en ligne, on peut jouer à toute heure, si bien que certaines personnes perdent des sommes énormes et s'endettent. Ce sont souvent les plus pauvres qui jouent le plus, en espérant changer de vie.",
"Certes, chacun est libre de dépenser son argent comme il veut. Il n'en reste pas moins que les publicités pour les paris sportifs, très présentes à la télévision, encouragent les jeunes à jouer.",
"En somme, les jeux de hasard ne sont pas mauvais en soi, mais il faudrait que l'État limite fortement la publicité et protège les joueurs vulnérables."],
["un jeu de hasard | gambling game","la loterie | lottery","un casino | casino","un pari sportif | sports bet","un divertissement | entertainment","la dépendance | addiction","s'endetter | to get into debt","une somme | sum","vulnérable | vulnerable","la publicité | advertising"],
["Jouer un peu peut être amusant.","Le jeu peut devenir une dépendance.","Les plus pauvres jouent souvent le plus.","La publicité pousse à jouer.","Il faut protéger les joueurs fragiles."],
["Mise en relief (infinitif) | Acheter un billet, c'est s'offrir un peu de rêve.","Si bien que | …si bien que certaines personnes s'endettent.","Mise en relief | Ce sont souvent les plus pauvres qui jouent le plus.","Il faudrait que + subjonctif | Il faudrait que l'État limite la publicité."])

add(167, [
"De plus en plus de célébrités — acteurs, sportifs, chanteurs — se lancent en politique. La question de savoir si elles y ont leur place fait débat.",
"Pour ma part, je pense que tout citoyen a le droit de s'engager en politique, mais que la célébrité ne suffit pas pour bien gouverner.",
"D'abord, une célébrité est un citoyen comme un autre. Elle peut avoir des convictions sincères et l'envie de servir son pays. Sa notoriété peut même attirer l'attention sur des causes importantes, comme l'environnement ou les droits humains.",
"Ensuite, gouverner demande des compétences précises : connaître les lois, l'économie, savoir négocier. Ce qui m'inquiète, c'est que certains électeurs votent pour une personne connue sans examiner son programme.",
"Certes, certaines célébrités se sont révélées d'excellents élus, et beaucoup de politiciens de carrière ne sont pas parfaits non plus. Bien que la notoriété ne garantisse rien, elle n'est pas non plus un défaut.",
"En définitive, les célébrités ont leur place en politique, à condition qu'elles soient jugées sur leurs idées et leurs compétences, et non sur leur popularité."],
["une célébrité | celebrity","se lancer en politique | to go into politics","un citoyen | citizen","gouverner | to govern","la notoriété | fame","une cause | cause","un électeur | voter","un programme | platform","un élu | elected official","la popularité | popularity"],
["Tout citoyen peut s'engager.","La célébrité ne suffit pas.","Il faut juger les idées.","La notoriété peut servir une cause.","Les électeurs doivent rester critiques."],
["Mise en relief | Ce qui m'inquiète, c'est que certains électeurs votent sans examiner le programme.","Sans + infinitif | …sans examiner son programme.","Bien que + subjonctif | Bien que la notoriété ne garantisse rien, elle n'est pas un défaut.","À condition que + subjonctif | …à condition qu'elles soient jugées sur leurs idées."])

add(168, [
"Dans les pays riches, on consomme énormément : vêtements, appareils électroniques, nourriture. Ces habitudes de consommation posent de nombreuses questions.",
"Pour ma part, je pense que nous consommons trop, et souvent sans réfléchir, même si la situation commence à changer.",
"D'abord, on achète beaucoup de choses dont on n'a pas vraiment besoin. La publicité et les soldes nous poussent à acheter des vêtements qu'on ne portera que quelques fois, si bien que des tonnes de déchets s'accumulent chaque année.",
"Ensuite, cette surconsommation a un coût humain et écologique. Beaucoup de produits bon marché sont fabriqués dans des pays pauvres, dans de mauvaises conditions de travail, et leur transport pollue énormément.",
"Certes, de plus en plus de gens changent leurs habitudes : ils achètent d'occasion, réparent leurs objets ou consomment local. Il est vrai aussi que la consommation fait vivre l'économie et crée des emplois.",
"En somme, il ne s'agit pas d'arrêter de consommer, mais de consommer mieux ; il faudrait que chacun se demande, avant d'acheter, s'il en a vraiment besoin."],
["les habitudes de consommation | consumer habits","la surconsommation | overconsumption","la publicité | advertising","les soldes | sales","les déchets | waste","bon marché | cheap","les conditions de travail | working conditions","d'occasion | second-hand","réparer | to repair","consommer mieux | to consume better"],
["Nous achetons trop de choses inutiles.","La publicité crée de faux besoins.","La surconsommation pollue.","Acheter d'occasion est une solution.","Il faut consommer mieux."],
["Pronom relatif « dont » | …des choses dont on n'a pas vraiment besoin.","Si bien que | …si bien que des tonnes de déchets s'accumulent.","Il ne s'agit pas de … mais de | Il ne s'agit pas d'arrêter de consommer, mais de consommer mieux.","Il faudrait que + subjonctif | Il faudrait que chacun se demande s'il en a besoin."])

add(169, [
"La question de savoir si l'on s'intègre plus facilement dans un nouveau pays quand on a des enfants intéresse beaucoup d'immigrants, dont je fais partie.",
"Pour ma part, je suis plutôt d'accord : les enfants facilitent souvent l'intégration des parents, même s'ils ajoutent aussi des difficultés.",
"D'abord, grâce à l'école, les parents rencontrent d'autres familles. On discute à la sortie des classes, on participe aux fêtes scolaires et on se fait des amis presque sans s'en rendre compte.",
"Ensuite, les enfants apprennent la langue et les codes du pays très vite. Ils deviennent parfois les meilleurs professeurs de leurs parents, en leur expliquant des expressions ou des habitudes locales.",
"Certes, avoir des enfants rend aussi l'installation plus compliquée : il faut trouver un logement plus grand, une garderie, et on a moins de temps pour suivre des cours ou sortir. Il est vrai aussi que certains parents se sentent isolés à la maison avec de jeunes enfants.",
"En définitive, les enfants sont souvent une porte d'entrée vers la société d'accueil, à condition que les parents profitent de ces occasions pour créer des liens."],
["s'intégrer | to integrate","la sortie des classes | school pick-up","une fête scolaire | school event","se faire des amis | to make friends","les codes | social norms","une expression | expression","l'installation | settling in","une garderie | daycare","isolé(e) | isolated","une porte d'entrée | way in"],
["L'école crée des liens entre familles.","Les enfants apprennent vite la langue.","Avoir des enfants complique l'installation.","Certains parents se sentent isolés.","Les enfants ouvrent des portes."],
["Pronom relatif « dont » | …beaucoup d'immigrants, dont je fais partie.","Sans + infinitif | …presque sans s'en rendre compte.","Gérondif | …en leur expliquant des expressions.","À condition que + subjonctif | …à condition que les parents profitent de ces occasions."])

add(170, [
"Certaines études montrent que les personnes considérées comme belles obtiennent plus facilement un emploi ou une promotion. Faut-il pour autant être beau pour réussir ?",
"Pour ma part, je ne pense pas que la beauté soit nécessaire, même si l'apparence joue malheureusement un certain rôle.",
"D'abord, il est vrai que la première impression compte, surtout lors d'un entretien d'embauche. Une personne soignée et souriante donne souvent une image positive. Mais il s'agit davantage de présentation que de beauté.",
"Ensuite, ce qui fait vraiment réussir, ce sont les compétences, le travail et les qualités humaines. Un bon médecin, un bon ingénieur ou un bon commerçant sont jugés sur leurs résultats, pas sur leur visage.",
"Certes, dans certains métiers, comme la mode, la télévision ou la vente, l'apparence a un poids important, si bien que les personnes jugées moins belles peuvent être désavantagées. C'est une forme de discrimination qu'il faudrait combattre.",
"En somme, la beauté peut aider au début, mais elle ne remplace jamais le talent et l'effort ; ce sont eux qui permettent de réussir sur le long terme."],
["réussir | to succeed","la beauté | beauty","l'apparence | appearance","la première impression | first impression","un entretien d'embauche | job interview","soigné(e) | well-groomed","les compétences | skills","désavantagé(e) | disadvantaged","la discrimination | discrimination","le talent | talent"],
["La première impression compte.","Les compétences sont essentielles.","Il faut combattre les discriminations.","La présentation compte plus que la beauté.","Le talent permet de réussir."],
["Je ne pense pas que + subjonctif | Je ne pense pas que la beauté soit nécessaire.","Mise en relief | Ce qui fait réussir, ce sont les compétences.","Si bien que | …si bien que les personnes jugées moins belles sont désavantagées.","Mise en relief | Ce sont eux qui permettent de réussir."])

add(171, [
"Les nouvelles technologies transforment notre vie à grande vitesse : smartphones, intelligence artificielle, objets connectés. Leur impact sur la société fait débat.",
"Pour ma part, je pense que cet impact est globalement positif, à condition que nous restions vigilants face à leurs dangers.",
"D'abord, les technologies ont amélioré notre qualité de vie. En médecine, elles permettent de diagnostiquer plus tôt certaines maladies ; dans l'éducation, elles donnent accès au savoir à des millions de personnes qui n'iraient jamais à l'université.",
"Ensuite, elles rapprochent les gens. Grâce aux appels vidéo, les familles séparées par la distance peuvent se voir chaque jour, ce qui était impensable il y a trente ans.",
"Certes, les nouvelles technologies ont aussi des effets négatifs : la dépendance aux écrans, la surveillance, la diffusion de fausses informations ou la disparition de certains emplois. Bien que ces risques soient réels, ils ne remettent pas en cause tous les progrès.",
"En définitive, les nouvelles technologies ont un impact positif, mais il faudrait que les gouvernements les encadrent pour qu'elles restent au service des humains."],
["les nouvelles technologies | new technologies","l'intelligence artificielle | AI","un objet connecté | smart device","la qualité de vie | quality of life","diagnostiquer | to diagnose","le savoir | knowledge","rapprocher | to bring closer","la surveillance | surveillance","remettre en cause | to call into question","encadrer | to regulate"],
["La technologie améliore la médecine.","Elle rapproche les familles.","Elle donne accès au savoir.","Il faut rester vigilant.","Les gouvernements doivent l'encadrer."],
["À condition que + subjonctif | …à condition que nous restions vigilants.","Conditionnel | …des personnes qui n'iraient jamais à l'université.","Bien que + subjonctif | Bien que ces risques soient réels, ils ne remettent pas en cause les progrès.","Pour que + subjonctif | …pour qu'elles restent au service des humains."])

add(172, [
"On entend souvent dire qu'il n'y a pas d'âge pour s'intégrer dans un pays d'accueil. Cette idée est encourageante, mais est-elle vraie ?",
"Pour ma part, je suis d'accord : on peut s'intégrer à tout âge, même si les défis ne sont pas les mêmes.",
"D'abord, l'intégration dépend surtout de la volonté et de l'ouverture d'esprit. J'ai rencontré au Québec une femme arrivée à soixante ans, qui a appris le français, fait du bénévolat et s'est fait de nombreux amis. Son exemple montre que l'âge n'est pas un obstacle insurmontable.",
"Ensuite, chaque âge a ses atouts. Les jeunes apprennent vite, mais les personnes plus âgées ont de l'expérience, de la patience et souvent plus de temps libre pour s'engager dans la vie locale.",
"Certes, il est plus difficile d'apprendre une langue ou de trouver un emploi à cinquante ans qu'à vingt-cinq. Il est vrai aussi que les personnes âgées peuvent souffrir davantage de l'éloignement de leur famille.",
"En définitive, il n'y a pas d'âge pour s'intégrer, à condition d'être motivé et d'être bien accompagné par la société d'accueil."],
["s'intégrer | to integrate","un pays d'accueil | host country","un défi | challenge","la volonté | willpower","l'ouverture d'esprit | open-mindedness","insurmontable | insurmountable","un atout | strength","s'engager | to get involved","l'éloignement | distance","accompagné(e) | supported"],
["On peut s'intégrer à tout âge.","La volonté compte plus que l'âge.","Chaque âge a ses atouts.","Apprendre une langue est plus dur avec l'âge.","Il faut être bien accompagné."],
["Participe passé + relative | …une femme arrivée à soixante ans, qui a appris le français.","Comparatif | Il est plus difficile d'apprendre une langue à cinquante ans qu'à vingt-cinq.","Il est vrai aussi que | Il est vrai aussi que les personnes âgées souffrent davantage de l'éloignement.","À condition de + infinitif | …à condition d'être motivé."])

add(173, [
"Le téléphone portable a profondément changé notre façon de communiquer. La question est de savoir s'il facilite vraiment la communication.",
"Pour ma part, je pense qu'il la facilite énormément, mais qu'il peut aussi l'appauvrir.",
"D'abord, grâce au portable, on peut joindre quelqu'un à tout moment et partout. En cas d'urgence, c'est un outil précieux. Pour les familles séparées par l'immigration, les messages et les appels vidéo gratuits ont tout changé.",
"Ensuite, les applications de messagerie permettent de partager instantanément des photos, des nouvelles ou de garder contact avec de nombreux amis, ce qui était beaucoup plus difficile autrefois.",
"Certes, le portable peut aussi nuire à la communication réelle. Combien de fois voit-on des amis assis à la même table, chacun regardant son écran ? De plus, les messages écrits créent parfois des malentendus qu'une vraie conversation aurait évités.",
"En somme, le téléphone portable facilite la communication à distance, mais il faudrait que nous apprenions à le poser pour vraiment écouter ceux qui sont près de nous."],
["un téléphone portable | mobile phone","joindre | to reach","une urgence | emergency","un appel vidéo | video call","une messagerie | messaging app","instantanément | instantly","appauvrir | to impoverish","un écran | screen","un malentendu | misunderstanding","à distance | remotely"],
["On peut joindre n'importe qui.","Le portable est utile en cas d'urgence.","Il rapproche les familles éloignées.","Il peut éloigner ceux qui sont proches.","Il faut savoir le poser."],
["Inversion dans une question rhétorique | Combien de fois voit-on des amis regarder leur écran ?","Participe présent | …chacun regardant son écran.","Conditionnel passé | …des malentendus qu'une vraie conversation aurait évités.","Il faudrait que + subjonctif | Il faudrait que nous apprenions à le poser."])

add(174, [
"Certains parents choisissent de retirer leur enfant de l'école pour lui faire la classe à la maison. Cette pratique, qui reste rare, suscite beaucoup de débats.",
"Pour ma part, je comprends ce choix dans certaines situations, mais je pense que l'école reste la meilleure option pour la plupart des enfants.",
"D'abord, l'école à la maison peut être bénéfique pour un enfant qui souffre à l'école, par exemple à cause du harcèlement, ou pour un enfant malade. L'enseignement peut alors être adapté à son rythme et à ses besoins.",
"Ensuite, l'école apporte des choses qu'un parent peut difficilement offrir : la vie en groupe, les amitiés, la confrontation à des idées différentes et l'expertise d'enseignants formés. Un enfant qui reste toujours chez lui risque de manquer de contacts sociaux.",
"Certes, certains parents très investis réussissent remarquablement, et leurs enfants obtiennent d'excellents résultats. Il n'en reste pas moins que tous les parents n'ont ni le temps ni les compétences pour enseigner toutes les matières.",
"En définitive, l'école à la maison peut être une solution ponctuelle, mais il faudrait qu'elle soit encadrée par l'État pour que chaque enfant reçoive une éducation complète."],
["faire la classe à la maison | to homeschool","retirer | to withdraw","le harcèlement | bullying","adapté(e) | tailored","le rythme | pace","la vie en groupe | group life","un enseignant formé | trained teacher","les contacts sociaux | social contact","investi(e) | committed","ponctuel(le) | temporary"],
["L'école à la maison aide certains enfants.","L'école apprend à vivre ensemble.","Tous les parents ne peuvent pas enseigner.","Les contacts sociaux sont essentiels.","L'État doit encadrer cette pratique."],
["Pronom relatif « qui » | Cette pratique, qui reste rare, suscite des débats.","Ni … ni | Tous les parents n'ont ni le temps ni les compétences.","Il n'en reste pas moins que | Il n'en reste pas moins que tous les parents ne peuvent pas enseigner.","Pour que + subjonctif | …pour que chaque enfant reçoive une éducation complète."])

add(175, [
"On entend souvent dire que l'argent ne fait pas le bonheur, mais aussi qu'il faut en gagner beaucoup pour profiter de la vie. Où se trouve la vérité ?",
"Pour ma part, je pense qu'il faut assez d'argent pour vivre dignement, mais pas forcément beaucoup pour profiter de la vie.",
"D'abord, il est indéniable que l'argent apporte une certaine sécurité. Sans un revenu suffisant, on s'inquiète pour le loyer, la nourriture ou la santé, si bien qu'il est difficile d'être serein.",
"Ensuite, au-delà d'un certain niveau, l'argent n'apporte plus beaucoup plus de bonheur. Les plus beaux moments de la vie — un repas entre amis, une promenade en forêt, un fou rire avec ses enfants — ne coûtent presque rien.",
"Certes, l'argent permet de voyager, de se faire plaisir et d'offrir de meilleures conditions à sa famille. Toutefois, ceux qui travaillent sans arrêt pour gagner toujours plus finissent souvent par manquer de temps pour en profiter.",
"En somme, profiter de la vie dépend moins de la quantité d'argent que de la façon dont on utilise son temps et de la qualité de ses relations."],
["gagner de l'argent | to earn money","profiter de la vie | to enjoy life","vivre dignement | to live decently","un revenu | income","la sécurité | security","serein(e) | at peace","au-delà de | beyond","un fou rire | fit of laughter","se faire plaisir | to treat oneself","la qualité des relations | quality of relationships"],
["L'argent apporte la sécurité.","Les plus beaux moments sont souvent gratuits.","Travailler trop empêche de profiter.","Il faut un équilibre.","Les relations comptent plus que l'argent."],
["Il est indéniable que | Il est indéniable que l'argent apporte une sécurité.","Si bien que | …si bien qu'il est difficile d'être serein.","Pronom démonstratif « ceux qui » | Ceux qui travaillent sans arrêt manquent de temps.","Pronom relatif « dont » | …la façon dont on utilise son temps."])

add(176, [
"Pour s'informer, nous avons aujourd'hui le choix entre les journaux, la radio, la télévision, Internet et les réseaux sociaux. Chacun a ses avantages et ses limites.",
"Pour ma part, je préfère la radio, et en particulier les émissions d'information, même si j'utilise aussi Internet.",
"D'abord, la radio me permet de m'informer en faisant autre chose : en cuisinant, en conduisant ou dans les transports. Comme j'apprends le français, écouter Radio-Canada est aussi un excellent exercice pour améliorer ma compréhension orale.",
"Ensuite, les émissions de radio prennent souvent le temps d'expliquer les sujets, avec des débats et des invités spécialisés. On y trouve moins d'images choc et plus d'analyse qu'à la télévision.",
"Certes, Internet est plus rapide et permet de choisir précisément ce qu'on veut lire. Les réseaux sociaux, eux, sont très réactifs, mais ils diffusent aussi beaucoup de fausses informations, si bien qu'il faut toujours vérifier les sources.",
"En somme, aucun média n'est parfait ; l'idéal est de combiner plusieurs sources fiables, mais pour moi, la radio reste la plus agréable et la plus enrichissante."],
["un média | medium","s'informer | to get informed","une émission | programme","la compréhension orale | listening comprehension","un débat | debate","un invité | guest","une image choc | shocking image","réactif / réactive | fast-reacting","une source fiable | reliable source","vérifier | to check"],
["La radio permet de s'informer en faisant autre chose.","Internet est rapide.","Les réseaux sociaux diffusent de fausses nouvelles.","Il faut vérifier les sources.","Il vaut mieux combiner les médias."],
["Gérondif | …en cuisinant, en conduisant ou dans les transports.","Pronom « y » | On y trouve moins d'images choc.","Si bien que | …si bien qu'il faut toujours vérifier les sources.","Aucun … ne | Aucun média n'est parfait."])

# ---- Batch 10 (6 Dec 2026): questions 177–196 ----
add(177, [
"Quand on s'installe à l'étranger, on se demande souvent s'il faut absolument créer des liens avec les habitants du pays. La question est essentielle pour tout immigrant.",
"Pour ma part, je suis convaincu(e) que c'est indispensable pour bien vivre dans un nouveau pays.",
"D'abord, les habitants sont les mieux placés pour nous expliquer le fonctionnement du pays : les démarches, les habitudes, les bons endroits. Grâce à ma voisine québécoise, j'ai compris en quelques semaines ce que j'aurais mis des mois à découvrir seul(e).",
"Ensuite, ces relations nous permettent de pratiquer la langue et de comprendre la culture de l'intérieur. En partageant des repas ou des fêtes avec des gens d'ici, on se sent vraiment accepté et on finit par se sentir chez soi.",
"Certes, il est normal de chercher aussi le soutien de personnes de son pays d'origine, surtout au début. Il est vrai que créer des liens avec les habitants demande du temps, car certains peuvent sembler réservés.",
"En définitive, créer des relations avec les habitants est la clé d'une vie épanouie à l'étranger, et il faudrait que chacun ose faire le premier pas."],
["créer des liens | to build relationships","les habitants | locals","s'installer | to settle","les démarches | formalities","les habitudes | customs","de l'intérieur | from the inside","se sentir chez soi | to feel at home","le pays d'origine | home country","réservé(e) | reserved","faire le premier pas | to make the first move"],
["Les habitants nous aident à comprendre le pays.","Les relations aident à apprendre la langue.","Il faut oser faire le premier pas.","Créer des liens prend du temps.","On finit par se sentir chez soi."],
["Superlatif | Les habitants sont les mieux placés pour nous expliquer le pays.","Conditionnel passé | …ce que j'aurais mis des mois à découvrir seul(e).","Gérondif | En partageant des repas, on se sent accepté.","Il faudrait que + subjonctif | Il faudrait que chacun ose faire le premier pas."])

add(178, [
"Quand on vit à l'étranger avec des enfants, une question revient souvent : faut-il leur parler dans sa langue maternelle ou dans celle du pays d'accueil ?",
"Pour ma part, je pense qu'il faut leur parler dans sa langue maternelle à la maison, car ils apprendront de toute façon la langue du pays à l'école.",
"D'abord, la langue maternelle est un lien avec la famille et les origines. Si les enfants ne la parlent pas, ils ne pourront pas communiquer avec leurs grands-parents restés au pays, ce qui serait une grande perte.",
"Ensuite, les parents s'expriment mieux dans leur propre langue. Ils peuvent transmettre des émotions, des histoires et des valeurs avec plus de richesse. De plus, les études montrent que le bilinguisme est un atout pour le développement des enfants.",
"Certes, certains parents craignent que leur enfant ait des difficultés à l'école s'il ne parle pas la langue du pays à la maison. Il est vrai que, dans les premiers mois, cela peut demander un effort. Néanmoins, les enfants apprennent très vite.",
"En somme, l'idéal est de transmettre sa langue maternelle à la maison tout en encourageant l'enfant à maîtriser parfaitement la langue du pays d'accueil."],
["la langue maternelle | mother tongue","le pays d'accueil | host country","les origines | roots","les grands-parents | grandparents","une perte | loss","transmettre | to pass on","le bilinguisme | bilingualism","un atout | asset","craindre | to fear","maîtriser | to master"],
["La langue maternelle relie aux origines.","Les enfants apprennent vite à l'école.","Le bilinguisme est un atout.","Les parents s'expriment mieux dans leur langue.","Il faut encourager les deux langues."],
["Pronom démonstratif « celle de » | …dans celle du pays d'accueil.","Si + présent → futur | Si les enfants ne la parlent pas, ils ne pourront pas communiquer.","Craindre que + subjonctif | Certains parents craignent que leur enfant ait des difficultés.","Tout en + participe | …tout en encourageant l'enfant."])

add(179, [
"Quand on vit loin de son pays, on se demande souvent s'il est possible de garder un lien avec sa culture d'origine. Cette question me touche personnellement.",
"Pour ma part, je pense que c'est possible, mais que cela demande un effort conscient, surtout avec le temps.",
"D'abord, il existe aujourd'hui de nombreux moyens de rester connecté : appels vidéo avec la famille, musique, films et actualités de son pays sur Internet. On peut aussi cuisiner les plats traditionnels, ce qui est une façon très concrète de garder ses racines.",
"Ensuite, les communautés immigrées organisent souvent des fêtes, des associations ou des cours de langue. En y participant, on partage sa culture avec d'autres et on la transmet aux enfants.",
"Certes, avec les années, il devient plus difficile de garder ce lien, surtout pour les enfants nés dans le pays d'accueil, qui se sentent souvent plus proches de la culture locale. Il est vrai aussi que certaines traditions sont difficiles à pratiquer loin de chez soi.",
"En définitive, garder un lien avec sa culture est possible, à condition de faire vivre ses traditions au quotidien tout en s'ouvrant à la nouvelle culture."],
["la culture d'origine | culture of origin","garder un lien | to keep a connection","rester connecté(e) | to stay connected","les racines | roots","une communauté | community","une association | association","transmettre | to pass on","né(e) | born","pratiquer une tradition | to keep a tradition","faire vivre | to keep alive"],
["La technologie aide à rester connecté.","Cuisiner ses plats garde les racines.","Les communautés organisent des fêtes.","Les enfants se sentent plus proches du pays d'accueil.","Il faut faire vivre ses traditions."],
["Relatif « ce qui » | …ce qui est une façon très concrète de garder ses racines.","Gérondif + y | En y participant, on partage sa culture.","Participe passé | …les enfants nés dans le pays d'accueil.","À condition de + infinitif | …à condition de faire vivre ses traditions."])

add(180, [
"De plus en plus d'enfants ont un téléphone portable, parfois très jeunes. La question de savoir s'il faudrait l'interdire aux enfants fait débat.",
"Pour ma part, je ne pense pas qu'une interdiction totale soit la solution, mais je suis favorable à des règles strictes selon l'âge.",
"D'abord, les jeunes enfants n'ont pas besoin d'un téléphone. Avant onze ou douze ans, un usage excessif des écrans peut nuire au sommeil, à la concentration et aux relations avec les autres enfants.",
"Ensuite, pour les plus grands, le téléphone peut être utile, notamment pour la sécurité : un adolescent qui rentre seul de l'école peut prévenir ses parents. Il permet aussi de rester en contact avec ses amis.",
"Certes, les réseaux sociaux exposent les jeunes au cyberharcèlement et à des contenus inappropriés. C'est pourquoi il faudrait que les parents utilisent le contrôle parental et que les écoles interdisent le téléphone en classe.",
"En somme, plutôt que d'interdire, il vaut mieux accompagner les enfants et leur apprendre à utiliser le téléphone de manière responsable."],
["un téléphone portable | mobile phone","interdire | to ban","un usage excessif | excessive use","nuire à | to harm","la sécurité | safety","prévenir | to let know","le cyberharcèlement | cyberbullying","un contenu inapproprié | inappropriate content","le contrôle parental | parental controls","accompagner | to guide"],
["Les jeunes enfants n'ont pas besoin de téléphone.","Le portable rassure les parents.","Les réseaux sociaux présentent des dangers.","Il faut des règles selon l'âge.","Il faut apprendre à l'utiliser."],
["Je ne pense pas que + subjonctif | Je ne pense pas qu'une interdiction totale soit la solution.","Relatif « qui » | Un adolescent qui rentre seul peut prévenir ses parents.","Il faudrait que + subjonctif | Il faudrait que les parents utilisent le contrôle parental.","Plutôt que de + infinitif | Plutôt que d'interdire, il vaut mieux accompagner."])

add(181, [
"On entend souvent dire qu'il est plus facile de s'intégrer dans un nouveau pays quand on est jeune. Cette idée me semble en grande partie vraie.",
"Pour ma part, je suis d'accord, même si l'âge n'est pas le seul facteur qui compte.",
"D'abord, les jeunes apprennent une langue plus rapidement et avec un meilleur accent. Ils s'adaptent aussi plus facilement aux nouvelles habitudes, car ils ont moins de routines bien établies.",
"Ensuite, à vingt ou trente ans, on a souvent moins d'obligations : pas encore d'enfants, pas de maison à vendre. On peut donc accepter un emploi n'importe où, faire des études ou partager un appartement, ce qui multiplie les rencontres.",
"Certes, les personnes plus âgées ont d'autres atouts, comme l'expérience professionnelle, des économies et une grande maturité. Il est vrai aussi que des jeunes peuvent souffrir de solitude loin de leur famille. L'intégration dépend donc beaucoup de la personnalité.",
"En définitive, la jeunesse facilite l'intégration, mais avec de la motivation et du soutien, on peut réussir à tout âge."],
["s'intégrer | to integrate","un accent | accent","s'adapter | to adapt","une routine établie | settled routine","une obligation | commitment","multiplier les rencontres | to meet many people","l'expérience professionnelle | work experience","les économies | savings","la maturité | maturity","le soutien | support"],
["Les jeunes apprennent vite.","Ils ont moins d'obligations.","Les plus âgés ont de l'expérience.","La personnalité compte beaucoup.","On peut réussir à tout âge."],
["Relatif « qui » | …le seul facteur qui compte.","Car (cause) | …car ils ont moins de routines bien établies.","Relatif « ce qui » | …ce qui multiplie les rencontres.","Il est vrai aussi que | Il est vrai aussi que des jeunes souffrent de solitude."])
M['182'] = M['181']   # same subject as #181

add(183, [
"Les produits biologiques sont souvent présentés comme meilleurs pour la santé. Faut-il pour autant consommer uniquement du bio pour rester en bonne santé ?",
"Pour ma part, je ne pense pas que ce soit nécessaire, même si le bio présente certains avantages.",
"D'abord, les produits bio contiennent moins de résidus de pesticides, ce qui est plutôt positif pour la santé et pour l'environnement. Pour les fruits et légumes qu'on mange avec la peau, cela peut faire une différence.",
"Ensuite, la santé dépend surtout de l'équilibre de l'alimentation. Manger beaucoup de légumes, même non bio, est bien meilleur que de manger des biscuits bio. Un produit bio très sucré ou très transformé n'est pas forcément sain.",
"Certes, certaines personnes préfèrent le bio pour des raisons éthiques ou écologiques, ce qui est tout à fait respectable. Il est vrai aussi que le bio coûte plus cher, si bien que tout le monde ne peut pas en acheter uniquement.",
"En somme, consommer bio peut être un plus, mais l'essentiel pour rester en bonne santé est d'avoir une alimentation variée, de bouger et de bien dormir."],
["un produit biologique | organic product","un pesticide | pesticide","un résidu | residue","la peau | skin","l'équilibre | balance","transformé(e) | processed","sain(e) | healthy","éthique | ethical","varié(e) | varied","bouger | to move"],
["Le bio contient moins de pesticides.","Une alimentation équilibrée est essentielle.","Bio ne veut pas dire sain.","Le bio coûte plus cher.","Il faut aussi bouger et dormir."],
["Je ne pense pas que + subjonctif | Je ne pense pas que ce soit nécessaire.","Relatif « ce qui » | …ce qui est plutôt positif pour la santé.","Comparatif | Manger des légumes est bien meilleur que de manger des biscuits bio.","Si bien que | …si bien que tout le monde ne peut pas en acheter."])

add(184, [
"Certaines personnes décident de ne jamais regarder la télévision. Ce choix peut surprendre, surtout dans une société où les écrans sont partout.",
"Pour ma part, je respecte tout à fait ce choix, et je pense même qu'il a de nombreux avantages.",
"D'abord, sans télévision, on gagne beaucoup de temps. Ce temps peut être utilisé pour lire, faire du sport, voir ses amis ou apprendre une langue. Une de mes amies a supprimé sa télévision et elle dit qu'elle n'a jamais autant lu.",
"Ensuite, on évite certains contenus de mauvaise qualité, la publicité permanente et les informations anxiogènes. En choisissant soi-même ses sources d'information et de divertissement, on garde plus de contrôle.",
"Certes, la télévision propose aussi d'excellents documentaires, des films et des émissions culturelles. De plus, refuser complètement la télévision peut parfois isoler un peu des conversations sur l'actualité ou les séries populaires.",
"En définitive, ne pas regarder la télévision est un choix respectable ; l'essentiel est de ne pas remplacer la télé par des heures passées sur son téléphone."],
["la télévision | TV","un écran | screen","gagner du temps | to save time","supprimer | to get rid of","un contenu | content","la publicité | advertising","anxiogène | anxiety-inducing","un divertissement | entertainment","un documentaire | documentary","isoler | to isolate"],
["Sans télé, on gagne du temps.","On évite la publicité.","La télé propose aussi de bons programmes.","Il faut choisir ses sources.","Le téléphone peut remplacer la télé."],
["Ne … jamais autant | Elle n'a jamais autant lu.","Gérondif | En choisissant soi-même ses sources, on garde le contrôle.","De plus | De plus, refuser la télé peut isoler un peu.","L'essentiel est de + infinitif | L'essentiel est de ne pas remplacer la télé par le téléphone."])

add(185, [
"Certaines personnes vivent pendant des années dans un pays sans en parler la langue. La question est de savoir si c'est vraiment possible.",
"Pour ma part, je pense qu'on peut survivre sans parler la langue, mais qu'on ne peut pas vraiment bien vivre dans un pays sans elle.",
"D'abord, il est vrai qu'aujourd'hui, avec l'anglais, les traducteurs en ligne et les communautés d'immigrants, on peut se débrouiller pour les besoins de base : faire ses courses, se loger ou travailler dans certains secteurs.",
"Ensuite, sans la langue, on reste souvent à l'écart. On ne comprend ni les informations ni l'humour, on dépend des autres pour les démarches et on accède difficilement aux emplois qualifiés. C'est pour cette raison que j'apprends le français, même si je parle anglais.",
"Certes, certaines personnes âgées ou très occupées n'ont pas toujours la possibilité d'apprendre une nouvelle langue, et elles vivent malgré tout dans leur communauté. Il n'en reste pas moins que leur vie reste limitée.",
"En somme, on peut vivre dans un pays sans en parler la langue, mais pour s'y épanouir pleinement, il faut faire l'effort de l'apprendre."],
["survivre | to survive","se débrouiller | to get by","un traducteur en ligne | online translator","les besoins de base | basic needs","se loger | to find housing","à l'écart | on the sidelines","dépendre de | to depend on","un emploi qualifié | skilled job","une communauté | community","s'épanouir | to thrive"],
["On peut se débrouiller sans la langue.","Mais on reste à l'écart.","La langue ouvre les emplois qualifiés.","Les traducteurs ne suffisent pas.","Apprendre la langue aide à s'épanouir."],
["Pronom « en » | …sans en parler la langue.","Ni … ni | On ne comprend ni les informations ni l'humour.","Mise en relief | C'est pour cette raison que j'apprends le français.","Pour + infinitif | Pour s'y épanouir pleinement, il faut l'apprendre."])

add(186, [
"Beaucoup de personnes préfèrent ne pas voyager seules. La question de savoir si le voyage en solitaire est une bonne ou une mauvaise idée mérite réflexion.",
"Pour ma part, je comprends ceux qui n'aiment pas partir seuls, mais je pense que voyager seul est une expérience très enrichissante.",
"D'abord, il est vrai que voyager à plusieurs est rassurant. On partage les frais, on se sent plus en sécurité et on peut partager ses émotions devant un beau paysage. Pour certaines personnes, notamment les femmes dans certains pays, la sécurité est une vraie préoccupation.",
"Ensuite, voyager seul offre une grande liberté. On choisit son itinéraire, son rythme, et on fait plus facilement des rencontres, car on est plus ouvert aux autres. Lors d'un voyage seul(e) au Mexique, je me suis fait des amis que j'ai encore aujourd'hui.",
"Certes, la solitude peut parfois peser, surtout le soir ou quand on est malade. Il est vrai aussi que certaines activités coûtent plus cher pour une seule personne.",
"En définitive, chacun doit voyager comme il le sent, mais je conseillerais à tout le monde d'essayer au moins une fois de partir seul."],
["voyager seul(e) | to travel alone","en solitaire | solo","rassurant(e) | reassuring","partager les frais | to split costs","la sécurité | safety","une préoccupation | concern","un itinéraire | itinerary","le rythme | pace","la solitude | loneliness","peser | to weigh on"],
["Voyager à plusieurs est rassurant.","Voyager seul donne de la liberté.","On fait plus de rencontres seul.","La solitude peut peser.","Il faut essayer au moins une fois."],
["Pronom démonstratif « ceux qui » | Je comprends ceux qui n'aiment pas partir seuls.","Car (cause) | …car on est plus ouvert aux autres.","Pronom relatif « que » | …des amis que j'ai encore aujourd'hui.","Conditionnel | Je conseillerais à tout le monde d'essayer."])

add(187, [
"Au Canada, on voit un intérêt croissant pour les déplacements en train et en bus, alors que l'avion et la voiture ont longtemps dominé. Comment expliquer ce phénomène ?",
"Selon moi, cet intérêt s'explique surtout par des raisons écologiques, économiques et pratiques.",
"D'abord, de plus en plus de gens sont conscients de l'impact de l'avion sur le climat. Prendre le train entre Montréal et Toronto, par exemple, pollue beaucoup moins, si bien que beaucoup de voyageurs choisissent ce moyen pour réduire leur empreinte carbone.",
"Ensuite, le train et le bus sont souvent moins chers et plus confortables qu'on ne le pense. On peut travailler, lire ou regarder le paysage, et on arrive directement au centre-ville, sans les contrôles de sécurité de l'aéroport.",
"Certes, au Canada, les distances sont immenses, et pour traverser le pays, l'avion reste souvent indispensable. Il est vrai aussi que le réseau ferroviaire est moins développé qu'en Europe. C'est pourquoi il faudrait investir davantage dans le train.",
"En somme, l'intérêt pour le train et le bus montre que les voyageurs veulent concilier écologie, économie et confort, et c'est une tendance encourageante."],
["un déplacement | trip","le train | train","l'autocar | coach","l'empreinte carbone | carbon footprint","conscient(e) | aware","le paysage | scenery","le contrôle de sécurité | security check","le réseau ferroviaire | rail network","immense | vast","une tendance | trend"],
["Le train pollue moins que l'avion.","On peut travailler dans le train.","On arrive en centre-ville.","Les distances sont immenses au Canada.","Il faut investir dans le train."],
["Alors que (opposition) | …alors que l'avion et la voiture ont longtemps dominé.","Si bien que | …si bien que beaucoup choisissent le train.","Comparatif + ne explétif | …plus confortables qu'on ne le pense.","Il faudrait + infinitif | Il faudrait investir davantage dans le train."])

add(188, [
"Chaque année, de nombreuses personnes participent à des actions humanitaires, en France, au Canada ou à l'étranger. Mais pour quelles raisons font-elles ce choix ?",
"Selon moi, les principales motivations sont le désir d'aider, la recherche de sens et l'envie de découvrir d'autres réalités.",
"D'abord, beaucoup de gens sont touchés par la souffrance des autres. Après une catastrophe naturelle ou une guerre, ils ressentent le besoin d'agir concrètement, en donnant de leur temps ou de leurs compétences, par exemple comme médecin ou ingénieur.",
"Ensuite, l'action humanitaire donne du sens à la vie. Ce qui motive certaines personnes, c'est le sentiment d'être utile, que leur travail quotidien ne leur apporte pas toujours.",
"Certes, certains participent aussi pour des raisons plus personnelles : voyager, vivre une aventure ou enrichir leur CV. Bien que ces motivations soient moins altruistes, elles ne sont pas forcément critiquables si l'aide apportée est réelle.",
"En définitive, quelles que soient les raisons, l'action humanitaire est précieuse, à condition qu'elle réponde vraiment aux besoins des populations aidées."],
["une action humanitaire | humanitarian work","la souffrance | suffering","une catastrophe naturelle | natural disaster","agir | to act","les compétences | skills","donner du sens | to give meaning","le sentiment d'être utile | feeling useful","altruiste | selfless","critiquable | open to criticism","les besoins | needs"],
["Beaucoup veulent aider concrètement.","L'humanitaire donne du sens.","Certains cherchent aussi l'aventure.","L'aide doit répondre aux besoins réels.","Chaque compétence peut servir."],
["Gérondif | …en donnant de leur temps.","Mise en relief | Ce qui motive certaines personnes, c'est le sentiment d'être utile.","Bien que + subjonctif | Bien que ces motivations soient moins altruistes, elles ne sont pas critiquables.","Quel(le)s que soient | Quelles que soient les raisons, l'action humanitaire est précieuse."])

add(189, [
"Avec les plats préparés, la livraison à domicile et le manque de temps, on peut se demander si les gens cuisinent encore beaucoup aujourd'hui.",
"Pour ma part, je pense qu'ils cuisinent moins au quotidien, mais que la cuisine reste une passion pour beaucoup.",
"D'abord, le rythme de vie moderne laisse peu de temps pour cuisiner. Quand les deux parents travaillent et rentrent tard, il est tentant d'acheter un plat tout prêt ou de commander par une application.",
"Ensuite, on observe un véritable retour à la cuisine maison. Les émissions culinaires, les recettes sur Internet et les cours de cuisine sont très populaires, si bien que beaucoup de jeunes apprennent à cuisiner par plaisir. Pendant la pandémie, de nombreuses personnes ont même redécouvert le plaisir de faire leur pain.",
"Certes, cette passion se manifeste surtout le week-end ou lors d'occasions spéciales. En semaine, la plupart des gens choisissent encore la rapidité.",
"En somme, les gens cuisinent moins par obligation, mais davantage par plaisir ; il faudrait que l'école apprenne aux enfants à cuisiner pour qu'ils mangent mieux."],
["cuisiner | to cook","un plat préparé | ready meal","la livraison à domicile | home delivery","le rythme de vie | pace of life","tout prêt | ready-made","la cuisine maison | home cooking","une émission culinaire | cooking show","une recette | recipe","par plaisir | for fun","redécouvrir | to rediscover"],
["Le manque de temps limite la cuisine.","La cuisine maison revient à la mode.","Les jeunes apprennent sur Internet.","On cuisine surtout le week-end.","Cuisiner aide à mieux manger."],
["Quand + présent | Quand les deux parents travaillent, il est tentant d'acheter un plat tout prêt.","Si bien que | …si bien que beaucoup de jeunes apprennent à cuisiner.","Plus-que-parfait / passé composé | De nombreuses personnes ont redécouvert le plaisir de faire leur pain.","Pour que + subjonctif | …pour qu'ils mangent mieux."])

add(190, [
"Internet est devenu notre principale source d'information. Mais peut-on vraiment faire confiance à ce qu'on y trouve ?",
"Pour ma part, j'ai une confiance limitée : tout dépend de la source.",
"D'abord, Internet contient des informations de très grande qualité. Les sites des grands médias, des universités ou des institutions publiques sont généralement fiables, et je les consulte souvent pour mes démarches au Canada.",
"Ensuite, n'importe qui peut publier n'importe quoi. Les fausses informations circulent très vite sur les réseaux sociaux, si bien qu'il est parfois difficile de distinguer le vrai du faux. Une rumeur peut être partagée des milliers de fois avant d'être démentie.",
"Certes, il existe des outils pour vérifier les informations, comme les sites de vérification des faits. Il n'en reste pas moins que cela demande du temps et un esprit critique que tout le monde n'a pas.",
"En définitive, je fais confiance à Internet avec prudence : il faudrait toujours vérifier la source et croiser les informations avant d'y croire."],
["faire confiance | to trust","une source | source","fiable | reliable","une institution publique | public body","publier | to publish","une fausse information | fake news","une rumeur | rumour","démentir | to deny","la vérification des faits | fact-checking","croiser les informations | to cross-check"],
["Tout dépend de la source.","Les fausses nouvelles circulent vite.","Il faut vérifier avant de partager.","Certains sites sont très fiables.","L'esprit critique est essentiel."],
["Pronom « y » | …ce qu'on y trouve.","Si bien que | …si bien qu'il est difficile de distinguer le vrai du faux.","Avant de + infinitif passif | …avant d'être démentie.","Il faudrait + infinitif | Il faudrait toujours vérifier la source."])

add(191, [
"Quitter son pays pour s'installer ailleurs est une décision importante. On dit souvent que cela demande du courage ; je suis bien placé(e) pour en parler.",
"Pour ma part, je suis tout à fait d'accord : partir vivre à l'étranger demande beaucoup de courage.",
"D'abord, il faut accepter de quitter sa famille, ses amis et tous ses repères. On sait qu'on ratera des anniversaires, des mariages, et parfois des moments difficiles où l'on aurait voulu être présent.",
"Ensuite, il faut recommencer presque à zéro : apprendre une nouvelle langue, chercher un logement, trouver un emploi, souvent moins qualifié au début. Affronter l'hiver canadien pour la première fois demande aussi une certaine dose de courage !",
"Certes, pour certaines personnes, partir est plutôt une nécessité qu'un choix, à cause de la guerre ou de la pauvreté. Il est vrai aussi que certains jeunes partent avec enthousiasme, comme pour une aventure. Mais même dans ces cas, le départ reste une épreuve.",
"En somme, quitter son pays demande du courage, de la patience et de la persévérance, et il faudrait que les sociétés d'accueil le reconnaissent davantage."],
["quitter son pays | to leave one's country","le courage | courage","les repères | familiar landmarks","rater | to miss","recommencer à zéro | to start from scratch","affronter | to face","une nécessité | necessity","l'enthousiasme | enthusiasm","une épreuve | ordeal","la persévérance | perseverance"],
["Partir demande du courage.","On laisse sa famille derrière soi.","Il faut tout recommencer.","Certains partent par nécessité.","La persévérance est indispensable."],
["Conditionnel passé | …des moments où l'on aurait voulu être présent.","Futur | On sait qu'on ratera des anniversaires.","Infinitif sujet | Affronter l'hiver canadien demande du courage.","Il faudrait que + subjonctif | Il faudrait que les sociétés d'accueil le reconnaissent."])

add(192, [
"La mixité sociale à l'école consiste à faire étudier ensemble des enfants venant de milieux et de cultures différents. La question est de savoir si elle développe la tolérance.",
"Pour ma part, je suis convaincu(e) qu'elle aide beaucoup, à condition qu'elle soit accompagnée par les enseignants.",
"D'abord, en côtoyant des camarades différents dès l'enfance, les élèves apprennent que la diversité est normale. Un enfant qui a un ami musulman, juif ou autochtone aura moins de préjugés en grandissant.",
"Ensuite, la mixité permet de découvrir d'autres façons de vivre, d'autres langues et d'autres traditions. Dans l'école de mon fils à Montréal, on célèbre les fêtes de plusieurs cultures, ce qui enrichit tous les élèves.",
"Certes, la mixité ne suffit pas toujours : des conflits ou des groupes séparés peuvent apparaître si personne n'encourage le dialogue. Il est vrai aussi que certains parents préfèrent des écoles plus homogènes.",
"En définitive, la mixité sociale est un excellent moyen de développer la tolérance, mais il faudrait que l'école organise des activités qui favorisent vraiment les échanges."],
["la mixité sociale | social mix","un milieu | background","la tolérance | tolerance","côtoyer | to mix with","un camarade | classmate","la diversité | diversity","un préjugé | prejudice","homogène | uniform","le dialogue | dialogue","favoriser | to encourage"],
["La mixité apprend la diversité.","Les enfants ont moins de préjugés.","On découvre d'autres cultures.","Les enseignants doivent accompagner.","Il faut encourager les échanges."],
["Gérondif | En côtoyant des camarades différents, les élèves apprennent la diversité.","Futur | Un enfant qui a un ami différent aura moins de préjugés.","Si + présent | …si personne n'encourage le dialogue.","Il faudrait que + subjonctif | Il faudrait que l'école organise des activités."])

add(193, [
"On dit souvent qu'il est difficile de changer ses habitudes alimentaires une fois adulte. Pourtant, beaucoup de personnes y parviennent.",
"Pour ma part, je pense que c'est possible, mais que cela demande de la motivation et du temps.",
"D'abord, nos habitudes alimentaires sont liées à notre enfance, à notre culture et à nos émotions. On a tendance à manger ce qu'on a toujours mangé, si bien que changer peut sembler difficile au début.",
"Ensuite, la vie nous offre souvent des occasions de changer : un problème de santé, la naissance d'un enfant ou, comme pour moi, une installation dans un nouveau pays. Depuis que je vis au Canada, j'ai découvert de nouveaux aliments et j'ai changé certaines habitudes.",
"Certes, les changements trop brutaux sont rarement durables. Il vaut mieux procéder petit à petit, par exemple en ajoutant un légume par repas, plutôt que de tout changer d'un coup.",
"En somme, on peut modifier ses habitudes alimentaires à tout âge, à condition d'y aller progressivement et de trouver du plaisir dans ces nouveaux choix."],
["les habitudes alimentaires | eating habits","parvenir à | to manage to","avoir tendance à | to tend to","une occasion | opportunity","une installation | move","un aliment | food","brutal(e) | sudden","durable | lasting","petit à petit | little by little","progressivement | gradually"],
["Nos habitudes viennent de l'enfance.","Un événement peut pousser au changement.","Il faut changer petit à petit.","Le plaisir aide à continuer.","On peut changer à tout âge."],
["Si bien que | …si bien que changer peut sembler difficile.","Depuis que + indicatif | Depuis que je vis au Canada, j'ai découvert de nouveaux aliments.","Il vaut mieux … plutôt que de | Il vaut mieux procéder petit à petit plutôt que de tout changer.","À condition de + infinitif | …à condition d'y aller progressivement."])

add(194, [
"La diversité dans les écoles est une réalité dans de nombreux pays, notamment au Canada. La question est de savoir si elle favorise l'épanouissement de tous les élèves.",
"Pour ma part, je suis plutôt d'accord : la diversité est une richesse pour tous, à condition que chaque élève reçoive le soutien dont il a besoin.",
"D'abord, la diversité prépare les élèves au monde réel. Dans leur vie professionnelle, ils travailleront avec des gens de toutes origines ; apprendre à le faire dès l'école est un grand avantage.",
"Ensuite, les élèves apprennent les uns des autres. Un enfant qui découvre la langue, la cuisine ou les fêtes d'un camarade élargit sa vision du monde et développe sa curiosité.",
"Certes, la diversité peut aussi créer des difficultés, par exemple pour des élèves qui ne maîtrisent pas encore la langue ou qui se sentent différents. Si l'école ne les accompagne pas, ils risquent de se sentir isolés.",
"En définitive, la diversité favorise l'épanouissement de tous, pourvu que l'école offre des classes d'accueil, du soutien et un climat de respect."],
["la diversité | diversity","l'épanouissement | fulfilment","une richesse | asset","le soutien | support","une origine | background","élargir | to broaden","la curiosité | curiosity","maîtriser | to master","une classe d'accueil | welcome class","un climat de respect | respectful atmosphere"],
["La diversité prépare au monde réel.","Les élèves apprennent les uns des autres.","Certains élèves ont besoin de soutien.","L'école doit accompagner chacun.","Le respect est essentiel."],
["À condition que + subjonctif | …à condition que chaque élève reçoive le soutien.","Pronom relatif « dont » | …le soutien dont il a besoin.","Futur | Ils travailleront avec des gens de toutes origines.","Pourvu que + subjonctif | …pourvu que l'école offre du soutien."])

add(195, [
"Avec Internet et les applications d'actualité, il est très facile de s'informer chaque jour. Mais est-ce nécessaire pour mieux comprendre le monde ?",
"Pour ma part, je pense qu'il est utile de s'informer régulièrement, mais pas forcément chaque jour, et surtout pas n'importe comment.",
"D'abord, suivre l'actualité permet de comprendre les grands enjeux : l'économie, le climat, la politique. Cela aide à prendre des décisions éclairées, par exemple au moment de voter.",
"Ensuite, s'informer en permanence peut devenir épuisant. Les mauvaises nouvelles s'enchaînent, si bien que certaines personnes finissent par être anxieuses. De plus, l'information quotidienne est souvent superficielle et ne permet pas de vraiment comprendre.",
"Certes, certaines professions, comme les journalistes ou les enseignants, doivent suivre l'actualité de près. Néanmoins, pour la plupart des gens, lire un bon article de fond par semaine apprend plus que des dizaines de titres rapides.",
"En somme, pour comprendre le monde, la qualité de l'information compte plus que la quantité : il vaut mieux s'informer moins souvent, mais mieux."],
["s'informer | to keep informed","l'actualité | news","un enjeu | issue","une décision éclairée | informed decision","épuisant(e) | exhausting","s'enchaîner | to follow one another","anxieux / anxieuse | anxious","superficiel(le) | shallow","un article de fond | in-depth article","un titre | headline"],
["S'informer aide à comprendre les enjeux.","Trop d'informations rend anxieux.","La qualité compte plus que la quantité.","Les articles de fond sont plus utiles.","Il faut s'informer intelligemment."],
["Si bien que | …si bien que certaines personnes finissent par être anxieuses.","De plus | De plus, l'information quotidienne est souvent superficielle.","Comparatif | Un bon article apprend plus que des dizaines de titres.","Il vaut mieux | Il vaut mieux s'informer moins souvent, mais mieux."])

add(196, [
"Les réseaux sociaux occupent une grande partie de notre temps libre. On entend souvent dire qu'ils nous font perdre du temps.",
"Pour ma part, je suis plutôt d'accord, même s'ils peuvent aussi être utiles quand on les utilise intelligemment.",
"D'abord, les réseaux sociaux sont conçus pour capter notre attention. Les vidéos s'enchaînent automatiquement et les notifications nous rappellent sans cesse, si bien qu'on passe souvent des heures à faire défiler des contenus sans intérêt.",
"Ensuite, ce temps est pris sur d'autres activités plus enrichissantes : lire, dormir, faire du sport ou voir ses amis. Beaucoup de gens disent qu'ils n'ont pas le temps, alors qu'ils passent trois heures par jour sur leur téléphone.",
"Certes, les réseaux sociaux permettent aussi de garder contact, de s'informer, d'apprendre — je suis par exemple des comptes pour pratiquer le français — ou de trouver un emploi. Bien utilisés, ils ne sont donc pas une perte de temps.",
"En définitive, les réseaux sociaux font perdre du temps quand on les utilise sans but ; il faudrait que chacun fixe des limites et choisisse ce qu'il veut vraiment y faire."],
["les réseaux sociaux | social media","perdre du temps | to waste time","capter l'attention | to grab attention","s'enchaîner | to follow one another","faire défiler | to scroll","un contenu | content","enrichissant(e) | enriching","un compte | account","un but | purpose","fixer des limites | to set limits"],
["Les réseaux sociaux captent notre attention.","On fait défiler sans s'en rendre compte.","On peut aussi y apprendre.","Il faut utiliser les réseaux avec un but.","Fixer des limites aide beaucoup."],
["Si bien que | …si bien qu'on passe des heures à faire défiler.","Alors que (opposition) | …alors qu'ils passent trois heures par jour sur leur téléphone.","Participe passé | Bien utilisés, ils ne sont pas une perte de temps.","Il faudrait que + subjonctif | Il faudrait que chacun fixe des limites."])

# ---- Batch 11 (6 Dec 2026): questions 197–218 ----
M['209'] = M['103']   # same subject as #103 (kindness)
M['211'] = M['75']    # same subject as #75 (books useless)

add(197, [
"On entend souvent dire qu'il faudrait travailler moins pour profiter davantage de la vie. Cette idée gagne du terrain, surtout depuis la pandémie.",
"Pour ma part, je suis plutôt d'accord, même si travailler moins n'est pas possible pour tout le monde.",
"D'abord, le temps libre permet de s'occuper de sa santé, de sa famille et de ses passions. Quelqu'un qui travaille soixante heures par semaine n'a souvent plus l'énergie de faire du sport ou de voir ses amis.",
"Ensuite, plusieurs entreprises qui ont testé la semaine de quatre jours ont constaté que leurs employés étaient plus motivés et aussi productifs. Travailler moins ne veut donc pas forcément dire produire moins.",
"Certes, pour beaucoup de familles, réduire son temps de travail signifie gagner moins d'argent, ce qui n'est pas envisageable quand on a du mal à payer son loyer. Il est vrai aussi que certaines personnes trouvent leur épanouissement dans un travail passionnant.",
"En somme, travailler moins peut aider à mieux profiter de la vie, mais il faudrait que les salaires permettent de vivre dignement avec un temps de travail raisonnable."],
["profiter de la vie | to enjoy life","le temps libre | free time","une passion | hobby","la semaine de quatre jours | four-day week","productif / productive | productive","réduire | to reduce","envisageable | conceivable","le loyer | rent","l'épanouissement | fulfilment","vivre dignement | to live decently"],
["Le temps libre est précieux.","La semaine de quatre jours donne de bons résultats.","Tout le monde ne peut pas travailler moins.","Certains aiment beaucoup leur travail.","Il faut un salaire juste."],
["Relatif « qui » | Quelqu'un qui travaille soixante heures n'a plus d'énergie.","Ne … pas forcément | Travailler moins ne veut pas forcément dire produire moins.","Relatif « ce qui » | …ce qui n'est pas envisageable.","Il faudrait que + subjonctif | Il faudrait que les salaires permettent de vivre dignement."])

add(198, [
"Le télétravail s'est fortement développé depuis la pandémie. La question est de savoir s'il représente un progrès pour tous.",
"Pour ma part, je pense que c'est un progrès pour beaucoup de travailleurs, mais pas pour tout le monde.",
"D'abord, le télétravail permet de gagner beaucoup de temps et d'argent en évitant les trajets. Il offre aussi plus de flexibilité, ce qui aide à concilier vie professionnelle et vie familiale. Pour ma part, travailler deux jours par semaine à la maison me permet d'aller chercher mes enfants à l'école.",
"Ensuite, il réduit la pollution liée aux déplacements et permet à certaines personnes de vivre loin des grandes villes, où les logements sont moins chers.",
"Certes, le télétravail n'est pas possible dans tous les métiers : un infirmier, un caissier ou un ouvrier ne peut pas travailler de chez lui. De plus, certains télétravailleurs se sentent isolés et ont du mal à séparer travail et vie privée.",
"En définitive, le télétravail est un progrès, à condition qu'il reste un choix et qu'il soit combiné à des journées au bureau pour garder le lien avec l'équipe."],
["le télétravail | remote work","un trajet | commute","la flexibilité | flexibility","concilier | to balance","la pollution | pollution","un déplacement | journey","un caissier | cashier","un ouvrier | worker","isolé(e) | isolated","le lien avec l'équipe | team connection"],
["On gagne du temps sans trajets.","Le télétravail aide à concilier travail et famille.","Il n'est pas possible dans tous les métiers.","On peut se sentir isolé.","Le mode hybride est un bon compromis."],
["Gérondif | …en évitant les trajets.","Pronom relatif « où » | …loin des grandes villes, où les logements sont moins chers.","De plus | De plus, certains télétravailleurs se sentent isolés.","À condition que + subjonctif | …à condition qu'il reste un choix."])

add(199, [
"Les célébrités ont une grande influence sur le public. Certains pensent qu'elles devraient davantage participer à la vie publique, en défendant des causes ou en s'engageant dans la société.",
"Pour ma part, je pense qu'elles peuvent jouer un rôle utile, à condition de bien connaître les sujets dont elles parlent.",
"D'abord, une célébrité peut attirer l'attention sur des causes importantes. Quand un acteur célèbre parle de santé mentale ou du climat, des millions de personnes l'écoutent, ce qui peut faire évoluer les mentalités.",
"Ensuite, les célébrités peuvent mobiliser beaucoup d'argent pour des associations, grâce à des concerts ou des campagnes de dons. Leur notoriété devient alors un outil au service des autres.",
"Certes, certaines célébrités s'expriment sur des sujets qu'elles ne maîtrisent pas, ce qui peut diffuser des idées fausses. Il est vrai aussi que leur engagement est parfois motivé par leur image plutôt que par une conviction sincère.",
"En somme, les célébrités peuvent participer à la vie publique de façon positive, mais il faudrait que le public garde son esprit critique face à leurs prises de position."],
["une célébrité | celebrity","la vie publique | public life","défendre une cause | to champion a cause","s'engager | to get involved","la santé mentale | mental health","les mentalités | attitudes","mobiliser | to raise","une campagne de dons | fundraising campaign","la notoriété | fame","une prise de position | public stance"],
["Les célébrités ont une grande influence.","Elles peuvent défendre de belles causes.","Elles doivent connaître leurs sujets.","Leur engagement est parfois intéressé.","Il faut garder son esprit critique."],
["À condition de + infinitif | …à condition de bien connaître les sujets.","Pronom relatif « dont » | …les sujets dont elles parlent.","Quand + présent | Quand un acteur parle du climat, des millions de personnes l'écoutent.","Il faudrait que + subjonctif | Il faudrait que le public garde son esprit critique."])

add(200, [
"L'anglais est souvent présenté comme la langue internationale du voyage. Mais est-il vraiment indispensable de le parler pour voyager à l'étranger ?",
"Pour ma part, je pense que l'anglais est très utile, mais pas indispensable.",
"D'abord, il est vrai que l'anglais permet de se débrouiller dans la plupart des aéroports, des hôtels et des sites touristiques du monde. Pour réserver une chambre ou demander son chemin, c'est souvent la langue la plus pratique.",
"Ensuite, dans de nombreux pays, les habitants parlent peu l'anglais, surtout en dehors des grandes villes. En Amérique latine ou dans certaines régions d'Asie, quelques mots d'espagnol ou de la langue locale sont bien plus utiles. Aujourd'hui, les applications de traduction aident aussi beaucoup.",
"Certes, ne pas parler anglais peut créer des situations stressantes, par exemple en cas de problème de santé. Il n'en reste pas moins que les gestes, le sourire et quelques mots appris dans la langue du pays ouvrent souvent plus de portes.",
"En définitive, l'anglais est un atout pour voyager, mais il vaut mieux faire l'effort d'apprendre quelques mots de la langue locale, ce qui montre du respect envers les habitants."],
["l'anglais | English","une langue internationale | international language","se débrouiller | to get by","demander son chemin | to ask for directions","un habitant | local","une application de traduction | translation app","stressant(e) | stressful","un geste | gesture","un atout | asset","le respect | respect"],
["L'anglais est utile dans les lieux touristiques.","Beaucoup de gens ne parlent pas anglais.","Les applications de traduction aident.","Quelques mots locaux ouvrent des portes.","Parler la langue locale montre du respect."],
["Superlatif | …c'est souvent la langue la plus pratique.","Comparatif | Quelques mots d'espagnol sont bien plus utiles.","Il n'en reste pas moins que | Il n'en reste pas moins que le sourire ouvre des portes.","Relatif « ce qui » | …ce qui montre du respect envers les habitants."])

add(201, [
"Dans de nombreux pays, les programmes scolaires donnent la priorité aux mathématiques, aux sciences et à la langue. Faut-il accorder plus de place à la musique, au théâtre ou au dessin ?",
"Pour ma part, je suis tout à fait d'accord : les activités artistiques méritent une place plus importante à l'école.",
"D'abord, l'art développe des qualités indispensables : la créativité, la confiance en soi et la capacité à exprimer ses émotions. Un élève timide qui joue dans une pièce de théâtre apprend à prendre la parole devant les autres.",
"Ensuite, les activités artistiques motivent beaucoup d'élèves qui ont du mal avec les matières traditionnelles. En se sentant doués dans un domaine, ils reprennent confiance, si bien que leurs résultats s'améliorent parfois dans les autres matières.",
"Certes, le temps scolaire est limité, et il ne faut pas négliger les matières de base. Il est vrai aussi que les écoles manquent souvent de moyens pour acheter des instruments ou du matériel.",
"En somme, il faudrait que l'école trouve un meilleur équilibre, car former des élèves créatifs est aussi important que former des élèves performants."],
["un programme scolaire | curriculum","une activité artistique | arts activity","la créativité | creativity","la confiance en soi | self-confidence","exprimer ses émotions | to express emotions","prendre la parole | to speak up","une matière | subject","doué(e) | gifted","négliger | to neglect","les moyens | resources"],
["L'art développe la créativité.","Le théâtre donne confiance.","Certains élèves se révèlent dans l'art.","Les matières de base restent importantes.","Les écoles manquent de moyens."],
["Gérondif | En se sentant doués, ils reprennent confiance.","Si bien que | …si bien que leurs résultats s'améliorent.","Il est vrai aussi que | Il est vrai aussi que les écoles manquent de moyens.","Il faudrait que + subjonctif | Il faudrait que l'école trouve un meilleur équilibre."])

add(202, [
"Les écoles organisent souvent des sorties au musée, au zoo ou dans des galeries d'art. La question est de savoir si ces sorties sont vraiment bénéfiques pour les enfants.",
"Pour ma part, je suis convaincu(e) qu'elles sont très bénéfiques, à condition qu'elles soient bien préparées.",
"D'abord, voir les choses en vrai marque beaucoup plus les enfants qu'un livre ou une vidéo. Observer un squelette de dinosaure au musée ou un ours au zoo rend l'apprentissage concret et inoubliable.",
"Ensuite, ces sorties permettent à tous les enfants d'accéder à la culture. Certains élèves ne vont jamais au musée avec leurs parents, faute de temps ou d'argent. Pour eux, la sortie scolaire est une occasion unique de découvrir ces lieux.",
"Certes, ces sorties coûtent de l'argent et demandent beaucoup d'organisation. Il arrive aussi que les enfants les vivent comme une simple récréation s'il n'y a pas d'activités prévues avant et après.",
"En définitive, les sorties pédagogiques sont un excellent outil d'apprentissage, et il faudrait que les écoles disposent de budgets suffisants pour en organiser régulièrement."],
["une sortie pédagogique | school trip","un musée | museum","une galerie d'art | art gallery","en vrai | in real life","un squelette | skeleton","concret / concrète | concrete","inoubliable | unforgettable","accéder à la culture | to access culture","faute de | for lack of","la récréation | playtime"],
["Voir en vrai marque les enfants.","Les sorties rendent l'apprentissage concret.","Elles donnent accès à la culture.","Elles doivent être bien préparées.","Les écoles ont besoin de budgets."],
["À condition que + subjonctif | …à condition qu'elles soient bien préparées.","Infinitif sujet | Observer un dinosaure rend l'apprentissage concret.","Il arrive que + subjonctif | Il arrive que les enfants les vivent comme une récréation.","Il faudrait que + subjonctif | Il faudrait que les écoles disposent de budgets."])

add(203, [
"On entend parfois dire que les métiers artistiques, comme le cinéma, la musique ou la peinture, ne sont pas des métiers sérieux. Cette idée me semble injuste.",
"Pour ma part, je ne suis pas d'accord : ce sont des métiers exigeants, qui demandent du talent et énormément de travail.",
"D'abord, devenir musicien ou acteur demande des années de formation et d'entraînement. Un pianiste professionnel répète plusieurs heures par jour depuis son enfance. C'est un engagement au moins aussi important que pour beaucoup d'autres professions.",
"Ensuite, les métiers artistiques ont une grande utilité sociale et économique. Le cinéma, la musique et les festivals créent des milliers d'emplois et attirent des touristes. Au Québec, la culture est même un élément central de l'identité.",
"Certes, il est vrai que ces métiers sont souvent précaires : les revenus sont irréguliers, et peu d'artistes vivent bien de leur art. C'est sans doute pour cette raison que certains parents les considèrent comme peu sérieux.",
"En somme, les métiers artistiques sont des métiers à part entière ; il faudrait mieux les soutenir pour que les artistes puissent vivre de leur travail."],
["un métier artistique | artistic career","exigeant(e) | demanding","le talent | talent","la formation | training","répéter | to rehearse","un engagement | commitment","l'utilité sociale | social value","l'identité | identity","précaire | insecure","à part entière | in its own right"],
["Les artistes travaillent énormément.","L'art crée des emplois.","La culture fait partie de l'identité.","Ces métiers sont souvent précaires.","Il faut soutenir les artistes."],
["Relatif « qui » | …des métiers exigeants, qui demandent du talent.","Comparatif | …un engagement au moins aussi important que pour d'autres professions.","Mise en relief | C'est sans doute pour cette raison que certains parents les considèrent peu sérieux.","Pour que + subjonctif | …pour que les artistes puissent vivre de leur travail."])

add(204, [
"On dit souvent que les personnes âgées sont sages et donnent de bons conseils. Mais est-ce toujours le cas ?",
"Pour ma part, je pense que leurs conseils sont souvent précieux, mais pas toujours adaptés au monde d'aujourd'hui.",
"D'abord, les personnes âgées ont une grande expérience de la vie. Elles ont traversé des difficultés, fait des erreurs et appris de celles-ci. Quand j'ai hésité à quitter mon pays, c'est ma grand-mère qui m'a donné les conseils les plus sages.",
"Ensuite, elles ont souvent du recul. Elles savent que certains problèmes, qui nous paraissent énormes, ne sont pas si graves avec le temps.",
"Certes, le monde change très vite, et certains conseils ne correspondent plus à la réalité actuelle, notamment sur le travail, la technologie ou les relations. Il est vrai aussi que l'âge ne garantit pas la sagesse : certaines personnes âgées ont des idées très arrêtées.",
"En définitive, il est toujours utile d'écouter les personnes âgées, mais il faudrait garder son esprit critique et adapter leurs conseils à sa propre situation."],
["une personne âgée | elderly person","la sagesse | wisdom","un conseil | advice","l'expérience de la vie | life experience","traverser | to go through","le recul | perspective","adapté(e) | suitable","la réalité actuelle | today's reality","une idée arrêtée | fixed idea","l'esprit critique | critical thinking"],
["Les personnes âgées ont de l'expérience.","Elles ont du recul.","Le monde change vite.","L'âge ne garantit pas la sagesse.","Il faut adapter les conseils."],
["Pronom « celles-ci » | …et appris de celles-ci.","Mise en relief | C'est ma grand-mère qui m'a donné les conseils les plus sages.","Relatif « qui » | …certains problèmes, qui nous paraissent énormes.","Il faudrait + infinitif | Il faudrait garder son esprit critique."])

add(205, [
"« L'argent ne fait pas le bonheur », dit le proverbe. Pourtant, beaucoup de gens rêvent de gagner à la loterie. Qu'en est-il vraiment ?",
"Pour ma part, je pense que l'argent contribue au bonheur jusqu'à un certain point, mais qu'il ne suffit pas.",
"D'abord, l'argent permet de satisfaire les besoins essentiels : se loger, se nourrir, se soigner. Sans lui, on vit dans l'inquiétude permanente, ce qui rend le bonheur très difficile. Il apporte aussi une certaine liberté, comme celle de voyager ou de choisir son travail.",
"Ensuite, au-delà d'un certain niveau de confort, l'argent n'apporte plus beaucoup plus de bonheur. Les gens les plus heureux sont souvent ceux qui ont de bonnes relations, une bonne santé et un sens à leur vie.",
"Certes, il est facile de dire que l'argent ne fait pas le bonheur quand on n'en manque pas. Pour une famille qui vit dans la pauvreté, un peu plus d'argent change réellement la vie.",
"En somme, l'argent ne fait pas le bonheur, mais il y contribue ; l'essentiel est d'en avoir assez pour vivre sereinement et de ne pas sacrifier l'essentiel pour en gagner toujours plus."],
["le bonheur | happiness","un proverbe | proverb","les besoins essentiels | basic needs","se soigner | to get medical care","l'inquiétude | worry","la liberté | freedom","au-delà de | beyond","le confort | comfort","la pauvreté | poverty","sacrifier | to sacrifice"],
["L'argent satisfait les besoins essentiels.","Il apporte une certaine liberté.","Les relations comptent plus.","La pauvreté rend la vie difficile.","Il ne faut pas tout sacrifier pour l'argent."],
["Relatif « ce qui » | …ce qui rend le bonheur très difficile.","Pronom démonstratif « celle de » | …comme celle de voyager.","Pronom démonstratif « ceux qui » | …ceux qui ont de bonnes relations.","Pronom « y » | …mais il y contribue."])

add(206, [
"La question de savoir qui doit aider les personnes en difficulté, l'État ou les citoyens, revient souvent dans les débats de société.",
"Pour ma part, je pense que l'État doit jouer le rôle principal, mais que les citoyens ont aussi une responsabilité.",
"D'abord, l'État a les moyens d'agir à grande échelle. Grâce aux impôts, il peut financer les aides sociales, le logement social et les soins de santé. Aucune association ne pourrait remplacer ce système.",
"Ensuite, l'aide de l'État garantit une certaine égalité. Chaque personne a droit à la même protection, quelle que soit la générosité de ses voisins.",
"Certes, l'État ne peut pas tout faire. Les citoyens apportent ce que les institutions ne peuvent pas offrir : une présence humaine, de l'écoute, une aide rapide. Les bénévoles des banques alimentaires, par exemple, jouent un rôle essentiel.",
"En définitive, l'aide aux personnes en difficulté doit être partagée : il faudrait que l'État assure la base, et que les citoyens complètent par leur solidarité."],
["une personne en difficulté | person in need","l'État | the state","un citoyen | citizen","à grande échelle | on a large scale","les impôts | taxes","les aides sociales | social benefits","le logement social | social housing","l'égalité | equality","la générosité | generosity","la solidarité | solidarity"],
["L'État a plus de moyens.","Il garantit l'égalité.","Les citoyens apportent une présence humaine.","Les bénévoles sont essentiels.","L'aide doit être partagée."],
["Conditionnel | Aucune association ne pourrait remplacer ce système.","Quel que soit | …quelle que soit la générosité de ses voisins.","Relatif « ce que » | …ce que les institutions ne peuvent pas offrir.","Il faudrait que + subjonctif | Il faudrait que l'État assure la base."])

add(207, [
"De nombreuses personnes travaillent et étudient en même temps, que ce soit des étudiants ou des adultes en reconversion. On dit souvent que c'est très difficile.",
"Pour ma part, je suis d'accord : c'est difficile, mais c'est aussi très formateur quand on s'organise bien.",
"D'abord, concilier les deux demande beaucoup d'énergie. Après une journée de travail, il faut encore se concentrer pour suivre des cours ou réviser, si bien que la fatigue s'accumule. C'est ce que je vis en ce moment en préparant le TCF tout en travaillant.",
"Ensuite, le manque de temps peut nuire à la vie sociale et familiale. Les week-ends sont souvent consacrés aux devoirs, et il reste peu de temps pour se reposer.",
"Certes, cette expérience apporte aussi beaucoup : on apprend à gérer son temps, on devient plus discipliné, et on peut appliquer immédiatement ce qu'on apprend au travail. De plus, travailler permet de financer ses études sans s'endetter.",
"En somme, travailler et étudier en même temps est difficile, mais c'est possible, à condition d'être organisé et d'avoir un employeur compréhensif."],
["étudier | to study","concilier | to combine","une reconversion | career change","formateur / formatrice | educational","se concentrer | to concentrate","réviser | to revise","la fatigue | tiredness","gérer son temps | to manage one's time","discipliné(e) | disciplined","compréhensif / compréhensive | understanding"],
["Concilier travail et études fatigue.","On manque de temps libre.","On apprend à s'organiser.","On peut appliquer ce qu'on apprend.","Un employeur compréhensif aide."],
["Que ce soit … ou | …que ce soit des étudiants ou des adultes en reconversion.","Si bien que | …si bien que la fatigue s'accumule.","Tout en + participe | …en préparant le TCF tout en travaillant.","À condition de + infinitif | …à condition d'être organisé."])

add(208, [
"Le téléphone portable est très présent dans la vie des élèves. Faut-il pour autant l'interdire à l'école ?",
"Pour ma part, je suis favorable à son interdiction en classe, mais pas forcément dans toute l'école.",
"D'abord, le téléphone est une source de distraction énorme. Une notification suffit à faire perdre la concentration, si bien que les élèves apprennent moins bien. Plusieurs pays qui l'ont interdit en classe ont constaté de meilleurs résultats.",
"Ensuite, l'interdiction favorise les relations réelles entre élèves. Pendant la récréation, ils jouent et discutent au lieu de rester chacun devant son écran. Elle limite aussi le cyberharcèlement pendant les heures de cours.",
"Certes, le téléphone peut être un outil pédagogique, pour faire des recherches ou utiliser des applications éducatives. Il est vrai aussi que certains parents veulent pouvoir joindre leurs enfants en cas d'urgence.",
"En définitive, interdire le téléphone en classe me semble une bonne mesure, à condition que les enseignants puissent l'autoriser ponctuellement pour des activités pédagogiques."],
["interdire | to ban","une distraction | distraction","une notification | notification","la concentration | concentration","la récréation | recess","un écran | screen","le cyberharcèlement | cyberbullying","un outil pédagogique | teaching tool","joindre | to reach","ponctuellement | occasionally"],
["Le téléphone distrait les élèves.","Sans téléphone, les élèves se parlent.","L'interdiction limite le harcèlement.","Le téléphone peut servir en classe.","Les parents veulent pouvoir joindre leurs enfants."],
["Si bien que | …si bien que les élèves apprennent moins bien.","Au lieu de + infinitif | …au lieu de rester chacun devant son écran.","Il est vrai aussi que | Il est vrai aussi que certains parents veulent joindre leurs enfants.","À condition que + subjonctif | …à condition que les enseignants puissent l'autoriser."])

add(210, [
"On reproche souvent à la télévision d'abrutir les spectateurs. Pourtant, certains affirment qu'elle permet aussi de s'instruire.",
"Pour ma part, je pense que la télévision peut être un bon moyen d'apprendre, à condition de bien choisir ses programmes.",
"D'abord, il existe d'excellents documentaires sur l'histoire, la nature ou les sciences. Grâce à eux, on peut découvrir des pays lointains ou comprendre des phénomènes complexes de façon simple et visuelle.",
"Ensuite, la télévision peut aider à apprendre une langue. Regarder les nouvelles ou des séries québécoises m'a beaucoup aidé(e) à comprendre l'accent et les expressions d'ici.",
"Certes, une grande partie des programmes sont surtout du divertissement, comme la téléréalité ou les jeux, qui n'apportent pas grand-chose. De plus, regarder la télévision est une activité passive, qui ne remplace pas la lecture ou les échanges.",
"En somme, la télévision permet de s'instruire si on la regarde de façon sélective et active ; tout dépend de ce qu'on choisit de regarder."],
["s'instruire | to learn","abrutir | to dull the mind","un spectateur | viewer","un documentaire | documentary","lointain(e) | far-off","un phénomène | phenomenon","l'accent | accent","la téléréalité | reality TV","passif / passive | passive","sélectif / sélective | selective"],
["Les documentaires sont instructifs.","La télé aide à apprendre une langue.","La téléréalité n'apporte pas grand-chose.","Regarder la télé est passif.","Il faut bien choisir ses programmes."],
["À condition de + infinitif | …à condition de bien choisir ses programmes.","Infinitif sujet | Regarder les nouvelles m'a aidé(e) à comprendre l'accent.","Relatif « qui » | …la téléréalité, qui n'apporte pas grand-chose.","Relatif « ce que » | Tout dépend de ce qu'on choisit de regarder."])

add(212, [
"Beaucoup de familles ont un chat, un chien ou un autre animal à la maison. Avoir un animal domestique présente des avantages, mais aussi des contraintes.",
"Pour ma part, je trouve que c'est une très bonne chose, à condition d'être prêt à s'en occuper sérieusement.",
"D'abord, un animal apporte beaucoup d'affection et de joie. Il réduit le stress et la solitude, surtout pour les personnes qui vivent seules. Mon chat, par exemple, m'a beaucoup aidé(e) pendant mes premiers mois au Canada.",
"Ensuite, avoir un animal est éducatif pour les enfants. En le nourrissant et en le soignant, ils apprennent la responsabilité, la patience et le respect des êtres vivants.",
"Certes, un animal demande du temps, de l'argent et de l'organisation, notamment pendant les vacances. Il est vrai aussi que, dans un petit appartement, certains animaux peuvent être malheureux. Trop de gens adoptent sur un coup de tête puis abandonnent leur animal.",
"En définitive, avoir un animal est une belle expérience, mais il faudrait que chacun réfléchisse bien avant d'adopter, car c'est un engagement pour de nombreuses années."],
["un animal domestique | pet","une contrainte | constraint","l'affection | affection","la solitude | loneliness","nourrir | to feed","soigner | to care for","la responsabilité | responsibility","un être vivant | living being","sur un coup de tête | on a whim","un engagement | commitment"],
["Un animal apporte de la joie.","Il réduit le stress.","Les enfants apprennent la responsabilité.","Un animal demande du temps.","Il ne faut pas adopter sur un coup de tête."],
["À condition de + infinitif | …à condition d'être prêt à s'en occuper.","Gérondif | En le nourrissant, ils apprennent la responsabilité.","Il est vrai aussi que | Il est vrai aussi que certains animaux sont malheureux en appartement.","Il faudrait que + subjonctif | Il faudrait que chacun réfléchisse bien avant d'adopter."])

add(213, [
"Les médias en ligne sont devenus une source d'information majeure. Mais leurs informations sont-elles intéressantes ou sans intérêt ?",
"Pour ma part, je les trouve souvent intéressantes, mais d'une qualité très inégale.",
"D'abord, les médias en ligne permettent de suivre l'actualité en temps réel et d'accéder à une grande diversité de points de vue. On peut lire des journaux du monde entier, écouter des balados et regarder des reportages en quelques clics.",
"Ensuite, beaucoup de médias proposent des formats innovants : des vidéos explicatives, des cartes interactives ou des articles approfondis. Pour quelqu'un qui apprend le français, c'est aussi une ressource précieuse.",
"Certes, une partie des contenus est superficielle ou sensationnaliste. Certains sites publient des titres trompeurs pour attirer des clics, si bien que l'information perd en sérieux. Il faut aussi se méfier des fausses nouvelles.",
"En somme, les informations en ligne peuvent être très enrichissantes, à condition de choisir des médias fiables et de garder un esprit critique."],
["un média en ligne | online media outlet","en temps réel | in real time","un point de vue | viewpoint","un balado | podcast (Québec)","un reportage | report","innovant(e) | innovative","approfondi(e) | in-depth","sensationnaliste | sensationalist","un titre trompeur | misleading headline","se méfier de | to beware of"],
["On suit l'actualité en temps réel.","Il existe des formats innovants.","Certains contenus sont superficiels.","Il faut se méfier des titres trompeurs.","Il faut choisir des médias fiables."],
["Gérondif / en + nombre | …en quelques clics.","Pour quelqu'un qui + présent | Pour quelqu'un qui apprend le français, c'est une ressource précieuse.","Si bien que | …si bien que l'information perd en sérieux.","À condition de + infinitif | …à condition de choisir des médias fiables."])

add(214, [
"Que ce soit dans un nouveau pays, un nouveau travail ou une nouvelle école, s'intégrer dans un environnement inconnu n'est jamais simple. Comment y parvenir ?",
"Selon moi, trois attitudes sont essentielles : l'ouverture, la patience et la volonté d'apprendre.",
"D'abord, il faut aller vers les autres. Dire bonjour, poser des questions, accepter les invitations : ces petits gestes créent rapidement des liens. Quand je suis arrivé(e) dans mon entreprise, c'est en déjeunant avec mes collègues que je me suis senti(e) accepté(e).",
"Ensuite, il faut apprendre les codes du nouvel environnement : la langue, les habitudes, les règles implicites. En observant et en écoutant, on comprend peu à peu comment les choses fonctionnent.",
"Certes, l'intégration ne dépend pas seulement de soi. Si l'environnement est fermé ou hostile, même la personne la plus ouverte aura du mal. Il est vrai aussi que certaines personnes timides ont besoin de plus de temps.",
"En somme, pour s'intégrer, il faut faire des efforts, rester patient et ne pas se décourager, car l'intégration est un processus qui prend du temps."],
["s'intégrer | to fit in","un environnement | environment","l'ouverture | openness","la patience | patience","aller vers les autres | to reach out","un geste | gesture","les codes | norms","une règle implicite | unwritten rule","hostile | hostile","se décourager | to lose heart"],
["Il faut aller vers les autres.","Les petits gestes créent des liens.","Il faut apprendre les codes.","L'intégration prend du temps.","Il ne faut pas se décourager."],
["Que ce soit … ou | Que ce soit dans un nouveau pays ou un nouveau travail…","Mise en relief + gérondif | C'est en déjeunant avec mes collègues que je me suis senti(e) accepté(e).","Si + présent → futur | Si l'environnement est fermé, même la personne la plus ouverte aura du mal.","Relatif « qui » | …un processus qui prend du temps."])

add(215, [
"L'intégration des immigrants est un enjeu important. La question est de savoir si c'est surtout au pays d'accueil de faire des efforts.",
"Pour ma part, je pense que l'intégration est une responsabilité partagée : le pays d'accueil et les immigrants doivent faire des efforts.",
"D'abord, le pays d'accueil doit offrir les moyens de s'intégrer : des cours de langue gratuits, une aide pour trouver un logement et un emploi, et la reconnaissance des diplômes. Sans ces outils, même l'immigrant le plus motivé aura beaucoup de difficultés.",
"Ensuite, la société d'accueil doit lutter contre les discriminations. Un immigrant qui se sent rejeté à cause de son nom ou de son accent aura du mal à se sentir chez lui.",
"Certes, l'immigrant a aussi un rôle essentiel : apprendre la langue, respecter les lois et les valeurs du pays, et aller vers les autres. C'est ce que j'essaie de faire en apprenant le français et en participant à la vie de mon quartier.",
"En définitive, l'intégration réussit quand chacun fait un pas vers l'autre ; il faudrait que les pays d'accueil voient les immigrants comme une richesse et non comme un problème."],
["l'intégration | integration","le pays d'accueil | host country","une responsabilité partagée | shared responsibility","les moyens | resources","la reconnaissance des diplômes | credential recognition","la discrimination | discrimination","rejeté(e) | rejected","les valeurs | values","faire un pas vers | to meet halfway","une richesse | asset"],
["L'intégration est une responsabilité partagée.","Le pays doit offrir des cours de langue.","Il faut lutter contre les discriminations.","L'immigrant doit apprendre la langue.","Les immigrants sont une richesse."],
["Futur | …même l'immigrant le plus motivé aura beaucoup de difficultés.","Relatif « qui » | Un immigrant qui se sent rejeté aura du mal.","Mise en relief + gérondif | C'est ce que j'essaie de faire en apprenant le français.","Il faudrait que + subjonctif | Il faudrait que les pays d'accueil voient les immigrants comme une richesse."])

add(216, [
"La colocation est de plus en plus fréquente, surtout dans les grandes villes où les loyers sont élevés. Mais est-ce une bonne idée de partager un appartement ?",
"Pour ma part, je pense que c'est une excellente solution, surtout pour les étudiants et les nouveaux arrivants.",
"D'abord, la colocation permet de réduire considérablement les dépenses. En partageant le loyer et les factures, on peut vivre dans un quartier agréable qu'on ne pourrait pas payer seul.",
"Ensuite, vivre avec d'autres personnes évite la solitude. Quand je suis arrivé(e) au Canada, mes colocataires m'ont fait découvrir la ville et m'ont aidé(e) à pratiquer le français, si bien que je me suis intégré(e) beaucoup plus vite.",
"Certes, la colocation peut aussi créer des tensions : le ménage, le bruit ou les invités sont des sources fréquentes de conflits. Il est vrai aussi qu'on a moins d'intimité.",
"En somme, partager un appartement est une bonne idée, à condition de bien choisir ses colocataires et de fixer des règles claires dès le départ."],
["la colocation | flat-sharing","un colocataire | flatmate","le loyer | rent","les factures | bills","réduire les dépenses | to cut costs","la solitude | loneliness","le ménage | housework","le bruit | noise","l'intimité | privacy","fixer des règles | to set rules"],
["La colocation coûte moins cher.","Elle évite la solitude.","Elle aide à s'intégrer.","Elle peut créer des tensions.","Il faut des règles claires."],
["Gérondif | En partageant le loyer, on peut vivre dans un quartier agréable.","Conditionnel | …qu'on ne pourrait pas payer seul.","Si bien que | …si bien que je me suis intégré(e) plus vite.","À condition de + infinitif | …à condition de bien choisir ses colocataires."])

add(217, [
"Chaque année, des millions de personnes décident de vivre à l'étranger. Mais pour quelles raisons fait-on ce choix ?",
"Selon moi, les principales raisons sont professionnelles, personnelles et liées à la qualité de vie.",
"D'abord, beaucoup partent pour trouver de meilleures opportunités professionnelles : un emploi mieux payé, une carrière plus intéressante ou la possibilité de faire des études dans une université réputée.",
"Ensuite, certaines personnes partent pour des raisons personnelles : rejoindre un conjoint, découvrir une autre culture ou vivre une aventure. Pour d'autres, c'est la recherche d'une meilleure qualité de vie, d'un pays plus sûr ou d'un meilleur avenir pour leurs enfants. C'est d'ailleurs ce qui m'a motivé(e) à venir au Canada.",
"Certes, certaines personnes ne choisissent pas vraiment de partir : elles fuient la guerre, la pauvreté ou les catastrophes climatiques. Pour elles, vivre à l'étranger est une nécessité plus qu'un désir.",
"En somme, les raisons de vivre à l'étranger sont nombreuses, mais elles reposent toutes sur l'espoir d'une vie meilleure."],
["vivre à l'étranger | to live abroad","une opportunité | opportunity","une carrière | career","réputé(e) | renowned","rejoindre | to join","un conjoint | spouse","la qualité de vie | quality of life","un pays sûr | safe country","fuir | to flee","l'espoir | hope"],
["Beaucoup partent pour le travail.","D'autres partent par amour.","La qualité de vie attire.","Certains fuient la guerre.","Tous espèrent une vie meilleure."],
["Mise en relief | C'est ce qui m'a motivé(e) à venir au Canada.","Pour d'autres, c'est… | Pour d'autres, c'est la recherche d'une meilleure qualité de vie.","Plus … que | …une nécessité plus qu'un désir.","Reposer sur | Elles reposent toutes sur l'espoir d'une vie meilleure."])

add(218, [
"Certains pensent que lire est une perte de temps, surtout à une époque où l'on peut tout apprendre en vidéo. Je ne partage pas du tout cet avis.",
"Pour ma part, je suis convaincu(e) que la lecture est l'une des activités les plus enrichissantes qui soient.",
"D'abord, lire développe le vocabulaire, l'imagination et la concentration. En lisant des romans en français, j'ai appris des centaines de mots et d'expressions que je n'aurais jamais entendus autrement.",
"Ensuite, la lecture nous ouvre à d'autres vies et d'autres cultures. Un roman nous fait vivre les émotions d'un personnage qui ne nous ressemble pas, ce qui développe l'empathie.",
"Certes, tout le monde n'aime pas lire, et certains apprennent mieux avec des vidéos ou des podcasts. Il est vrai aussi que certaines lectures, comme des magazines superficiels, n'apportent pas grand-chose.",
"En définitive, lire n'est pas une perte de temps, bien au contraire : c'est un investissement pour l'esprit, et il faudrait encourager les enfants à lire dès le plus jeune âge."],
["la lecture | reading","une perte de temps | waste of time","enrichissant(e) | enriching","le vocabulaire | vocabulary","l'imagination | imagination","la concentration | concentration","un personnage | character","l'empathie | empathy","superficiel(le) | shallow","un investissement | investment"],
["Lire enrichit le vocabulaire.","La lecture développe l'empathie.","On découvre d'autres cultures.","Tout le monde n'aime pas lire.","Il faut encourager les enfants à lire."],
["Superlatif + subjonctif | …l'une des activités les plus enrichissantes qui soient.","Conditionnel passé | …des mots que je n'aurais jamais entendus autrement.","Relatif « ce qui » | …ce qui développe l'empathie.","Il faudrait + infinitif | Il faudrait encourager les enfants à lire."])

# ---- Batch 12 (6 Dec 2026): questions 219–242 ----
M['228'] = M['134']   # same subject as #134 (same education for girls and boys)
M['238'] = M['120']   # same subject as #120 (CCTV and safety)

add(219, [
"Vivre à l'étranger est le rêve de beaucoup de gens, mais aussi un défi. La question est de savoir si les avantages l'emportent sur les inconvénients.",
"Pour ma part, d'après ma propre expérience, je pense que les bénéfices sont plus importants, même si les difficultés sont réelles.",
"D'abord, vivre à l'étranger permet de grandir personnellement. On apprend une nouvelle langue, on découvre une autre culture et on devient plus autonome et plus ouvert. Depuis que je vis au Canada, j'ai l'impression d'avoir beaucoup changé.",
"Ensuite, l'expatriation offre souvent de meilleures opportunités : un emploi plus intéressant, une meilleure qualité de vie ou un avenir plus sûr pour ses enfants.",
"Certes, les inconvénients existent : l'éloignement de la famille, le mal du pays, les démarches administratives et parfois le déclassement professionnel au début. Il est vrai que certaines personnes ne s'habituent jamais et finissent par rentrer.",
"En définitive, pour moi, les bénéfices surpassent les inconvénients, à condition de bien préparer son projet et d'être prêt à faire des efforts."],
["vivre à l'étranger | to live abroad","un bénéfice | benefit","un inconvénient | drawback","l'emporter sur | to outweigh","grandir | to grow","autonome | independent","l'expatriation | living abroad","l'éloignement | distance","le mal du pays | homesickness","le déclassement | downward mobility"],
["On apprend énormément à l'étranger.","On devient plus autonome.","L'éloignement de la famille est difficile.","Il faut bien se préparer.","Les opportunités sont souvent meilleures."],
["Depuis que + indicatif | Depuis que je vis au Canada, j'ai beaucoup changé.","Infinitif passé | J'ai l'impression d'avoir beaucoup changé.","Il est vrai que | Il est vrai que certaines personnes ne s'habituent jamais.","À condition de + infinitif | …à condition de bien préparer son projet."])

add(220, [
"Quand on s'installe dans un autre pays, faut-il forcément adopter sa culture ? Cette question touche directement les immigrants comme moi.",
"Pour ma part, je pense qu'il faut s'adapter à la nouvelle culture, mais pas forcément abandonner la sienne.",
"D'abord, il est nécessaire de respecter les lois, les valeurs et les codes du pays d'accueil. Apprendre la langue, comprendre les habitudes et participer à la vie locale sont indispensables pour bien s'intégrer.",
"Ensuite, garder sa culture d'origine est une richesse, pour soi comme pour le pays. Au Canada, la diversité culturelle est valorisée, si bien que beaucoup d'immigrants conservent leur langue, leur cuisine et leurs fêtes tout en se sentant canadiens.",
"Certes, il peut être difficile de trouver un équilibre entre les deux cultures, surtout pour les enfants qui grandissent entre deux mondes. Il arrive aussi que certaines traditions entrent en conflit avec les valeurs du pays d'accueil.",
"En somme, s'installer ailleurs ne signifie pas renoncer à soi-même : l'idéal est de construire une identité qui combine le meilleur des deux cultures."],
["adopter | to adopt","une culture | culture","s'adapter | to adapt","abandonner | to give up","les codes | norms","le pays d'accueil | host country","la culture d'origine | home culture","la diversité culturelle | cultural diversity","entrer en conflit | to clash","une identité | identity"],
["Il faut respecter le pays d'accueil.","Garder sa culture est une richesse.","Le Canada valorise la diversité.","Les enfants vivent entre deux mondes.","On peut combiner deux cultures."],
["Pronom possessif | …pas forcément abandonner la sienne.","Si bien que | …si bien que beaucoup d'immigrants conservent leur langue.","Il arrive que + subjonctif | Il arrive que certaines traditions entrent en conflit.","Ne pas signifier | S'installer ailleurs ne signifie pas renoncer à soi-même."])

add(221, [
"Pour protéger l'environnement, on nous demande souvent de trier nos déchets, d'économiser l'énergie ou de moins utiliser la voiture. Ces actions individuelles sont-elles vraiment indispensables ?",
"Pour ma part, je suis d'accord : elles sont indispensables, même si elles ne suffisent pas à elles seules.",
"D'abord, additionnées, les actions individuelles ont un impact réel. Si des millions de personnes réduisent leur consommation d'énergie ou de viande, les émissions de gaz à effet de serre diminuent de façon significative.",
"Ensuite, ces gestes changent les mentalités. Une personne qui trie ses déchets et prend le vélo devient plus sensible à l'environnement, et elle exigera davantage de ses dirigeants. Les petits gestes préparent donc les grands changements.",
"Certes, les grandes entreprises et les gouvernements ont une responsabilité bien plus importante que les citoyens. Il serait injuste que les efforts reposent uniquement sur les individus.",
"En définitive, les actions de chacun sont indispensables, mais il faudrait qu'elles s'accompagnent de décisions politiques fortes."],
["trier ses déchets | to sort waste","économiser l'énergie | to save energy","une action individuelle | individual action","les émissions | emissions","les gaz à effet de serre | greenhouse gases","significatif / significative | significant","un geste | action","les mentalités | attitudes","un dirigeant | leader","une décision politique | political decision"],
["Chaque geste compte.","Les petits gestes changent les mentalités.","Les entreprises ont une grande responsabilité.","Il faut des décisions politiques.","Agir ensemble est plus efficace."],
["Participe passé | Additionnées, les actions individuelles ont un impact réel.","Si + présent | Si des millions de personnes réduisent leur consommation, les émissions diminuent.","Il serait injuste que + subjonctif | Il serait injuste que les efforts reposent sur les individus.","Il faudrait que + subjonctif | Il faudrait qu'elles s'accompagnent de décisions politiques."])

add(222, [
"Des millions de personnes publient chaque jour des photos de leurs vacances, de leurs repas ou de leurs enfants sur les réseaux sociaux. Pourquoi acceptons-nous de montrer ainsi notre vie privée ?",
"Selon moi, cette habitude s'explique surtout par le besoin de reconnaissance, le désir de garder le lien et l'effet de mode.",
"D'abord, chaque « j'aime » ou commentaire procure un petit plaisir. Les réseaux sociaux sont conçus pour satisfaire notre besoin d'être vus et appréciés, si bien que certaines personnes publient de plus en plus.",
"Ensuite, partager sa vie en ligne permet de rester en contact avec ses proches. Pour un immigrant, publier des photos de sa nouvelle vie est une façon simple de rassurer sa famille restée au pays.",
"Certes, beaucoup de gens publient sans réfléchir aux conséquences. Les informations personnelles peuvent être utilisées par des entreprises ou des personnes mal intentionnées, et une photo publiée reste parfois en ligne pour toujours.",
"En somme, nous montrons notre vie privée pour être vus et pour garder le lien, mais il faudrait que chacun réfléchisse avant de publier, surtout quand il s'agit de ses enfants."],
["la vie privée | private life","publier | to post","les réseaux sociaux | social media","la reconnaissance | recognition","un commentaire | comment","procurer | to give","rassurer | to reassure","les informations personnelles | personal data","mal intentionné(e) | ill-intentioned","les conséquences | consequences"],
["Nous aimons être vus.","Publier garde le lien avec nos proches.","Les données personnelles peuvent être utilisées.","Une photo peut rester en ligne pour toujours.","Il faut réfléchir avant de publier."],
["Si bien que | …si bien que certaines personnes publient de plus en plus.","Participe passé | …sa famille restée au pays.","Sans + infinitif | Beaucoup publient sans réfléchir.","Il faudrait que + subjonctif | Il faudrait que chacun réfléchisse avant de publier."])

add(223, [
"Internet a transformé notre quotidien. Mais vit-on vraiment mieux grâce à lui ?",
"Pour ma part, je pense qu'Internet a amélioré notre vie sur de nombreux points, même s'il a aussi créé de nouveaux problèmes.",
"D'abord, Internet simplifie énormément la vie : on peut faire ses démarches, ses achats ou ses réservations en quelques minutes, sans se déplacer. Pour une personne âgée ou handicapée, c'est un gain d'autonomie considérable.",
"Ensuite, il nous permet de rester en contact avec nos proches, partout dans le monde, et d'apprendre gratuitement presque tout ce qu'on veut. Grâce à Internet, je peux suivre des cours de français, parler à ma famille et trouver un emploi.",
"Certes, Internet a aussi ses côtés sombres : la dépendance aux écrans, le cyberharcèlement, les fausses informations ou l'isolement de certaines personnes qui passent plus de temps en ligne qu'avec leurs proches.",
"En définitive, Internet nous permet de mieux vivre, à condition que nous l'utilisions comme un outil et non comme une échappatoire."],
["le quotidien | daily life","simplifier | to simplify","les démarches | formalities","se déplacer | to travel","l'autonomie | independence","handicapé(e) | disabled","gratuitement | for free","un côté sombre | dark side","l'isolement | isolation","une échappatoire | escape"],
["Internet simplifie la vie.","Il aide les personnes âgées.","On apprend gratuitement.","Il peut isoler.","Il faut l'utiliser comme un outil."],
["Sans + infinitif | …sans se déplacer.","Relatif « ce que » | …presque tout ce qu'on veut.","Relatif « qui » | …certaines personnes qui passent plus de temps en ligne.","À condition que + subjonctif | …à condition que nous l'utilisions comme un outil."])

add(224, [
"Depuis la pandémie, les consultations médicales à distance, par téléphone ou par vidéo, se sont beaucoup développées. Peut-on leur faire confiance ?",
"Pour ma part, je pense qu'elles sont utiles et fiables dans certains cas, mais qu'elles ne remplacent pas toujours une consultation en personne.",
"D'abord, la téléconsultation est très pratique pour des problèmes simples : renouveler une ordonnance, poser une question ou obtenir un avis rapide. Elle évite de longues attentes et des déplacements, surtout pour les personnes qui vivent loin d'un médecin.",
"Ensuite, au Canada, où beaucoup de gens n'ont pas de médecin de famille, elle permet d'accéder plus facilement aux soins. J'ai moi-même consulté un médecin en ligne pour une infection, et j'ai reçu mon traitement le jour même.",
"Certes, un médecin ne peut pas examiner physiquement un patient par écran. Pour certains symptômes, comme une douleur au ventre ou un problème cardiaque, un examen en personne reste indispensable. Il existe aussi des risques liés à la confidentialité des données.",
"En somme, on peut faire confiance aux consultations à distance pour des problèmes simples, à condition de consulter en personne dès que la situation est plus sérieuse."],
["une consultation à distance | remote consultation","la téléconsultation | telehealth","fiable | reliable","renouveler une ordonnance | to renew a prescription","un avis | opinion","un médecin de famille | family doctor","les soins | care","examiner | to examine","un symptôme | symptom","la confidentialité | confidentiality"],
["La téléconsultation est pratique.","Elle évite les déplacements.","Elle facilite l'accès aux soins.","Un examen physique est parfois indispensable.","Il faut protéger les données."],
["Relatif « qui » | …les personnes qui vivent loin d'un médecin.","Pronom relatif « où » | …au Canada, où beaucoup de gens n'ont pas de médecin.","Il existe | Il existe aussi des risques liés à la confidentialité.","À condition de + infinitif | …à condition de consulter en personne."])

add(225, [
"On entend parfois dire que certains métiers sont plus utiles que d'autres. La pandémie a d'ailleurs relancé ce débat.",
"Pour ma part, je pense que tous les métiers ont une utilité, mais que certains sont essentiels à notre survie et mériteraient d'être mieux reconnus.",
"D'abord, la pandémie a montré à quel point certains métiers sont indispensables : les infirmiers, les caissiers, les éboueurs, les agriculteurs. Sans eux, la société s'arrêterait en quelques jours.",
"Ensuite, ces métiers essentiels sont souvent mal payés et peu valorisés, alors que d'autres, moins indispensables, sont très bien rémunérés. Cette injustice pose question.",
"Certes, il est difficile de classer les métiers : un artiste, un chercheur ou un enseignant ne sauvent pas des vies directement, mais ils apportent beaucoup à la société sur le long terme. Ce qui paraît inutile aujourd'hui peut se révéler précieux demain.",
"En définitive, tous les métiers sont utiles à leur façon, mais il faudrait que les métiers essentiels soient mieux payés et plus respectés."],
["un métier | job","utile | useful","essentiel(le) | essential","la survie | survival","un infirmier | nurse","un éboueur | garbage collector","un agriculteur | farmer","valorisé(e) | valued","rémunéré(e) | paid","se révéler | to turn out"],
["Certains métiers sont essentiels.","La pandémie l'a montré.","Ces métiers sont souvent mal payés.","Tous les métiers ont une utilité.","Il faut mieux reconnaître les métiers essentiels."],
["À quel point | La pandémie a montré à quel point certains métiers sont indispensables.","Conditionnel | Sans eux, la société s'arrêterait.","Alors que (opposition) | …alors que d'autres sont très bien rémunérés.","Il faudrait que + subjonctif | Il faudrait que les métiers essentiels soient mieux payés."])

add(226, [
"Dans nos sociétés, on change souvent de vêtements, de téléphone ou d'appareils électroniques. Consommons-nous trop d'objets ?",
"Pour ma part, je suis convaincu(e) que oui, et que cette surconsommation a un coût élevé pour la planète.",
"D'abord, la mode éphémère pousse à acheter des vêtements bon marché qu'on porte quelques fois avant de les jeter. Des tonnes de textiles finissent chaque année dans les décharges, si bien que l'industrie de la mode est l'une des plus polluantes.",
"Ensuite, les fabricants de téléphones sortent un nouveau modèle chaque année et rendent les réparations difficiles. On remplace donc des appareils qui fonctionnent encore, ce qui gaspille des métaux rares.",
"Certes, consommer fait vivre l'économie et crée des emplois. De plus, de plus en plus de gens changent leurs habitudes en achetant d'occasion, en réparant ou en louant des objets.",
"En somme, nous consommons trop, mais des solutions existent ; il faudrait que chacun se pose une question simple avant d'acheter : en ai-je vraiment besoin ?"],
["consommer | to consume","la surconsommation | overconsumption","la mode éphémère | fast fashion","bon marché | cheap","une décharge | landfill","polluant(e) | polluting","un fabricant | manufacturer","gaspiller | to waste","d'occasion | second-hand","louer | to rent"],
["Nous achetons trop de vêtements.","La mode éphémère pollue.","Les téléphones sont remplacés trop vite.","Réparer est une bonne solution.","Il faut se demander si on a besoin."],
["Si bien que | …si bien que l'industrie de la mode est l'une des plus polluantes.","Relatif « ce qui » | …ce qui gaspille des métaux rares.","Gérondif | …en achetant d'occasion, en réparant ou en louant.","Inversion interrogative | En ai-je vraiment besoin ?"])

add(227, [
"Depuis la pandémie, le télétravail s'est généralisé. Certains employeurs souhaitent maintenant le limiter. Faut-il que tous le fassent ?",
"Pour ma part, je ne pense pas que tous les employeurs doivent limiter le télétravail ; tout dépend du métier et de l'organisation.",
"D'abord, le télétravail a de nombreux avantages : moins de trajets, plus de flexibilité et souvent une meilleure productivité. Limiter ces possibilités pourrait démotiver les employés, qui risqueraient de chercher un emploi ailleurs.",
"Ensuite, certaines tâches se font très bien à distance, comme la rédaction, l'analyse ou la programmation. Obliger tout le monde à revenir au bureau cinq jours par semaine n'aurait pas toujours de sens.",
"Certes, le travail en présence reste important pour créer un esprit d'équipe, former les nouveaux employés et favoriser la créativité. Il est vrai aussi que certains employés se sentent isolés chez eux. Un équilibre est donc nécessaire.",
"En définitive, plutôt que de limiter le télétravail partout, il vaudrait mieux que chaque entreprise trouve, avec ses employés, la formule hybride qui lui convient."],
["le télétravail | remote work","limiter | to limit","un employeur | employer","la productivité | productivity","démotiver | to demotivate","à distance | remotely","la rédaction | writing","en présence | in person","l'esprit d'équipe | team spirit","une formule hybride | hybrid model"],
["Le télétravail offre de la flexibilité.","Certaines tâches se font bien à distance.","Le bureau aide l'esprit d'équipe.","Il faut un équilibre.","Chaque entreprise doit trouver sa formule."],
["Je ne pense pas que + subjonctif | Je ne pense pas que tous les employeurs doivent le limiter.","Conditionnel | Limiter ces possibilités pourrait démotiver les employés.","Conditionnel | Obliger tout le monde à revenir n'aurait pas toujours de sens.","Il vaudrait mieux que + subjonctif | Il vaudrait mieux que chaque entreprise trouve sa formule."])

add(229, [
"Dans le monde du travail, on se demande souvent s'il faut toujours obéir aux consignes de son supérieur. La question touche à la fois au respect et à la responsabilité.",
"Pour ma part, je pense qu'il faut généralement suivre les consignes, mais pas aveuglément.",
"D'abord, le respect de la hiérarchie permet à une entreprise de bien fonctionner. Le supérieur a une vision d'ensemble et prend des décisions en fonction d'objectifs que les employés ne connaissent pas toujours. Si chacun faisait ce qu'il voulait, ce serait le chaos.",
"Ensuite, un employé a aussi le droit et parfois le devoir de dire non. Si une consigne est illégale, dangereuse ou contraire à l'éthique, il faut refuser de l'appliquer. De plus, proposer une meilleure idée de façon respectueuse peut faire progresser l'équipe.",
"Certes, dans certaines entreprises, contredire son supérieur peut avoir des conséquences, si bien que beaucoup d'employés n'osent pas parler. C'est pourquoi il est important que les managers encouragent le dialogue.",
"En somme, suivre les consignes est la règle, mais il faut savoir exprimer son désaccord avec respect quand cela est justifié."],
["une consigne | instruction","un supérieur | boss","obéir | to obey","aveuglément | blindly","la hiérarchie | hierarchy","une vision d'ensemble | big picture","illégal(e) | illegal","contraire à l'éthique | unethical","contredire | to contradict","le désaccord | disagreement"],
["La hiérarchie permet de bien fonctionner.","On peut refuser une consigne dangereuse.","Proposer une idée peut aider l'équipe.","Les managers doivent encourager le dialogue.","Il faut exprimer son désaccord avec respect."],
["Si + imparfait → conditionnel | Si chacun faisait ce qu'il voulait, ce serait le chaos.","Si + présent | Si une consigne est dangereuse, il faut refuser.","Si bien que | …si bien que beaucoup d'employés n'osent pas parler.","Il est important que + subjonctif | Il est important que les managers encouragent le dialogue."])

add(230, [
"Les réseaux sociaux et les applications occupent une grande place dans notre temps libre. On peut se demander s'ils nous rendent moins actifs.",
"Pour ma part, je pense qu'ils favorisent souvent la sédentarité, mais qu'ils peuvent aussi nous motiver à bouger.",
"D'abord, il est vrai qu'on passe beaucoup de temps assis devant un écran. Les heures passées à faire défiler des vidéos remplacent souvent la marche, le sport ou les sorties. Chez les enfants, ce manque d'activité physique inquiète beaucoup les médecins.",
"Ensuite, certaines applications encouragent l'activité : les applications de course, de yoga ou de comptage des pas nous fixent des objectifs. Les réseaux sociaux permettent aussi d'organiser des sorties sportives en groupe.",
"Certes, ces outils motivants ne sont utilisés que par une partie de la population. Pour beaucoup, le téléphone reste surtout un divertissement passif.",
"En définitive, les outils numériques ne nous rendent pas forcément moins actifs ; tout dépend de l'usage que nous en faisons, et il faudrait que chacun fixe des limites à son temps d'écran."],
["un outil numérique | digital tool","actif / active | active","la sédentarité | sedentary lifestyle","bouger | to move","faire défiler | to scroll","l'activité physique | physical activity","compter les pas | to count steps","un objectif | goal","passif / passive | passive","le temps d'écran | screen time"],
["On passe trop de temps assis.","Certaines applications motivent à bouger.","Les enfants bougent moins.","Tout dépend de l'usage.","Il faut limiter son temps d'écran."],
["Participe passé | Les heures passées à faire défiler des vidéos remplacent la marche.","Ne … que | Ces outils ne sont utilisés que par une partie de la population.","Relatif « que » + en | …l'usage que nous en faisons.","Il faudrait que + subjonctif | Il faudrait que chacun fixe des limites."])

add(231, [
"La place des personnes en situation de handicap dans la société s'est améliorée ces dernières années. Mais est-elle suffisante ?",
"Pour ma part, je pense que des progrès ont été faits, mais qu'il reste encore beaucoup à faire.",
"D'abord, on observe des avancées réelles : des bâtiments plus accessibles, des lois contre la discrimination et une meilleure représentation dans les médias. De plus en plus d'enfants handicapés sont accueillis dans les écoles ordinaires.",
"Ensuite, de nombreux obstacles subsistent. Beaucoup de stations de métro, de commerces ou de logements ne sont pas encore accessibles en fauteuil roulant. Les personnes handicapées ont aussi plus de difficultés à trouver un emploi, si bien qu'elles vivent plus souvent dans la pauvreté.",
"Certes, adapter tous les lieux coûte cher et prend du temps. Il n'en reste pas moins que l'accessibilité profite à tout le monde : un ascenseur aide aussi les parents avec une poussette et les personnes âgées.",
"En définitive, la place réservée aux personnes handicapées n'est pas encore suffisante, et il faudrait que la société les considère comme des citoyens à part entière."],
["une personne en situation de handicap | person with a disability","accessible | accessible","la discrimination | discrimination","la représentation | representation","une école ordinaire | mainstream school","subsister | to remain","un fauteuil roulant | wheelchair","l'accessibilité | accessibility","une poussette | stroller","à part entière | full"],
["Des progrès ont été faits.","Beaucoup de lieux restent inaccessibles.","Trouver un emploi est difficile.","L'accessibilité profite à tous.","Il faut une vraie inclusion."],
["Passif | Des progrès ont été faits.","Si bien que | …si bien qu'elles vivent plus souvent dans la pauvreté.","Il n'en reste pas moins que | Il n'en reste pas moins que l'accessibilité profite à tous.","Il faudrait que + subjonctif | Il faudrait que la société les considère comme des citoyens à part entière."])

add(232, [
"Quand on visite un pays, on pense souvent aux monuments et aux paysages. Pourtant, découvrir ses artistes est peut-être l'une des meilleures façons de le comprendre.",
"Pour ma part, je partage tout à fait cette opinion.",
"D'abord, les artistes expriment l'âme d'un pays : son histoire, ses joies et ses blessures. En écoutant des chansons de Félix Leclerc ou de Céline Dion, j'ai mieux compris l'attachement des Québécois à leur langue et à leur identité.",
"Ensuite, l'art est souvent la porte d'entrée la plus accessible vers une culture. Visiter un musée, assister à un concert ou à une pièce de théâtre permet de rencontrer les habitants et de partager leurs émotions.",
"Certes, tout le monde ne s'intéresse pas à l'art, et certains voyageurs préfèrent la nature ou la gastronomie. Il est vrai aussi que l'art contemporain peut être difficile à comprendre sans explication.",
"En somme, découvrir les artistes d'un pays enrichit énormément un voyage ; c'est une façon de connaître un peuple de l'intérieur."],
["explorer | to explore","un artiste | artist","l'âme | soul","une blessure | wound","l'attachement | attachment","l'identité | identity","une porte d'entrée | way in","accessible | accessible","l'art contemporain | contemporary art","un peuple | people"],
["Les artistes expriment l'âme d'un pays.","La musique fait comprendre une culture.","L'art permet de rencontrer les habitants.","Tout le monde n'aime pas l'art.","L'art enrichit un voyage."],
["Gérondif | En écoutant des chansons, j'ai mieux compris l'attachement des Québécois.","Superlatif | …la porte d'entrée la plus accessible.","Infinitifs sujets | Visiter un musée permet de rencontrer les habitants.","Mise en relief | C'est une façon de connaître un peuple de l'intérieur."])

add(233, [
"Beaucoup de gens pensent qu'il est trop tard pour commencer un sport après cinquante ans. Pourtant, de plus en plus de personnes se lancent à cet âge.",
"Pour ma part, je suis convaincu(e) que c'est une excellente idée, à condition de choisir une activité adaptée.",
"D'abord, le sport apporte de nombreux bienfaits à tout âge : il renforce le cœur, les muscles et les os, et il aide à garder un bon moral. Après cinquante ans, il permet aussi de prévenir certaines maladies et de rester autonome plus longtemps.",
"Ensuite, commencer un sport est une belle occasion de rencontrer des gens et de se fixer de nouveaux objectifs. Mon père a commencé la natation à cinquante-cinq ans, et il dit qu'il ne s'est jamais senti aussi bien.",
"Certes, il faut être prudent : consulter un médecin avant de commencer, choisir un sport doux comme la marche, le vélo ou le yoga, et progresser lentement pour éviter les blessures.",
"En définitive, il n'est jamais trop tard pour faire du sport ; l'essentiel est d'écouter son corps et de prendre du plaisir."],
["débuter | to start","un bienfait | benefit","renforcer | to strengthen","le moral | morale","prévenir | to prevent","autonome | independent","se fixer un objectif | to set a goal","un sport doux | gentle sport","une blessure | injury","écouter son corps | to listen to one's body"],
["Le sport fait du bien à tout âge.","Il aide à rester autonome.","Il permet de rencontrer des gens.","Il faut consulter un médecin.","Il n'est jamais trop tard."],
["À condition de + infinitif | …à condition de choisir une activité adaptée.","Ne … jamais aussi | Il ne s'est jamais senti aussi bien.","Pour + infinitif | …pour éviter les blessures.","Il n'est jamais trop tard pour | Il n'est jamais trop tard pour faire du sport."])

add(234, [
"L'école est censée offrir les mêmes chances à tous les enfants. Mais garantit-elle vraiment l'égalité des opportunités ?",
"Pour ma part, je pense qu'elle y contribue beaucoup, mais qu'elle ne réussit pas complètement à effacer les inégalités.",
"D'abord, l'école publique et gratuite permet à tous les enfants d'apprendre à lire, à écrire et à compter, quel que soit le revenu de leurs parents. Sans elle, les inégalités seraient bien plus grandes.",
"Ensuite, les élèves ne partent pas tous avec les mêmes chances. Un enfant dont les parents peuvent l'aider à faire ses devoirs, lui offrir des livres ou des cours particuliers a un avantage important. Les écoles des quartiers favorisés ont aussi souvent plus de moyens.",
"Certes, de nombreux enseignants font un travail remarquable pour aider les élèves en difficulté, et certains programmes d'aide donnent de bons résultats. Il n'en reste pas moins que l'origine sociale influence encore beaucoup la réussite scolaire.",
"En définitive, l'école ne garantit pas encore les mêmes opportunités à tous, et il faudrait que l'État donne plus de moyens aux écoles des quartiers défavorisés."],
["l'égalité des chances | equal opportunity","garantir | to guarantee","effacer | to erase","une inégalité | inequality","le revenu | income","un cours particulier | private lesson","un quartier favorisé | affluent area","un élève en difficulté | struggling pupil","l'origine sociale | social background","défavorisé(e) | disadvantaged"],
["L'école publique est gratuite pour tous.","Les élèves ne partent pas avec les mêmes chances.","Les parents peuvent aider ou non.","Les enseignants font un travail remarquable.","Il faut aider les quartiers défavorisés."],
["Quel que soit | …quel que soit le revenu de leurs parents.","Conditionnel | Sans elle, les inégalités seraient plus grandes.","Pronom relatif « dont » | Un enfant dont les parents peuvent l'aider a un avantage.","Il faudrait que + subjonctif | Il faudrait que l'État donne plus de moyens."])

add(235, [
"La télévision propose une très grande variété d'émissions : informations, documentaires, séries, jeux, téléréalité. Que penser de leur qualité ?",
"Pour ma part, je pense que la télévision offre le meilleur comme le pire, et que tout dépend de ce qu'on choisit.",
"D'abord, certaines émissions sont de grande qualité. Les documentaires, les journaux d'information et les débats permettent d'apprendre et de mieux comprendre le monde. Au Québec, plusieurs émissions culturelles m'ont aidé(e) à découvrir la société d'ici.",
"Ensuite, beaucoup d'émissions visent surtout à divertir et à faire de l'audience. La téléréalité, par exemple, met souvent en scène des conflits et des comportements exagérés, si bien qu'elle donne parfois une image négative des relations humaines.",
"Certes, le divertissement a aussi sa place : après une longue journée, regarder une émission légère permet de se détendre. Il n'y a rien de mal à cela, tant qu'on n'y passe pas toutes ses soirées.",
"En somme, la télévision n'est ni bonne ni mauvaise en soi ; l'essentiel est d'être un spectateur actif et de choisir ses programmes."],
["une émission | programme","un documentaire | documentary","un journal d'information | newscast","un débat | debate","la téléréalité | reality TV","divertir | to entertain","l'audience | ratings","mettre en scène | to stage","se détendre | to relax","un spectateur | viewer"],
["La télé offre le meilleur et le pire.","Les documentaires sont instructifs.","La téléréalité exagère les conflits.","Le divertissement a sa place.","Il faut choisir ses programmes."],
["Si bien que | …si bien qu'elle donne une image négative.","Tant que | …tant qu'on n'y passe pas toutes ses soirées.","Ni … ni | La télévision n'est ni bonne ni mauvaise en soi.","L'essentiel est de + infinitif | L'essentiel est d'être un spectateur actif."])

add(236, [
"On entend souvent dire que voyager est réservé aux gens riches. Avec le prix des billets d'avion et des hôtels, cette idée peut sembler juste.",
"Pour ma part, je ne suis pas d'accord : on peut voyager avec un petit budget, même si les plus riches ont évidemment plus de possibilités.",
"D'abord, il existe de nombreuses façons de voyager sans dépenser beaucoup : les auberges de jeunesse, le camping, l'échange de maisons ou le covoiturage. Beaucoup d'étudiants font le tour d'un pays avec très peu d'argent.",
"Ensuite, voyager ne veut pas forcément dire partir loin. Découvrir une région voisine, un parc national ou une ville proche peut être aussi enrichissant qu'un voyage à l'autre bout du monde.",
"Certes, pour les familles modestes, partir en vacances reste difficile, surtout avec des enfants. Les billets d'avion et les vacances organisées restent chers, si bien que de nombreuses personnes ne partent jamais.",
"En définitive, voyager n'est pas réservé aux riches, mais il faudrait que les sorties et les séjours restent accessibles à tous, par exemple grâce à des aides pour les familles."],
["voyager | to travel","réservé(e) à | only for","un petit budget | small budget","une auberge de jeunesse | youth hostel","le camping | camping","l'échange de maisons | home exchange","le covoiturage | carpooling","une région voisine | nearby region","une famille modeste | low-income family","accessible | affordable"],
["On peut voyager avec peu d'argent.","Voyager près de chez soi est enrichissant.","Les familles modestes partent peu.","Les billets d'avion sont chers.","Il faudrait aider les familles."],
["Ne … pas forcément | Voyager ne veut pas forcément dire partir loin.","Comparatif d'égalité | …aussi enrichissant qu'un voyage lointain.","Si bien que | …si bien que de nombreuses personnes ne partent jamais.","Il faudrait que + subjonctif | Il faudrait que les séjours restent accessibles."])

add(237, [
"Vaut-il mieux vivre en ville ou à la campagne ? Cette question divise beaucoup de gens, car chaque mode de vie a ses charmes.",
"Pour ma part, je pense que les deux sont agréables, mais à des moments différents de la vie.",
"D'abord, la ville offre de nombreux avantages : les services, les transports, l'emploi, la vie culturelle. Pour un jeune ou un nouvel arrivant comme moi, c'est idéal pour rencontrer des gens et trouver du travail.",
"Ensuite, la campagne offre un cadre de vie plus calme et plus sain : de l'air pur, de l'espace, la nature et souvent des voisins solidaires. Pour une famille avec des enfants ou pour des retraités, c'est souvent un choix très agréable.",
"Certes, chaque endroit a ses inconvénients : le bruit et le coût de la vie en ville, l'isolement et la dépendance à la voiture à la campagne. Avec le télétravail, certaines personnes arrivent toutefois à profiter des deux.",
"En somme, il n'y a pas de bonne réponse : le lieu idéal dépend de l'âge, de la situation familiale et des goûts de chacun."],
["la ville | city","la campagne | countryside","les services | services","la vie culturelle | cultural life","un cadre de vie | living environment","l'air pur | clean air","solidaire | supportive","le coût de la vie | cost of living","l'isolement | isolation","la dépendance à la voiture | car dependence"],
["La ville offre plus de services.","La campagne est plus calme.","Chaque lieu a ses inconvénients.","Le télétravail permet de profiter des deux.","Tout dépend de la situation."],
["Car (cause) | …car chaque mode de vie a ses charmes.","Pour un jeune comme moi | Pour un nouvel arrivant comme moi, c'est idéal.","Toutefois | Certaines personnes arrivent toutefois à profiter des deux.","Il n'y a pas de | Il n'y a pas de bonne réponse."])

add(239, [
"Certaines villes, comme Venise, Barcelone ou même le Vieux-Québec, accueillent chaque année des millions de touristes. Ce tourisme de masse est-il un problème pour les habitants ?",
"Pour ma part, je pense que oui, quand le nombre de visiteurs devient trop important.",
"D'abord, le surtourisme fait augmenter le prix des logements. De nombreux appartements sont transformés en locations touristiques, si bien que les habitants n'arrivent plus à se loger dans leur propre quartier.",
"Ensuite, la vie quotidienne devient difficile : rues bondées, bruit, déchets et commerces qui ne vendent plus que des souvenirs. Certains habitants ont l'impression de vivre dans un parc d'attractions plutôt que dans une ville.",
"Certes, le tourisme apporte beaucoup d'argent et crée de nombreux emplois. Sans les touristes, beaucoup de restaurants et de musées fermeraient. Il ne s'agit donc pas de les empêcher de venir.",
"En définitive, le tourisme devient un problème quand il est mal géré ; il faudrait que les villes limitent les locations touristiques et répartissent mieux les visiteurs."],
["le tourisme de masse | mass tourism","le surtourisme | overtourism","une location touristique | holiday rental","se loger | to find housing","bondé(e) | packed","les déchets | litter","un parc d'attractions | theme park","créer des emplois | to create jobs","gérer | to manage","répartir | to spread out"],
["Le surtourisme fait monter les loyers.","Les habitants ne peuvent plus se loger.","Les rues sont bondées.","Le tourisme crée des emplois.","Il faut mieux gérer les visiteurs."],
["Si bien que | …si bien que les habitants n'arrivent plus à se loger.","Ne … plus que | …des commerces qui ne vendent plus que des souvenirs.","Il ne s'agit pas de | Il ne s'agit pas de les empêcher de venir.","Il faudrait que + subjonctif | Il faudrait que les villes limitent les locations touristiques."])

add(240, [
"Pour trouver un emploi, vaut-il mieux avoir de l'expérience ou des diplômes ? Cette question est particulièrement importante pour les immigrants dont les diplômes ne sont pas toujours reconnus.",
"Pour ma part, je pense que l'expérience est souvent plus importante, mais que les diplômes restent indispensables dans certains métiers.",
"D'abord, l'expérience prouve qu'on sait vraiment faire le travail. Un employeur préfère souvent un candidat qui a déjà occupé un poste similaire, car il sera opérationnel plus rapidement. Au Canada, on demande d'ailleurs souvent une « expérience canadienne ».",
"Ensuite, l'expérience développe des compétences qu'aucun diplôme ne peut enseigner : gérer des conflits, travailler sous pression, s'adapter aux imprévus.",
"Certes, pour devenir médecin, avocat ou ingénieur, le diplôme est obligatoire. Il est vrai aussi qu'un jeune diplômé n'a pas encore pu acquérir d'expérience, si bien que le diplôme est son principal atout.",
"En définitive, l'idéal est de combiner les deux ; il faudrait que les entreprises donnent leur chance aux débutants et reconnaissent davantage l'expérience acquise à l'étranger."],
["l'expérience | experience","un diplôme | degree","reconnu(e) | recognised","prouver | to prove","un candidat | applicant","opérationnel(le) | up and running","l'expérience canadienne | Canadian experience","travailler sous pression | to work under pressure","un imprévu | unexpected event","un débutant | beginner"],
["L'expérience prouve qu'on sait faire.","Certains métiers exigent un diplôme.","Les jeunes diplômés manquent d'expérience.","L'expérience étrangère devrait être reconnue.","Il faut combiner les deux."],
["Pronom relatif « dont » | …les immigrants dont les diplômes ne sont pas reconnus.","Futur | …car il sera opérationnel plus rapidement.","Relatif « qu' » + aucun | …des compétences qu'aucun diplôme ne peut enseigner.","Il faudrait que + subjonctif | Il faudrait que les entreprises donnent leur chance aux débutants."])

add(241, [
"Les tâches ménagères — faire le ménage, la cuisine, la lessive — occupent une partie importante de notre temps. Mais ont-elles vraiment de l'importance dans notre quotidien ?",
"Pour ma part, je pense qu'elles sont essentielles, même si on les considère souvent comme une corvée.",
"D'abord, un logement propre et rangé contribue à notre bien-être. Il est plus agréable de se reposer, de travailler ou de recevoir des amis dans un espace bien entretenu. Le désordre, au contraire, peut augmenter le stress.",
"Ensuite, les tâches ménagères apprennent l'autonomie et la responsabilité. Un enfant qui aide à mettre la table ou à ranger sa chambre apprend à participer à la vie de famille.",
"Certes, ces tâches prennent beaucoup de temps et sont encore trop souvent assumées par les femmes, ce qui crée des inégalités. Il est donc important qu'elles soient partagées équitablement entre tous les membres du foyer.",
"En somme, les tâches ménagères ont une vraie importance ; l'essentiel est de les répartir de façon juste pour qu'elles ne deviennent pas un fardeau pour une seule personne."],
["les tâches ménagères | household chores","le ménage | cleaning","la lessive | laundry","une corvée | chore","rangé(e) | tidy","le bien-être | well-being","le désordre | mess","mettre la table | to set the table","partager équitablement | to share fairly","un fardeau | burden"],
["Un logement propre aide au bien-être.","Les enfants apprennent la responsabilité.","Les femmes en font encore trop.","Il faut partager les tâches.","Le désordre crée du stress."],
["Infinitif après « il est plus agréable de » | Il est plus agréable de se reposer dans un espace bien entretenu.","Relatif « qui » | Un enfant qui aide à mettre la table apprend à participer.","Il est important que + subjonctif | Il est important qu'elles soient partagées équitablement.","Pour que + subjonctif | …pour qu'elles ne deviennent pas un fardeau."])

add(242, [
"Il existe de nombreuses formes de solidarité : aider les sans-abri, donner son sang, soutenir des enfants en difficulté ou protéger l'environnement. Si je devais choisir une action solidaire, laquelle serait-ce ?",
"Pour ma part, j'aimerais aider les nouveaux arrivants à s'intégrer, par exemple en les accompagnant dans leurs démarches ou en les aidant à apprendre le français.",
"D'abord, je connais bien les difficultés des premiers mois dans un nouveau pays : comprendre les démarches, trouver un logement, se faire des amis. Mon expérience pourrait être utile à ceux qui arrivent aujourd'hui.",
"Ensuite, ce type d'action a un impact direct et concret. Une heure de conversation par semaine peut aider quelqu'un à gagner en confiance et à trouver un emploi plus rapidement.",
"Certes, d'autres causes sont tout aussi importantes, comme l'aide alimentaire ou la protection de l'environnement. Il est vrai aussi que mon emploi du temps est chargé. Néanmoins, même quelques heures par mois peuvent faire une différence.",
"En somme, aider les nouveaux arrivants serait pour moi une façon de rendre ce qu'on m'a donné, et de contribuer à une société plus accueillante."],
["une action solidaire | volunteer action","les sans-abri | homeless people","donner son sang | to give blood","un nouvel arrivant | newcomer","accompagner | to support","les démarches | formalities","un impact | impact","gagner en confiance | to gain confidence","un emploi du temps | schedule","accueillant(e) | welcoming"],
["Je connais les difficultés des nouveaux arrivants.","Une conversation peut changer beaucoup.","Toutes les causes sont importantes.","Quelques heures font une différence.","Rendre ce qu'on a reçu."],
["Si + imparfait → conditionnel + lequel | Si je devais choisir une action, laquelle serait-ce ?","Gérondif | …en les accompagnant dans leurs démarches.","Pronom démonstratif « ceux qui » | …ceux qui arrivent aujourd'hui.","Conditionnel | Aider les nouveaux arrivants serait une façon de rendre ce qu'on m'a donné."])

# ---- Batch 13 (6 Dec 2026): questions 243–266 ----
M['249'] = M['129']   # same subject as #129 (making children do sport)

add(243, [
"De plus en plus de personnes deviennent végétariennes, surtout parmi les jeunes. Ce choix alimentaire suscite beaucoup de discussions.",
"Pour ma part, je respecte tout à fait ce choix, et je pense qu'il a de nombreux avantages, même s'il ne convient pas à tout le monde.",
"D'abord, réduire sa consommation de viande est bon pour la planète. L'élevage produit une grande partie des gaz à effet de serre et utilise énormément d'eau et de terres. Manger moins de viande est donc un geste écologique important.",
"Ensuite, beaucoup de végétariens font ce choix pour des raisons éthiques, parce qu'ils refusent la souffrance animale dans l'élevage industriel. Cette conviction mérite le respect.",
"Certes, devenir végétarien demande de bien s'informer pour avoir une alimentation équilibrée. Il est vrai aussi que, dans certaines cultures ou familles, ce choix peut être difficile à faire accepter, notamment lors des repas de fête.",
"En somme, le végétarisme est un choix respectable et bénéfique pour l'environnement ; sans devenir tous végétariens, nous pourrions tous manger un peu moins de viande."],
["végétarien(ne) | vegetarian","un choix alimentaire | dietary choice","la viande | meat","l'élevage | livestock farming","les gaz à effet de serre | greenhouse gases","un geste écologique | green action","éthique | ethical","la souffrance animale | animal suffering","l'élevage industriel | factory farming","équilibré(e) | balanced"],
["Manger moins de viande aide la planète.","Beaucoup refusent la souffrance animale.","Il faut une alimentation équilibrée.","Ce choix est parfois mal accepté.","On peut tous réduire la viande."],
["Infinitif sujet | Réduire sa consommation de viande est bon pour la planète.","Parce que | …parce qu'ils refusent la souffrance animale.","Il est vrai aussi que | Il est vrai aussi que ce choix peut être difficile à faire accepter.","Sans + infinitif + conditionnel | Sans devenir tous végétariens, nous pourrions manger moins de viande."])

add(244, [
"Quand on cherche un emploi, le salaire est souvent le premier critère. Mais est-il vraiment l'élément le plus important ?",
"Pour ma part, je pense que le salaire est important, mais qu'il n'est pas le plus important.",
"D'abord, il est vrai qu'un bon salaire permet de vivre dignement, de payer son loyer et de faire des projets. Pour une famille ou un nouvel arrivant, c'est une nécessité, et il serait naïf de dire le contraire.",
"Ensuite, d'autres éléments comptent tout autant : l'ambiance au travail, l'intérêt des tâches, les horaires, la possibilité de progresser. Un salaire élevé ne compense pas un environnement stressant ou un travail qui n'a aucun sens.",
"Certes, certaines personnes acceptent un travail difficile parce qu'il est bien payé, et c'est un choix compréhensible pendant une période de leur vie. Il n'en reste pas moins que, sur le long terme, le bien-être compte davantage.",
"En somme, le salaire est un élément essentiel, mais ce qui rend vraiment heureux au travail, c'est un équilibre entre rémunération, sens et qualité de vie."],
["le salaire | salary","un critère | criterion","vivre dignement | to live decently","faire des projets | to make plans","naïf / naïve | naive","l'ambiance | atmosphere","progresser | to advance","compenser | to make up for","la rémunération | pay","le bien-être | well-being"],
["Un bon salaire est nécessaire.","L'ambiance compte aussi.","Un travail doit avoir du sens.","Le bien-être compte sur le long terme.","Il faut un équilibre."],
["Il serait naïf de + infinitif | Il serait naïf de dire le contraire.","Relatif « qui » | …un travail qui n'a aucun sens.","Il n'en reste pas moins que | Il n'en reste pas moins que le bien-être compte davantage.","Mise en relief | Ce qui rend heureux au travail, c'est un équilibre."])

add(245, [
"On dit souvent qu'on ne choisit pas sa famille, mais qu'on choisit ses amis. Pourtant, les membres de la famille peuvent-ils aussi être nos meilleurs amis ?",
"Pour ma part, je pense que oui, c'est possible, même si ce n'est pas toujours le cas.",
"D'abord, la famille nous connaît depuis toujours. Un frère, une sœur ou un cousin partage nos souvenirs d'enfance et comprend nos réactions mieux que personne. Ma sœur, par exemple, est ma confidente depuis toujours.",
"Ensuite, les liens familiaux sont souvent plus solides que les amitiés. Dans les moments difficiles, c'est souvent la famille qui est présente, sans conditions.",
"Certes, il est parfois plus difficile de parler librement à un parent qu'à un ami, par peur d'être jugé. De plus, les différences d'âge ou de mode de vie peuvent créer une distance. Certaines familles connaissent aussi des conflits qui empêchent toute amitié.",
"En définitive, un membre de la famille peut devenir un vrai ami, à condition que la relation repose sur la confiance et le respect, et non seulement sur les liens du sang."],
["un membre de la famille | relative","un(e) confident(e) | confidant","les souvenirs d'enfance | childhood memories","les liens familiaux | family ties","solide | strong","sans conditions | unconditionally","être jugé(e) | to be judged","le mode de vie | lifestyle","un conflit | conflict","les liens du sang | blood ties"],
["La famille nous connaît depuis toujours.","Les liens familiaux sont solides.","On a parfois peur d'être jugé.","Certaines familles ont des conflits.","La confiance est essentielle."],
["Comparatif | …comprend nos réactions mieux que personne.","Mise en relief | C'est souvent la famille qui est présente.","Par peur de + infinitif passif | …par peur d'être jugé.","À condition que + subjonctif | …à condition que la relation repose sur la confiance."])

add(246, [
"Chaque année, de nombreuses personnes décident d'aller travailler à l'étranger. Quelles sont les raisons qui les poussent à faire ce choix ?",
"Selon moi, les raisons principales sont économiques, professionnelles et personnelles.",
"D'abord, beaucoup partent pour gagner un meilleur salaire ou trouver un emploi qui n'existe pas dans leur pays. Dans certains pays, même avec un diplôme, il est très difficile de trouver du travail, alors que d'autres pays, comme le Canada, manquent de main-d'œuvre.",
"Ensuite, travailler à l'étranger permet de progresser professionnellement : acquérir une expérience internationale, apprendre une langue et développer de nouvelles compétences, ce qui est très apprécié par les employeurs.",
"Certes, il y a aussi des raisons personnelles : vivre une aventure, suivre un conjoint ou offrir un meilleur avenir à ses enfants. Il est vrai que certaines personnes partent aussi pour fuir une situation politique difficile.",
"En somme, les raisons de travailler à l'étranger sont variées, mais elles reflètent presque toujours le désir d'améliorer sa vie et celle de sa famille."],
["travailler à l'étranger | to work abroad","pousser | to drive","un meilleur salaire | better pay","la main-d'œuvre | workforce","progresser | to advance","une expérience internationale | international experience","une compétence | skill","un conjoint | spouse","fuir | to flee","refléter | to reflect"],
["Beaucoup partent pour un meilleur salaire.","Certains pays manquent de travailleurs.","L'expérience internationale est appréciée.","Certains suivent leur conjoint.","Tous veulent améliorer leur vie."],
["Alors que (opposition) | …alors que d'autres pays manquent de main-d'œuvre.","Relatif « ce qui » | …ce qui est très apprécié par les employeurs.","Il est vrai que | Il est vrai que certaines personnes partent pour fuir une situation difficile.","Pronom démonstratif « celle de » | …améliorer sa vie et celle de sa famille."])

add(247, [
"De plus en plus d'étudiants choisissent de faire une partie de leurs études à l'étranger. Pour quelles raisons ?",
"Selon moi, ils le font surtout pour la qualité de la formation, l'ouverture culturelle et les opportunités professionnelles.",
"D'abord, certaines universités étrangères offrent des programmes de grande qualité ou des spécialités qui n'existent pas dans le pays d'origine. Étudier au Canada, par exemple, donne accès à des formations reconnues dans le monde entier.",
"Ensuite, vivre à l'étranger pendant ses études permet de découvrir une autre culture, d'apprendre une langue et de devenir plus autonome. Ces expériences transforment souvent la personnalité des étudiants.",
"Certes, étudier à l'étranger coûte cher, et l'éloignement de la famille peut être difficile. Il est vrai aussi que certains étudiants ont du mal à s'adapter à un nouveau système d'enseignement. Néanmoins, les bourses et les programmes d'échange rendent cette expérience plus accessible.",
"En définitive, étudier à l'étranger est un investissement pour l'avenir, qui enrichit à la fois la carrière et la personnalité."],
["étudier à l'étranger | to study abroad","une formation | programme","une spécialité | specialisation","reconnu(e) | recognised","l'ouverture culturelle | cultural openness","autonome | independent","l'éloignement | distance","un système d'enseignement | education system","une bourse | scholarship","un programme d'échange | exchange programme"],
["Certaines universités sont réputées.","On découvre une autre culture.","On devient plus autonome.","C'est coûteux.","Les bourses aident."],
["Relatif « qui » | …des spécialités qui n'existent pas dans le pays d'origine.","Infinitif sujet | Étudier au Canada donne accès à des formations reconnues.","Bien que / néanmoins | Néanmoins, les bourses rendent cette expérience plus accessible.","Relatif « qui » | …un investissement pour l'avenir, qui enrichit la carrière."])

add(248, [
"Certaines personnes choisissent de vivre sans Internet, sans ordinateur ou presque sans téléphone. Ce choix peut sembler étrange, mais il mérite réflexion.",
"Pour ma part, je respecte ce choix et je pense qu'il a des avantages, même s'il me semble difficile à vivre aujourd'hui.",
"D'abord, vivre sans technologie permet de se libérer de la dépendance aux écrans. Ces personnes ont plus de temps pour lire, se promener, voir leurs amis ou simplement se reposer, et elles disent souvent se sentir moins stressées.",
"Ensuite, ce mode de vie protège la vie privée et réduit l'exposition aux fausses informations et aux publicités.",
"Certes, aujourd'hui, de nombreux services, comme les banques, les administrations ou la recherche d'emploi, passent presque uniquement par Internet. Vivre sans technologie peut donc conduire à l'isolement et compliquer beaucoup la vie quotidienne.",
"En somme, renoncer complètement à la technologie est difficile, mais nous pourrions tous nous inspirer de ce choix en nous accordant régulièrement des moments de déconnexion."],
["vivre sans technologie | to live tech-free","la dépendance aux écrans | screen addiction","se libérer de | to free oneself from","se reposer | to rest","la vie privée | privacy","l'exposition | exposure","l'isolement | isolation","renoncer à | to give up","s'inspirer de | to take inspiration from","la déconnexion | unplugging"],
["Vivre sans écrans libère du temps.","On se sent moins stressé.","Beaucoup de services sont en ligne.","On risque l'isolement.","Se déconnecter de temps en temps fait du bien."],
["Infinitif sujet | Vivre sans technologie permet de se libérer.","Ne … presque uniquement | …passent presque uniquement par Internet.","Conditionnel | Nous pourrions tous nous inspirer de ce choix.","Gérondif | …en nous accordant des moments de déconnexion."])

add(250, [
"Dans un monde de plus en plus globalisé, on se demande souvent s'il est nécessaire d'avoir une expérience à l'étranger au cours de sa carrière.",
"Pour ma part, je pense que c'est un véritable atout, mais pas une obligation.",
"D'abord, travailler à l'étranger développe des compétences très recherchées : parler plusieurs langues, s'adapter à une autre culture, travailler avec des personnes d'origines différentes. Ces qualités sont précieuses dans les entreprises internationales.",
"Ensuite, une expérience à l'étranger change la façon de voir les choses. On découvre d'autres méthodes de travail et on revient souvent avec de nouvelles idées.",
"Certes, de nombreuses personnes réussissent très bien leur carrière sans jamais quitter leur pays, notamment dans les métiers locaux comme l'enseignement ou la santé. De plus, partir à l'étranger n'est pas toujours possible pour des raisons familiales ou financières.",
"En définitive, une expérience à l'étranger enrichit une carrière, mais il ne faudrait pas qu'elle devienne une condition pour réussir."],
["une carrière | career","une expérience à l'étranger | international experience","globalisé(e) | globalised","un atout | asset","recherché(e) | sought-after","une méthode de travail | way of working","une entreprise internationale | international company","l'enseignement | teaching","une raison familiale | family reason","une condition | requirement"],
["L'expérience à l'étranger est un atout.","On développe des compétences rares.","On revient avec de nouvelles idées.","On peut réussir sans partir.","Ce ne doit pas être une obligation."],
["De plus en plus + adjectif | …dans un monde de plus en plus globalisé.","Sans + infinitif | …sans jamais quitter leur pays.","Ne pas toujours | Partir n'est pas toujours possible.","Il ne faudrait pas que + subjonctif | Il ne faudrait pas qu'elle devienne une condition."])

add(251, [
"Dans de nombreux pays, de plus en plus de personnes âgées continuent à travailler après l'âge de la retraite. Est-ce une bonne chose pour la société ?",
"Pour ma part, je pense que c'est positif, à condition que ce soit un choix et non une obligation.",
"D'abord, les travailleurs âgés possèdent une expérience et des savoir-faire précieux. Ils peuvent former les plus jeunes et transmettre leurs connaissances, ce qui profite à toute l'entreprise.",
"Ensuite, dans des pays comme le Canada, où la population vieillit, le travail des seniors aide à compenser le manque de main-d'œuvre et à financer les retraites.",
"Certes, si les personnes âgées travaillent parce que leur pension est trop faible, c'est plutôt le signe d'un problème social. Il est vrai aussi que certains métiers sont trop pénibles pour être exercés tard.",
"En somme, le travail des personnes âgées est une bonne chose quand il est choisi ; il faudrait donc garantir des retraites suffisantes pour que personne ne soit obligé de travailler."],
["une personne âgée | senior","l'âge de la retraite | retirement age","le savoir-faire | know-how","former | to train","transmettre | to pass on","vieillir | to age","la main-d'œuvre | workforce","une pension | pension","pénible | strenuous","garantir | to guarantee"],
["Les seniors ont de l'expérience.","Ils peuvent former les jeunes.","Ils aident à combler le manque de travailleurs.","Certains travaillent par obligation.","Il faut des retraites suffisantes."],
["À condition que + subjonctif | …à condition que ce soit un choix.","Pronom relatif « où » | …des pays où la population vieillit.","Si + présent | Si les personnes âgées travaillent parce que leur pension est faible, c'est un problème.","Pour que + subjonctif | …pour que personne ne soit obligé de travailler."])

add(252, [
"Le métier d'enseignant est essentiel, mais il attire de moins en moins de candidats. Pourquoi peut-il faire peur ?",
"Selon moi, cette peur s'explique par la charge de travail, les conditions difficiles et le manque de reconnaissance.",
"D'abord, enseigner demande énormément de travail en dehors de la classe : préparer les cours, corriger les copies, rencontrer les parents. Beaucoup d'enseignants travaillent le soir et le week-end, si bien que leur vie personnelle en souffre.",
"Ensuite, les classes sont souvent nombreuses et les élèves très différents. Gérer la discipline, aider les élèves en difficulté et répondre aux attentes des parents peut être épuisant. Certains enseignants se sentent même parfois peu respectés.",
"Certes, c'est aussi un métier passionnant, qui permet de transmettre des connaissances et de voir les élèves progresser. Beaucoup d'enseignants disent qu'ils ne changeraient de métier pour rien au monde.",
"En définitive, le métier d'enseignant peut faire peur, mais il faudrait que la société le valorise davantage, avec de meilleurs salaires et plus de soutien."],
["un enseignant | teacher","la charge de travail | workload","corriger des copies | to mark papers","la discipline | discipline","un élève en difficulté | struggling student","les attentes | expectations","épuisant(e) | exhausting","la reconnaissance | recognition","passionnant(e) | fascinating","valoriser | to value"],
["Enseigner demande beaucoup de travail.","Les classes sont nombreuses.","Les enseignants manquent de reconnaissance.","C'est un métier passionnant.","Il faut mieux valoriser les enseignants."],
["Si bien que | …si bien que leur vie personnelle en souffre.","Infinitifs sujets | Gérer la discipline peut être épuisant.","Conditionnel | Ils ne changeraient de métier pour rien au monde.","Il faudrait que + subjonctif | Il faudrait que la société le valorise davantage."])

add(253, [
"Beaucoup de gens disent que leur animal de compagnie les rend heureux. Les animaux peuvent-ils vraiment contribuer à notre bonheur ?",
"Pour ma part, je suis convaincu(e) que oui.",
"D'abord, les animaux offrent un amour inconditionnel. Un chien qui nous accueille avec joie chaque soir ou un chat qui vient se blottir contre nous apporte beaucoup de réconfort, surtout dans les moments difficiles.",
"Ensuite, plusieurs études montrent que la présence d'un animal réduit le stress, la tension et le sentiment de solitude. Certains hôpitaux et maisons de retraite utilisent même des animaux pour aider les patients.",
"Certes, s'occuper d'un animal demande du temps, de l'argent et des responsabilités, ce qui peut devenir une source de stress. Il est vrai aussi que le bonheur humain dépend surtout des relations avec les autres.",
"En définitive, les animaux peuvent rendre l'être humain plus heureux, à condition qu'on les traite avec respect et qu'on soit prêt à s'en occuper."],
["un animal de compagnie | pet","le bonheur | happiness","un amour inconditionnel | unconditional love","se blottir | to snuggle","le réconfort | comfort","la tension | blood pressure","la solitude | loneliness","une maison de retraite | care home","une responsabilité | responsibility","traiter | to treat"],
["Les animaux donnent de l'amour.","Ils réduisent le stress.","Ils aident les malades.","Ils demandent du temps.","Il faut les respecter."],
["Relatif « qui » | Un chien qui nous accueille apporte du réconfort.","Même | Certains hôpitaux utilisent même des animaux.","Relatif « ce qui » | …ce qui peut devenir une source de stress.","À condition que + subjonctif | …à condition qu'on les traite avec respect."])

add(254, [
"Trouver un premier emploi est souvent difficile pour les jeunes. Comment peuvent-ils s'y prendre pour réussir ?",
"Selon moi, ils doivent surtout gagner de l'expérience, développer leur réseau et bien présenter leurs compétences.",
"D'abord, il est important d'accumuler de l'expérience dès les études : stages, emplois d'été ou bénévolat. Même un petit emploi montre aux employeurs qu'on est responsable et motivé.",
"Ensuite, le réseau est essentiel, surtout au Canada, où beaucoup de postes ne sont jamais publiés. En participant à des événements professionnels, en utilisant LinkedIn ou en parlant avec d'anciens camarades, un jeune peut découvrir des opportunités cachées.",
"Certes, même avec ces efforts, il faut parfois être patient et accepter un premier poste moins intéressant. Il est vrai aussi que certains employeurs ne font pas assez confiance aux débutants.",
"En somme, pour trouver du travail, un jeune doit être actif, persévérant et ouvert ; il faudrait aussi que les entreprises acceptent davantage de former des débutants."],
["un premier emploi | first job","s'y prendre | to go about it","un stage | internship","un emploi d'été | summer job","le bénévolat | volunteering","le réseau | network","un poste | job","un événement professionnel | networking event","une opportunité cachée | hidden opportunity","persévérant(e) | persistent"],
["Il faut gagner de l'expérience tôt.","Le réseau est essentiel.","Il faut savoir se présenter.","Il faut être patient.","Les entreprises doivent former les jeunes."],
["Pronom relatif « où » | …au Canada, où beaucoup de postes ne sont jamais publiés.","Gérondif | En participant à des événements, un jeune découvre des opportunités.","Il est vrai aussi que | Il est vrai aussi que certains employeurs ne font pas confiance aux débutants.","Il faudrait que + subjonctif | Il faudrait que les entreprises acceptent de former des débutants."])

add(255, [
"Dans de nombreuses villes, la circulation automobile pose des problèmes de pollution, de bruit et d'embouteillages. Faut-il la limiter ?",
"Pour ma part, je suis d'accord, à condition de proposer de bonnes alternatives.",
"D'abord, moins de voitures signifie un air plus pur et moins de bruit, ce qui améliore la santé et la qualité de vie des habitants. Les villes qui ont limité la circulation, comme certaines rues piétonnes à Montréal, sont devenues beaucoup plus agréables.",
"Ensuite, la place libérée peut servir à créer des pistes cyclables, des parcs ou des terrasses. La ville devient alors un espace de rencontre plutôt qu'un lieu de passage.",
"Certes, pour beaucoup de gens, la voiture reste indispensable, surtout pour ceux qui habitent loin, qui ont des enfants ou des problèmes de mobilité. Limiter la circulation sans développer les transports en commun serait injuste.",
"En définitive, il est nécessaire de limiter la circulation en ville, mais il faudrait d'abord améliorer les transports collectifs pour que chacun puisse se déplacer facilement."],
["la circulation | traffic","un embouteillage | traffic jam","la pollution | pollution","le bruit | noise","une rue piétonne | pedestrian street","une piste cyclable | bike lane","un lieu de passage | thoroughfare","la mobilité | mobility","les transports collectifs | public transit","se déplacer | to get around"],
["Moins de voitures, c'est moins de pollution.","Les rues piétonnes sont agréables.","La voiture reste indispensable pour certains.","Il faut développer les transports en commun.","La ville devient plus vivable."],
["À condition de + infinitif | …à condition de proposer de bonnes alternatives.","Plutôt que | …un espace de rencontre plutôt qu'un lieu de passage.","Conditionnel | Limiter la circulation sans transports serait injuste.","Pour que + subjonctif | …pour que chacun puisse se déplacer."])

add(256, [
"Internet fait aujourd'hui partie de notre quotidien. Que peut-on en penser, de manière générale ?",
"Pour ma part, je pense qu'Internet est l'une des plus grandes inventions de notre époque, mais qu'il faut l'utiliser avec prudence.",
"D'abord, Internet a démocratisé l'accès au savoir et à l'information. N'importe qui peut apprendre une langue, suivre un cours universitaire ou consulter des milliers de livres gratuitement. Pour moi, il a été essentiel dans mon apprentissage du français.",
"Ensuite, il a transformé notre façon de communiquer, de travailler et de consommer. On peut parler à sa famille à l'autre bout du monde, travailler à distance ou faire ses courses en quelques clics.",
"Certes, Internet comporte aussi des dangers : la dépendance, les fausses informations, le cyberharcèlement ou la surveillance de nos données personnelles. Il peut aussi isoler certaines personnes.",
"En somme, Internet est un formidable outil, mais il faudrait que chacun apprenne à l'utiliser de manière critique et équilibrée."],
["Internet | the Internet","une invention | invention","démocratiser | to democratise","l'accès au savoir | access to knowledge","gratuitement | for free","communiquer | to communicate","consommer | to consume","la dépendance | addiction","les données personnelles | personal data","critique | critical"],
["Internet donne accès au savoir.","Il change notre façon de vivre.","Il comporte des dangers.","Il peut isoler.","Il faut l'utiliser avec équilibre."],
["Superlatif | …l'une des plus grandes inventions de notre époque.","Pronom « en » | Que peut-on en penser ?","N'importe qui | N'importe qui peut apprendre une langue.","Il faudrait que + subjonctif | Il faudrait que chacun apprenne à l'utiliser."])

add(257, [
"On dit souvent que le temps passé devant la télévision est du temps perdu. Cette affirmation me paraît trop catégorique.",
"Pour ma part, je pense que cela dépend de ce qu'on regarde et du temps qu'on y passe.",
"D'abord, la télévision peut être instructive. Les documentaires, les reportages et les émissions culturelles permettent d'apprendre beaucoup. Regarder les nouvelles en français m'aide aussi à améliorer ma compréhension.",
"Ensuite, la télévision a une fonction de détente. Après une journée fatigante, regarder un bon film ou une série permet de se reposer, ce qui n'est pas du temps perdu.",
"Certes, passer des heures à zapper sans but ou à regarder des émissions sans intérêt est une vraie perte de temps. Si l'on regarde la télévision tous les soirs pendant des heures, on a moins de temps pour lire, faire du sport ou voir ses proches.",
"En définitive, le temps passé devant la télévision n'est pas forcément perdu, à condition de choisir ses programmes et de limiter sa durée."],
["la télévision | TV","du temps perdu | wasted time","catégorique | absolute","instructif / instructive | educational","un reportage | report","la détente | relaxation","se reposer | to rest","zapper | to channel-surf","sans but | aimlessly","limiter | to limit"],
["La télé peut être instructive.","Elle permet de se détendre.","Zapper sans but est une perte de temps.","Il faut choisir ses programmes.","Il faut limiter son temps d'écran."],
["Relatif « ce que » | Cela dépend de ce qu'on regarde.","Infinitif sujet | Regarder les nouvelles m'aide à améliorer ma compréhension.","Si + présent | Si l'on regarde la télé tous les soirs, on a moins de temps.","À condition de + infinitif | …à condition de choisir ses programmes."])

add(258, [
"Les enfants utilisent Internet et les réseaux sociaux de plus en plus tôt. Faut-il pour autant enseigner ces technologies à l'école ?",
"Pour ma part, je suis convaincu(e) que oui : l'école doit apprendre aux enfants à les utiliser de façon responsable.",
"D'abord, les enfants utilisent déjà ces outils, souvent sans en connaître les dangers. À l'école, ils peuvent apprendre à protéger leurs données personnelles, à reconnaître une fausse information et à réagir face au cyberharcèlement.",
"Ensuite, la maîtrise du numérique est indispensable pour les études et le travail. Savoir faire des recherches efficaces, utiliser un logiciel ou programmer donne un avantage important dans le monde professionnel.",
"Certes, certains parents craignent que l'école encourage encore plus l'usage des écrans. Il est vrai aussi que les enseignants ne sont pas toujours formés pour enseigner ces compétences.",
"En définitive, il faut enseigner les nouvelles technologies à l'école, mais il faudrait que cet enseignement mette l'accent sur l'esprit critique plutôt que sur le simple usage des outils."],
["enseigner | to teach","les nouvelles technologies | new technologies","les réseaux sociaux | social media","les données personnelles | personal data","une fausse information | fake news","le cyberharcèlement | cyberbullying","la maîtrise du numérique | digital literacy","un logiciel | software","programmer | to code","mettre l'accent sur | to emphasise"],
["Les enfants utilisent déjà ces outils.","Ils doivent connaître les dangers.","Le numérique est indispensable au travail.","Les enseignants doivent être formés.","L'esprit critique est essentiel."],
["Sans + infinitif + en | …sans en connaître les dangers.","Infinitifs sujets | Savoir faire des recherches donne un avantage.","Craindre que + subjonctif | Certains parents craignent que l'école encourage l'usage des écrans.","Il faudrait que + subjonctif | Il faudrait que cet enseignement mette l'accent sur l'esprit critique."])

add(259, [
"Beaucoup d'enfants et d'adolescents veulent être sur les réseaux sociaux comme leurs amis. Les parents doivent-ils les laisser faire ?",
"Pour ma part, je pense qu'il faut le permettre progressivement, selon l'âge, et toujours avec un accompagnement.",
"D'abord, les réseaux sociaux présentent de vrais risques pour les jeunes : cyberharcèlement, contenus inappropriés, pression sur l'apparence et dépendance. Les enfants de moins de treize ans ne sont généralement pas assez matures pour y faire face.",
"Ensuite, interdire complètement les réseaux sociaux aux adolescents peut les isoler de leurs amis ou les pousser à les utiliser en cachette. Il vaut mieux leur apprendre à s'en servir prudemment.",
"Certes, il est difficile pour les parents de tout contrôler, surtout s'ils connaissent mal ces plateformes. C'est pourquoi le dialogue est essentiel : parler avec son enfant de ce qu'il voit en ligne protège souvent mieux qu'une interdiction.",
"En définitive, les parents peuvent laisser leurs enfants utiliser les réseaux sociaux à partir d'un certain âge, à condition de fixer des règles et de rester attentifs."],
["les réseaux sociaux | social media","un adolescent | teenager","le cyberharcèlement | cyberbullying","un contenu inapproprié | inappropriate content","la pression | pressure","mature | mature","en cachette | secretly","prudemment | carefully","le dialogue | dialogue","attentif / attentive | attentive"],
["Les réseaux sociaux ont des risques.","Les jeunes enfants ne sont pas prêts.","Interdire peut isoler.","Le dialogue protège.","Il faut fixer des règles."],
["Faire face à + y | …pour y faire face.","Il vaut mieux | Il vaut mieux leur apprendre à s'en servir prudemment.","Infinitif sujet | Parler avec son enfant protège mieux qu'une interdiction.","À condition de + infinitif | …à condition de fixer des règles."])

add(260, [
"Depuis la pandémie, le télétravail s'est beaucoup développé. Certains pensent que tout le monde devrait avoir la possibilité de travailler à distance.",
"Pour ma part, je trouve cette idée séduisante, mais elle n'est pas réaliste pour tous les métiers.",
"D'abord, le télétravail apporte de nombreux avantages : moins de temps dans les transports, plus de flexibilité et un meilleur équilibre entre vie professionnelle et vie familiale. Il serait juste que tous ceux dont le travail le permet puissent en profiter.",
"Ensuite, le télétravail permet de vivre plus loin des grandes villes, où les logements sont souvent trop chers, et réduit la pollution liée aux trajets.",
"Certes, de nombreux métiers ne peuvent pas se faire à distance : un infirmier, un cuisinier ou un chauffeur doivent être présents. Cela crée d'ailleurs une certaine inégalité entre les travailleurs.",
"En définitive, tout le monde ne peut pas travailler à distance, mais il faudrait que chaque personne dont le poste le permet ait au moins le choix de télétravailler quelques jours par semaine."],
["travailler à distance | to work remotely","le télétravail | remote work","séduisant(e) | appealing","réaliste | realistic","la flexibilité | flexibility","l'équilibre | balance","un trajet | commute","présent(e) | on site","une inégalité | inequality","un poste | job"],
["Le télétravail donne de la flexibilité.","Il réduit les trajets.","Tous les métiers ne le permettent pas.","Cela crée des inégalités.","Il faudrait au moins avoir le choix."],
["Il serait juste que + subjonctif | Il serait juste que tous ceux dont le travail le permet puissent en profiter.","Pronom relatif « dont » | …ceux dont le travail le permet.","Pronom relatif « où » | …des grandes villes, où les logements sont trop chers.","Il faudrait que + subjonctif | Il faudrait que chaque personne ait le choix."])

add(261, [
"On dit souvent que pour comprendre vraiment la culture d'un pays, il faut parler sa langue. Je me pose souvent cette question en apprenant le français.",
"Pour ma part, je suis plutôt d'accord : la langue est une clé essentielle pour comprendre une culture en profondeur.",
"D'abord, la langue contient la façon de penser d'un peuple. Certaines expressions québécoises, comme « avoir de la misère » ou « tiguidou », ne se traduisent pas facilement et révèlent un humour et une manière de voir le monde.",
"Ensuite, parler la langue permet d'accéder directement à la littérature, aux chansons, aux films et surtout aux conversations avec les habitants. Sans elle, on dépend des traductions, qui perdent souvent une partie du sens.",
"Certes, on peut découvrir une culture sans parler la langue, grâce à la cuisine, à l'art ou aux traditions. Beaucoup de touristes apprécient un pays sans en connaître la langue. Il n'en reste pas moins que leur compréhension reste superficielle.",
"En définitive, parler la langue n'est pas obligatoire pour aimer un pays, mais c'est indispensable pour le comprendre vraiment."],
["la culture | culture","en profondeur | in depth","une expression | expression","se traduire | to be translated","révéler | to reveal","accéder à | to access","la littérature | literature","une traduction | translation","le sens | meaning","superficiel(le) | superficial"],
["La langue révèle une façon de penser.","Certaines expressions ne se traduisent pas.","La langue donne accès à la littérature.","On peut aimer un pays sans parler sa langue.","Pour comprendre vraiment, il faut la langue."],
["Pronominal passif | Certaines expressions ne se traduisent pas facilement.","Relatif « qui » | …des traductions, qui perdent une partie du sens.","Sans + infinitif + en | …sans en connaître la langue.","Mise en relief | C'est indispensable pour le comprendre vraiment."])

add(262, [
"Vivre à l'étranger change profondément la vie des immigrés. Mais qu'est-ce que cette expérience leur apporte vraiment ?",
"Selon moi, elle apporte surtout de nouvelles opportunités, une ouverture d'esprit et une meilleure connaissance de soi.",
"D'abord, la vie à l'étranger offre souvent de meilleures conditions : un emploi plus stable, un salaire plus élevé, une meilleure éducation pour les enfants ou plus de sécurité. Pour beaucoup, c'est l'occasion de construire un avenir meilleur.",
"Ensuite, elle ouvre l'esprit. En découvrant une nouvelle langue et d'autres façons de vivre, on devient plus tolérant et plus curieux. On apprend aussi à relativiser ses propres habitudes.",
"Certes, vivre loin de chez soi n'est pas toujours facile : cela oblige à affronter des difficultés : la solitude, les démarches, parfois le racisme. Mais en les surmontant, on découvre en soi une force qu'on ne soupçonnait pas.",
"En somme, la vie à l'étranger apporte beaucoup aux immigrés, à condition d'accepter les défis qu'elle impose."],
["un immigré | immigrant","une opportunité | opportunity","l'ouverture d'esprit | open-mindedness","la connaissance de soi | self-knowledge","stable | stable","la sécurité | safety","tolérant(e) | tolerant","relativiser | to put into perspective","surmonter | to overcome","soupçonner | to suspect"],
["La vie à l'étranger offre des opportunités.","Elle ouvre l'esprit.","On apprend à relativiser.","On découvre sa propre force.","Il faut accepter les défis."],
["Gérondif | En découvrant une nouvelle langue, on devient plus tolérant.","Gérondif + pronom | En les surmontant, on découvre une force.","Relatif « qu' » + imparfait | …une force qu'on ne soupçonnait pas.","À condition de + infinitif | …à condition d'accepter les défis."])

add(263, [
"Après des années à l'étranger, certaines personnes décident de revenir vivre dans leur pays d'origine. Pour quelles raisons font-elles ce choix ?",
"Selon moi, les raisons principales sont familiales, affectives et parfois professionnelles.",
"D'abord, beaucoup reviennent pour se rapprocher de leur famille, par exemple pour s'occuper de parents âgés ou pour que leurs enfants grandissent près de leurs grands-parents. L'éloignement devient parfois trop difficile avec le temps.",
"Ensuite, le mal du pays peut être très fort. Même après des années, certaines personnes ne se sentent jamais complètement chez elles à l'étranger, et elles ont envie de retrouver leur langue, leur cuisine et leurs amis d'enfance.",
"Certes, il y a aussi des raisons pratiques : une offre d'emploi intéressante dans leur pays, la retraite, ou des difficultés d'intégration à l'étranger. Il est vrai que le retour n'est pas toujours facile, car le pays a changé pendant leur absence.",
"En définitive, revenir dans son pays est souvent un choix du cœur, motivé par le besoin de retrouver ses racines et ses proches."],
["revenir | to return","le pays d'origine | home country","se rapprocher de | to be closer to","des parents âgés | elderly parents","l'éloignement | distance","le mal du pays | homesickness","se sentir chez soi | to feel at home","une offre d'emploi | job offer","l'absence | absence","les racines | roots"],
["Beaucoup reviennent pour leur famille.","Le mal du pays peut être fort.","Certains reviennent pour la retraite.","Le retour n'est pas toujours facile.","On retrouve ses racines."],
["Pour que + subjonctif | …pour que leurs enfants grandissent près de leurs grands-parents.","Ne … jamais complètement | …ne se sentent jamais complètement chez elles.","Car (cause) | …car le pays a changé pendant leur absence.","Participe passé | …un choix du cœur, motivé par le besoin de retrouver ses racines."])

add(264, [
"On accuse souvent les jeux vidéo de rendre les jeunes violents. Cette idée revient après chaque fait divers, mais est-elle fondée ?",
"Pour ma part, je ne pense pas que les jeux vidéo provoquent directement des comportements violents, même si certains jeux posent question.",
"D'abord, la plupart des études scientifiques ne montrent pas de lien clair entre les jeux vidéo et la violence réelle. Des millions de personnes jouent à des jeux d'action sans jamais devenir violentes.",
"Ensuite, la violence s'explique surtout par d'autres facteurs : l'environnement familial, la pauvreté, les problèmes psychologiques. Accuser les jeux vidéo, c'est parfois éviter de s'intéresser aux vraies causes.",
"Certes, certains jeux très violents ne sont pas adaptés aux enfants, et jouer trop longtemps peut rendre irritable ou isoler. C'est pourquoi il existe des classifications par âge, que les parents devraient respecter.",
"En définitive, les jeux vidéo ne rendent pas violents en eux-mêmes, mais il faudrait que les parents contrôlent le type de jeux et le temps que leurs enfants y consacrent."],
["un jeu vidéo | video game","un comportement violent | violent behaviour","un fait divers | news story","fondé(e) | well-founded","une étude scientifique | scientific study","un lien | link","un facteur | factor","l'environnement familial | family environment","irritable | irritable","une classification par âge | age rating"],
["Aucune étude ne prouve un lien clair.","La violence a d'autres causes.","Certains jeux ne sont pas pour les enfants.","Il faut respecter les classifications.","Les parents doivent contrôler le temps de jeu."],
["Je ne pense pas que + subjonctif | Je ne pense pas que les jeux vidéo provoquent des comportements violents.","Mise en relief (infinitif) | Accuser les jeux vidéo, c'est éviter les vraies causes.","Relatif « que » + conditionnel | …des classifications, que les parents devraient respecter.","Il faudrait que + subjonctif | Il faudrait que les parents contrôlent le type de jeux."])

add(265, [
"On se demande parfois s'il est plus agréable de travailler dans une équipe composée surtout de femmes ou surtout d'hommes. Cette question repose sur certains stéréotypes.",
"Pour ma part, je n'ai pas de préférence : je pense que les meilleures équipes sont mixtes.",
"D'abord, la mixité apporte une diversité de points de vue. Les hommes et les femmes n'ont pas toujours les mêmes expériences de vie, et cette différence enrichit les discussions et la prise de décision.",
"Ensuite, plusieurs études montrent que les équipes mixtes sont souvent plus créatives et plus performantes. Dans mon ancienne équipe, qui comptait autant d'hommes que de femmes, l'ambiance était équilibrée et respectueuse.",
"Certes, certaines personnes se sentent plus à l'aise avec des collègues du même sexe. Il est vrai aussi que la qualité d'une équipe dépend surtout de la personnalité de chacun, et non du sexe.",
"En définitive, plutôt que de choisir entre une équipe féminine ou masculine, il vaudrait mieux favoriser la mixité et le respect mutuel."],
["une équipe | team","féminin(e) | female","masculin(e) | male","un stéréotype | stereotype","mixte | mixed","un point de vue | viewpoint","la prise de décision | decision-making","performant(e) | high-performing","à l'aise | comfortable","le respect mutuel | mutual respect"],
["Les équipes mixtes sont plus créatives.","La diversité enrichit les discussions.","La personnalité compte plus que le sexe.","Il faut éviter les stéréotypes.","Le respect est essentiel."],
["Superlatif | Les meilleures équipes sont mixtes.","Relatif « qui » | Mon ancienne équipe, qui comptait autant d'hommes que de femmes.","Comparatif d'égalité | …autant d'hommes que de femmes.","Il vaudrait mieux + infinitif | Il vaudrait mieux favoriser la mixité."])

add(266, [
"Paradoxalement, à une époque où nous sommes tous connectés, beaucoup de gens souffrent de solitude. Comment l'expliquer ?",
"Selon moi, cette solitude s'explique par nos modes de vie modernes, l'éloignement des familles et l'usage excessif des écrans.",
"D'abord, nos vies sont de plus en plus rapides et individualistes. On travaille beaucoup, on déménage souvent, et on a moins de temps pour entretenir des relations. Dans les grandes villes, on peut vivre des années sans connaître ses voisins.",
"Ensuite, les familles sont souvent dispersées, surtout chez les immigrants comme moi, qui vivent loin de leurs proches. Les personnes âgées, elles, se retrouvent parfois seules après le départ de leurs enfants ou la perte de leur conjoint.",
"Certes, les réseaux sociaux nous permettent de rester en contact. Toutefois, ces relations virtuelles remplacent parfois les vraies rencontres, si bien qu'on peut avoir des centaines d'amis en ligne et se sentir seul.",
"En définitive, la solitude est un vrai problème de société ; il faudrait que chacun fasse l'effort de créer des liens, et que les villes favorisent les lieux de rencontre."],
["la solitude | loneliness","connecté(e) | connected","un mode de vie | lifestyle","individualiste | individualistic","entretenir des relations | to maintain relationships","dispersé(e) | scattered","la perte | loss","un conjoint | spouse","virtuel(le) | virtual","un lieu de rencontre | meeting place"],
["Nos vies sont trop rapides.","Les familles sont dispersées.","Les personnes âgées sont souvent seules.","Les réseaux sociaux ne remplacent pas les rencontres.","Il faut créer des liens."],
["Paradoxalement | Paradoxalement, beaucoup de gens souffrent de solitude.","Mise en relief (pronom tonique) | Les personnes âgées, elles, se retrouvent seules.","Si bien que | …si bien qu'on peut avoir des centaines d'amis en ligne et se sentir seul.","Il faudrait que + subjonctif | Il faudrait que chacun fasse l'effort de créer des liens."])

# ---- Batch 14 (6 Dec 2026): questions 267–290 ----
for a, b in [('269', '76'), ('277', '149'), ('285', '143'), ('286', '145'), ('288', '166'), ('289', '78'), ('290', '161')]:
    M[a] = M[b]   # same subject as an earlier question

add(267, [
"Les voyages, surtout en avion, ont un impact important sur le climat. Faut-il pour autant arrêter de voyager pour protéger la planète ?",
"Pour ma part, je ne pense pas qu'il faille arrêter de voyager, mais il faudrait voyager autrement.",
"D'abord, il est vrai que l'avion est très polluant. Un seul vol long-courrier peut émettre autant de CO2 qu'une année de chauffage. Multiplier les week-ends en avion n'est donc pas raisonnable.",
"Ensuite, les voyages ont une grande valeur : ils permettent de découvrir d'autres cultures, de rencontrer des gens et de faire vivre des millions de travailleurs du tourisme. Pour les immigrants, voyager permet aussi de revoir sa famille.",
"Certes, si tout le monde continue à voyager comme aujourd'hui, les objectifs climatiques ne seront pas atteints. C'est pourquoi il faut changer nos habitudes : partir moins souvent mais plus longtemps, privilégier le train et découvrir des destinations proches.",
"En définitive, plutôt que d'arrêter de voyager, il vaudrait mieux voyager de manière plus responsable et plus réfléchie."],
["voyager | to travel","polluant(e) | polluting","un vol long-courrier | long-haul flight","émettre | to emit","le chauffage | heating","découvrir | to discover","le tourisme | tourism","un objectif climatique | climate target","privilégier | to favour","responsable | responsible"],
["L'avion pollue beaucoup.","Les voyages ont une grande valeur.","Il faut voyager moins souvent.","Le train est une bonne alternative.","Voyager de façon responsable."],
["Je ne pense pas qu'il faille | Je ne pense pas qu'il faille arrêter de voyager.","Comparatif d'égalité | …autant de CO2 qu'une année de chauffage.","Si + présent → futur | Si tout le monde continue, les objectifs ne seront pas atteints.","Il vaudrait mieux + infinitif | Il vaudrait mieux voyager de manière responsable."])

add(268, [
"Beaucoup de parents pensent que de bons résultats scolaires sont la clé de la réussite. Mais garantissent-ils vraiment une vie réussie ?",
"Pour ma part, je pense qu'ils aident beaucoup, mais qu'ils ne garantissent rien.",
"D'abord, de bonnes notes ouvrent des portes : elles permettent d'entrer dans de bonnes universités et d'accéder à des métiers bien payés. Elles montrent aussi qu'un élève est capable de travailler et de persévérer.",
"Ensuite, la réussite dans la vie dépend de nombreux autres facteurs : la motivation, la créativité, les relations humaines, la capacité à s'adapter. Certains excellents élèves ont du mal dans le monde du travail, tandis que d'autres, moins brillants à l'école, réussissent très bien.",
"Certes, dans certaines professions, les diplômes et les résultats restent indispensables. Il est vrai aussi que les bonnes notes donnent confiance. Néanmoins, réussir sa vie ne se résume pas à réussir ses examens.",
"En définitive, les résultats scolaires sont un bon point de départ, mais la réussite dépend surtout de ce qu'on fait ensuite et de ce qu'on considère comme une vie réussie."],
["les résultats scolaires | school results","garantir | to guarantee","la réussite | success","ouvrir des portes | to open doors","persévérer | to persevere","la créativité | creativity","s'adapter | to adapt","brillant(e) | bright","se résumer à | to come down to","un point de départ | starting point"],
["Les bonnes notes ouvrent des portes.","Elles ne garantissent rien.","La motivation compte beaucoup.","Certains réussissent sans être brillants à l'école.","Réussir sa vie, c'est différent pour chacun."],
["Tandis que (opposition) | …tandis que d'autres réussissent très bien.","Néanmoins | Néanmoins, réussir sa vie ne se résume pas à réussir ses examens.","Relatif « ce que » | …ce qu'on fait ensuite.","Considérer comme | …ce qu'on considère comme une vie réussie."])

add(270, [
"Économiser l'eau et l'électricité à la maison est un enjeu important, à la fois pour la planète et pour le budget des familles.",
"Selon moi, il existe de nombreuses stratégies simples, et leurs bénéfices sont à la fois environnementaux et économiques.",
"D'abord, quelques gestes quotidiens permettent de réduire la consommation d'eau : prendre des douches courtes, fermer le robinet en se brossant les dents, réparer les fuites et utiliser le lave-vaisselle seulement quand il est plein.",
"Ensuite, pour l'électricité, on peut éteindre les lumières en quittant une pièce, débrancher les appareils en veille, baisser un peu le chauffage la nuit et choisir des ampoules et des appareils économes. Au Canada, l'isolation des fenêtres fait aussi une grande différence en hiver.",
"Certes, certains investissements, comme une meilleure isolation ou des appareils neufs, coûtent cher au départ. Il n'en reste pas moins qu'ils sont vite rentabilisés grâce à des factures plus basses, et que l'État offre souvent des subventions.",
"En somme, économiser l'eau et l'électricité est à la portée de tous ; ces petits gestes protègent l'environnement tout en allégeant les factures."],
["économiser | to save","la consommation | consumption","un robinet | tap","une fuite | leak","le lave-vaisselle | dishwasher","débrancher | to unplug","en veille | on standby","une ampoule | light bulb","l'isolation | insulation","une facture | bill"],
["Les douches courtes économisent l'eau.","Il faut éteindre les lumières.","Débrancher les appareils en veille.","L'isolation est rentable.","Les petits gestes allègent les factures."],
["Gérondif | …fermer le robinet en se brossant les dents.","Quand + présent | …seulement quand il est plein.","Il n'en reste pas moins que | Il n'en reste pas moins qu'ils sont vite rentabilisés.","Tout en + participe | …tout en allégeant les factures."])

add(271, [
"Dans le monde professionnel, la tenue vestimentaire a longtemps été très importante. Avec le télétravail, cette question se pose différemment.",
"Pour ma part, je pense que le choix des vêtements reste important, même à distance, mais d'une façon plus souple.",
"D'abord, au bureau, les vêtements donnent une première impression. Une tenue soignée montre du respect envers les clients et les collègues, et elle peut renforcer la crédibilité, surtout lors d'un entretien ou d'une réunion importante.",
"Ensuite, même en télétravail, s'habiller correctement aide à se mettre dans un état d'esprit professionnel. Beaucoup de gens disent qu'ils sont plus concentrés quand ils ne restent pas en pyjama toute la journée. Et lors des visioconférences, l'image compte toujours.",
"Certes, le télétravail a rendu les codes vestimentaires plus décontractés, et c'est une bonne chose : être à l'aise permet aussi de mieux travailler. Il n'est pas nécessaire de porter un costume pour répondre à des courriels.",
"En définitive, le choix des vêtements reste important dans un cadre professionnel, mais l'essentiel est d'adapter sa tenue au contexte."],
["une tenue vestimentaire | outfit","le télétravail | remote work","souple | flexible","la première impression | first impression","soigné(e) | neat","la crédibilité | credibility","un état d'esprit | mindset","une visioconférence | video call","un code vestimentaire | dress code","décontracté(e) | casual"],
["Les vêtements donnent une première impression.","S'habiller aide à se concentrer.","L'image compte en visioconférence.","Le télétravail rend les codes plus souples.","Il faut s'adapter au contexte."],
["Infinitif sujet | S'habiller correctement aide à se mettre dans un état d'esprit professionnel.","Quand + présent | …quand ils ne restent pas en pyjama.","Il n'est pas nécessaire de | Il n'est pas nécessaire de porter un costume.","L'essentiel est de + infinitif | L'essentiel est d'adapter sa tenue au contexte."])

add(272, [
"Lors d'une catastrophe naturelle ou d'un événement dramatique, Internet joue un rôle de plus en plus important. Peut-on dire qu'il favorise la solidarité ?",
"Pour ma part, je suis convaincu(e) qu'Internet est devenu un outil essentiel de solidarité.",
"D'abord, il permet de diffuser rapidement des informations vitales : zones dangereuses, centres d'hébergement, besoins des secours. Pendant les feux de forêt au Canada, les réseaux sociaux ont aidé des milliers de personnes à évacuer.",
"Ensuite, Internet facilite les dons. En quelques clics, on peut aider des victimes à l'autre bout du monde grâce aux plateformes de financement participatif. Des citoyens organisent aussi des collectes ou proposent un hébergement en ligne.",
"Certes, Internet diffuse aussi de fausses informations et des arnaques, par exemple de fausses collectes de dons. Il faut donc rester prudent et vérifier les organismes avant de donner.",
"En définitive, Internet joue un rôle très positif dans la solidarité, à condition que chacun vérifie les informations et soutienne des organismes fiables."],
["la solidarité | solidarity","une catastrophe naturelle | natural disaster","diffuser | to spread","vital(e) | vital","un centre d'hébergement | shelter","les secours | emergency services","un feu de forêt | wildfire","évacuer | to evacuate","le financement participatif | crowdfunding","une arnaque | scam"],
["Internet diffuse vite les informations.","Il facilite les dons.","Des citoyens s'organisent en ligne.","Il faut se méfier des arnaques.","Il faut vérifier les organismes."],
["Mise en relief | …les réseaux sociaux ont aidé des milliers de personnes à évacuer.","En + nombre | En quelques clics, on peut aider des victimes.","Avant de + infinitif | …vérifier les organismes avant de donner.","À condition que + subjonctif | …à condition que chacun vérifie les informations."])

add(273, [
"Les réseaux sociaux sont présents dans la vie de milliards de personnes. Mais sont-ils vraiment utiles aujourd'hui ?",
"Pour ma part, je pense qu'ils sont utiles, à condition de les utiliser avec modération et esprit critique.",
"D'abord, ils permettent de rester en contact avec ses proches, même à des milliers de kilomètres. Pour moi qui vis loin de ma famille, c'est un moyen précieux de partager mon quotidien.",
"Ensuite, les réseaux sociaux sont devenus des outils professionnels et informatifs : on peut y trouver un emploi, promouvoir son entreprise, suivre l'actualité ou rejoindre des groupes d'entraide, par exemple pour les nouveaux arrivants.",
"Certes, ils présentent aussi des inconvénients : la dépendance, la comparaison permanente avec les autres, les fausses informations ou le cyberharcèlement. Utilisés sans limites, ils peuvent nuire à la santé mentale.",
"En somme, les réseaux sociaux sont utiles, mais il faudrait que chacun apprenne à en faire un outil, plutôt qu'à se laisser dominer par eux."],
["les réseaux sociaux | social media","utile | useful","la modération | moderation","rester en contact | to stay in touch","un outil professionnel | professional tool","promouvoir | to promote","un groupe d'entraide | support group","la dépendance | addiction","la comparaison | comparison","la santé mentale | mental health"],
["Les réseaux gardent le contact.","Ils aident à trouver un emploi.","Ils peuvent créer une dépendance.","La comparaison nuit au moral.","Il faut les utiliser avec modération."],
["À condition de + infinitif | …à condition de les utiliser avec modération.","Pour moi qui + présent | Pour moi qui vis loin de ma famille, c'est précieux.","Participe passé | Utilisés sans limites, ils peuvent nuire.","Plutôt que de + infinitif | …plutôt qu'à se laisser dominer."])

add(274, [
"Beaucoup de personnes vivent loin de leur famille, pour leurs études, leur travail ou après avoir immigré. Est-ce facile ?",
"Pour ma part, je pense que ce n'est pas facile, même si l'on peut s'y habituer avec le temps.",
"D'abord, la famille nous manque surtout dans les moments importants : les anniversaires, les fêtes, les naissances, mais aussi les moments difficiles comme une maladie. Depuis que je vis au Canada, Noël est toujours un moment un peu triste.",
"Ensuite, vivre loin de sa famille signifie perdre un soutien quotidien. Personne pour garder les enfants, pour aider lors d'un déménagement ou simplement pour partager un repas le dimanche.",
"Certes, aujourd'hui, la technologie aide beaucoup : grâce aux appels vidéo, on peut se voir tous les jours. Il est vrai aussi que vivre loin rend plus autonome, et qu'on crée souvent une « deuxième famille » avec ses amis.",
"En définitive, vivre loin de sa famille n'est pas facile, mais on peut le vivre mieux en gardant le contact et en construisant de nouveaux liens."],
["vivre loin de | to live far from","s'habituer | to get used to","manquer à | to be missed by","une naissance | birth","un soutien | support","un déménagement | move","un appel vidéo | video call","autonome | independent","une deuxième famille | second family","garder le contact | to keep in touch"],
["La famille manque dans les moments importants.","On perd un soutien quotidien.","La technologie aide beaucoup.","On devient plus autonome.","Les amis deviennent une famille."],
["Pronom « y » | On peut s'y habituer avec le temps.","Depuis que + indicatif | Depuis que je vis au Canada, Noël est un peu triste.","Il est vrai aussi que | Il est vrai aussi que vivre loin rend plus autonome.","Gérondif | …en gardant le contact et en construisant de nouveaux liens."])

add(275, [
"Avec les téléphones portables, nous avons accès à l'information en permanence. Mais nous permettent-ils vraiment d'avoir la bonne information ?",
"Pour ma part, je pense qu'ils donnent accès à beaucoup d'informations, mais pas toujours à la bonne.",
"D'abord, le téléphone permet de suivre l'actualité en temps réel, de vérifier un fait ou de consulter un site officiel en quelques secondes. En cas d'urgence, comme une tempête, recevoir une alerte sur son téléphone peut sauver des vies.",
"Ensuite, les informations qui circulent sur les téléphones viennent souvent des réseaux sociaux, où les rumeurs et les fausses nouvelles se propagent très vite. Les titres courts et les notifications favorisent aussi une lecture superficielle.",
"Certes, le problème ne vient pas du téléphone lui-même, mais de la façon dont on l'utilise. Avec de bonnes applications et des sources fiables, il peut être un excellent outil d'information.",
"En définitive, le téléphone ne garantit pas la bonne information ; il faudrait que chacun apprenne à vérifier les sources et à prendre le temps de lire des articles complets."],
["un téléphone portable | mobile phone","l'information | information","en temps réel | in real time","un site officiel | official site","une alerte | alert","circuler | to circulate","une rumeur | rumour","se propager | to spread","superficiel(le) | shallow","une source fiable | reliable source"],
["Le téléphone donne accès à l'actualité.","Les alertes peuvent sauver des vies.","Les rumeurs circulent vite.","Tout dépend de l'usage.","Il faut vérifier les sources."],
["Infinitif sujet | Recevoir une alerte peut sauver des vies.","Pronom relatif « où » | …les réseaux sociaux, où les rumeurs se propagent.","Pronom relatif « dont » | …la façon dont on l'utilise.","Il faudrait que + subjonctif | Il faudrait que chacun apprenne à vérifier les sources."])

add(276, [
"Le travail occupe une grande partie de notre vie. Mais quelle importance doit-il vraiment avoir ?",
"Pour ma part, je pense que le travail est très important, mais qu'il ne doit pas occuper toute la place.",
"D'abord, le travail permet de gagner sa vie et d'être autonome. Il donne aussi un sentiment d'utilité et de fierté. Pour un immigrant, trouver un emploi est souvent la première étape d'une intégration réussie.",
"Ensuite, le travail est un lieu de relations sociales. On y rencontre des collègues, on apprend et on progresse. Beaucoup de gens trouvent dans leur métier une véritable passion.",
"Certes, quand le travail prend trop de place, il peut nuire à la santé et à la vie familiale. Le stress, l'épuisement professionnel et le manque de temps libre sont des problèmes fréquents dans nos sociétés.",
"En somme, le travail est essentiel, mais il faudrait trouver un équilibre entre vie professionnelle et vie personnelle pour être vraiment heureux."],
["le travail | work","gagner sa vie | to earn a living","autonome | independent","un sentiment d'utilité | sense of purpose","la fierté | pride","l'intégration | integration","les relations sociales | social ties","une passion | passion","l'épuisement professionnel | burnout","l'équilibre | balance"],
["Le travail donne de l'autonomie.","Il apporte de la fierté.","On y crée des relations.","Trop de travail nuit à la santé.","Il faut un équilibre."],
["Pronom « y » | On y rencontre des collègues.","Quand + présent | Quand le travail prend trop de place, il peut nuire à la santé.","Mise en relief | …la première étape d'une intégration réussie.","Il faudrait + infinitif | Il faudrait trouver un équilibre."])

add(278, [
"De plus en plus de gens achètent des vêtements, des meubles ou des voitures d'occasion. Est-ce une bonne idée ?",
"Pour ma part, je suis convaincu(e) que c'est une excellente idée, à condition de faire attention à la qualité.",
"D'abord, acheter d'occasion permet de faire de grosses économies. Pour un étudiant ou un nouvel arrivant qui doit meubler un appartement, c'est souvent la meilleure solution. J'ai moi-même meublé tout mon logement grâce à des sites de petites annonces.",
"Ensuite, c'est un geste écologique. En donnant une seconde vie aux objets, on réduit les déchets et la fabrication de nouveaux produits, qui consomme beaucoup de ressources.",
"Certes, un objet d'occasion peut avoir des défauts cachés, surtout une voiture, et il n'est pas toujours garanti. Il est donc important de bien vérifier l'état avant d'acheter, et parfois de se faire accompagner par un connaisseur.",
"En définitive, acheter d'occasion est bon pour le porte-monnaie et pour la planète, et c'est une habitude qu'il faudrait encourager."],
["d'occasion | second-hand","faire des économies | to save money","meubler | to furnish","une petite annonce | classified ad","un geste écologique | green action","une seconde vie | second life","les déchets | waste","un défaut caché | hidden flaw","garanti(e) | under warranty","un connaisseur | expert"],
["On fait de grosses économies.","C'est un geste écologique.","On réduit les déchets.","Il faut vérifier l'état.","C'est une bonne habitude."],
["À condition de + infinitif | …à condition de faire attention à la qualité.","Gérondif | En donnant une seconde vie aux objets, on réduit les déchets.","Relatif « qui » | …la fabrication de nouveaux produits, qui consomme beaucoup.","Relatif « qu' » + falloir | …une habitude qu'il faudrait encourager."])

add(279, [
"De nombreux habitants des grandes villes décident de s'installer à la campagne pour vivre plus calmement. Ce phénomène s'est accéléré avec le télétravail.",
"Pour ma part, je comprends tout à fait ce choix, même s'il ne convient pas à tout le monde.",
"D'abord, la campagne offre un cadre de vie plus paisible : moins de bruit, moins de pollution, plus d'espace et de nature. Pour une famille avec des enfants, c'est souvent un vrai soulagement.",
"Ensuite, le coût du logement y est généralement plus bas, ce qui permet d'avoir une maison avec un jardin au lieu d'un petit appartement. Grâce au télétravail, beaucoup peuvent garder leur emploi en ville.",
"Certes, la vie à la campagne a aussi ses contraintes : l'éloignement des services, la dépendance à la voiture, parfois l'isolement. Certaines personnes s'ennuient ou regrettent la vie culturelle de la ville, si bien qu'elles finissent par revenir.",
"En définitive, s'installer à la campagne peut réduire le stress, à condition de bien réfléchir à ses besoins avant de quitter la ville."],
["s'installer | to settle","la campagne | countryside","paisible | peaceful","le bruit | noise","un soulagement | relief","le coût du logement | housing cost","le télétravail | remote work","l'éloignement | distance","la dépendance à la voiture | car dependence","la vie culturelle | cultural life"],
["La campagne est plus calme.","Le logement est moins cher.","Le télétravail rend ce choix possible.","On dépend de la voiture.","Il faut bien réfléchir avant de partir."],
["Pronom « y » | Le coût du logement y est plus bas.","Au lieu de | …au lieu d'un petit appartement.","Si bien que | …si bien qu'elles finissent par revenir.","À condition de + infinitif | …à condition de bien réfléchir à ses besoins."])

add(280, [
"L'adolescence est une période où les jeunes cherchent à devenir indépendants. Faut-il leur laisser beaucoup de liberté ou leur imposer de nombreuses limites ?",
"Pour ma part, je pense qu'il faut trouver un équilibre : donner de la liberté progressivement, tout en gardant des règles claires.",
"D'abord, les adolescents ont besoin de liberté pour apprendre à prendre des décisions et à assumer leurs responsabilités. Un jeune à qui l'on interdit tout risque de se rebeller ou de mentir.",
"Ensuite, ils ont aussi besoin de limites pour se sentir en sécurité. Des règles sur les heures de retour, les études ou l'usage des écrans les protègent de certains dangers, même s'ils protestent.",
"Certes, il est difficile de savoir jusqu'où aller, car chaque adolescent est différent. Le plus important est sans doute le dialogue : expliquer les règles plutôt que les imposer, et accorder plus de liberté quand la confiance est là.",
"En somme, il ne faut ni tout permettre ni tout interdire ; il faudrait que les parents accompagnent leurs adolescents vers l'autonomie avec confiance et fermeté."],
["l'adolescence | adolescence","la liberté | freedom","imposer | to impose","une limite | limit","assumer | to take on","se rebeller | to rebel","l'heure de retour | curfew","protester | to protest","le dialogue | dialogue","la fermeté | firmness"],
["Les adolescents ont besoin de liberté.","Les limites les protègent.","Il faut expliquer les règles.","La confiance se construit.","Il faut un équilibre."],
["Pronom relatif « à qui » | Un jeune à qui l'on interdit tout risque de se rebeller.","Même si + indicatif | …même s'ils protestent.","Plutôt que + infinitif | …expliquer les règles plutôt que les imposer.","Ni … ni | Il ne faut ni tout permettre ni tout interdire."])

add(281, [
"On dit souvent que grandir avec des frères et sœurs apporte beaucoup. Est-ce vraiment le cas ?",
"Pour ma part, je suis d'accord : avoir des frères et sœurs comporte de nombreux avantages, même s'il y a aussi des inconvénients.",
"D'abord, les frères et sœurs apprennent à partager, à négocier et à résoudre des conflits. Ces compétences sociales sont très utiles plus tard, à l'école comme au travail.",
"Ensuite, ils offrent une présence et un soutien tout au long de la vie. Mon frère est aujourd'hui l'une des personnes dont je suis le plus proche, même si nous vivons dans deux pays différents.",
"Certes, grandir avec des frères et sœurs peut aussi créer de la jalousie et des disputes, surtout quand les parents semblent préférer l'un d'eux. Il est vrai aussi que les enfants uniques reçoivent souvent plus d'attention et ne sont pas forcément moins heureux.",
"En définitive, avoir des frères et sœurs est une grande richesse, mais chaque famille est différente et le bonheur d'un enfant dépend surtout de l'amour qu'il reçoit."],
["grandir | to grow up","des frères et sœurs | siblings","partager | to share","négocier | to negotiate","résoudre un conflit | to resolve a conflict","les compétences sociales | social skills","le soutien | support","la jalousie | jealousy","une dispute | argument","un enfant unique | only child"],
["On apprend à partager.","Les frères et sœurs se soutiennent.","Il y a parfois de la jalousie.","Les enfants uniques peuvent être heureux.","L'amour compte le plus."],
["Superlatif + dont | …l'une des personnes dont je suis le plus proche.","Même si + indicatif | …même si nous vivons dans deux pays différents.","Quand + présent | …quand les parents semblent préférer l'un d'eux.","Relatif « qu' » | …l'amour qu'il reçoit."])

add(282, [
"La publicité est partout : à la télévision, sur Internet, dans les rues. On peut se demander si elle est vraiment utile.",
"Pour ma part, je pense qu'elle a une certaine utilité, mais qu'elle est souvent excessive.",
"D'abord, la publicité informe les consommateurs sur les nouveaux produits, les promotions ou les services disponibles. Elle permet aussi aux petites entreprises de se faire connaître et finance de nombreux médias gratuits.",
"Ensuite, certaines campagnes publicitaires ont une utilité sociale : elles sensibilisent à la sécurité routière, à la santé ou à l'environnement.",
"Certes, la publicité crée souvent de faux besoins et pousse à la surconsommation. Elle peut aussi transmettre des images irréalistes du corps ou de la réussite, surtout auprès des jeunes. Il serait donc nécessaire de mieux l'encadrer, notamment celle qui vise les enfants.",
"En définitive, la publicité est utile lorsqu'elle informe, mais elle devient nuisible lorsqu'elle manipule ; il faudrait que chacun garde un regard critique."],
["la publicité | advertising","un consommateur | consumer","une promotion | special offer","se faire connaître | to make oneself known","financer | to fund","une campagne | campaign","sensibiliser | to raise awareness","un faux besoin | false need","la surconsommation | overconsumption","manipuler | to manipulate"],
["La publicité informe.","Elle aide les petites entreprises.","Elle crée de faux besoins.","Elle vise parfois les enfants.","Il faut garder un regard critique."],
["Pronom démonstratif « celle qui » | …notamment celle qui vise les enfants.","Il serait nécessaire de | Il serait nécessaire de mieux l'encadrer.","Lorsque + présent | …lorsqu'elle informe / lorsqu'elle manipule.","Il faudrait que + subjonctif | Il faudrait que chacun garde un regard critique."])

add(283, [
"On entend souvent dire qu'Internet rend les gens solitaires. Pourtant, il n'a jamais été aussi facile de communiquer. Qu'en est-il vraiment ?",
"Pour ma part, je pense qu'Internet peut isoler certaines personnes, mais qu'il peut aussi rompre la solitude.",
"D'abord, il est vrai que passer des heures devant un écran peut remplacer les vraies rencontres. Certaines personnes préfèrent rester chez elles à discuter en ligne plutôt que de sortir, si bien qu'elles finissent par se sentir isolées.",
"Ensuite, Internet aide beaucoup de gens à sortir de la solitude. Pour une personne âgée, un malade ou un immigrant loin de sa famille, les appels vidéo et les groupes en ligne sont un lien précieux avec les autres.",
"Certes, les relations virtuelles ne remplacent pas complètement le contact humain : un câlin ou un repas partagé apportent quelque chose qu'aucun écran ne peut offrir.",
"En définitive, Internet ne rend pas solitaire en soi ; tout dépend de l'usage qu'on en fait, et il faudrait qu'il serve à créer des liens réels plutôt qu'à les remplacer."],
["solitaire | lonely","communiquer | to communicate","isoler | to isolate","rompre la solitude | to break loneliness","une rencontre | meeting","en ligne | online","un groupe en ligne | online group","un lien | connection","virtuel(le) | virtual","un câlin | hug"],
["Internet peut isoler.","Il peut aussi rompre la solitude.","Les personnes âgées en profitent.","Rien ne remplace le contact humain.","Tout dépend de l'usage."],
["Ne … jamais aussi | Il n'a jamais été aussi facile de communiquer.","Si bien que | …si bien qu'elles finissent par se sentir isolées.","Relatif « qu' » + aucun | …quelque chose qu'aucun écran ne peut offrir.","Il faudrait que + subjonctif | Il faudrait qu'il serve à créer des liens réels."])

add(284, [
"Grâce à Internet, on peut parler chaque jour avec des amis ou des proches qui vivent loin. Mais ces relations à distance peuvent-elles être aussi fortes que les relations en personne ?",
"Pour ma part, je pense qu'elles peuvent rester fortes, mais qu'elles ne remplacent pas totalement la présence physique.",
"D'abord, Internet permet de garder un lien quotidien. Je parle à ma mère tous les jours en vidéo, je vois mes neveux grandir et je participe, à distance, aux fêtes de famille. Sans Internet, notre relation serait beaucoup plus distante.",
"Ensuite, une relation forte repose surtout sur la confiance, l'écoute et la sincérité, qui peuvent exister même à distance. Certaines amitiés restent solides pendant des années malgré l'éloignement.",
"Certes, rien ne remplace un câlin, un repas partagé ou la présence d'un ami dans un moment difficile. Avec le temps, il arrive aussi que les relations à distance s'affaiblissent si l'on ne fait pas d'efforts.",
"En définitive, Internet permet de maintenir des relations fortes, mais il faudrait, quand c'est possible, les nourrir aussi par de vraies rencontres."],
["une relation à distance | long-distance relationship","un proche | loved one","garder un lien | to keep in touch","la présence physique | physical presence","la confiance | trust","l'écoute | listening","la sincérité | sincerity","l'éloignement | distance","s'affaiblir | to weaken","nourrir | to nurture"],
["Internet garde le lien au quotidien.","La confiance existe à distance.","Rien ne remplace la présence.","Les relations demandent des efforts.","Il faut se revoir quand c'est possible."],
["Conditionnel | Sans Internet, notre relation serait plus distante.","Relatif « qui » | …la sincérité, qui peuvent exister même à distance.","Il arrive que + subjonctif | Il arrive que les relations s'affaiblissent.","Il faudrait + infinitif | Il faudrait les nourrir par de vraies rencontres."])

add(287, [
"Certaines personnes refusent aujourd'hui d'avoir un téléphone portable. Ce choix peut paraître étonnant à une époque où presque tout le monde en possède un.",
"Pour ma part, je respecte ce choix, même s'il me semble difficile à vivre au quotidien.",
"D'abord, ne pas avoir de téléphone portable permet d'échapper à la dépendance et aux sollicitations permanentes. Ces personnes ont plus de temps pour elles, dorment mieux et profitent davantage du moment présent.",
"Ensuite, c'est aussi une façon de protéger sa vie privée. Sans smartphone, on est moins exposé à la publicité ciblée et à la collecte de données personnelles.",
"Certes, ne pas avoir de téléphone complique beaucoup la vie : il devient difficile de recevoir des codes de sécurité, de payer, de prendre un rendez-vous ou d'être joint en cas d'urgence. Ces personnes peuvent aussi se sentir exclues de certaines conversations.",
"En définitive, refuser le téléphone portable est un choix courageux et respectable ; sans aller aussi loin, nous pourrions tous essayer de moins dépendre de notre téléphone."],
["un téléphone portable | mobile phone","posséder | to own","échapper à | to escape from","la dépendance | addiction","une sollicitation | interruption","le moment présent | present moment","la vie privée | privacy","la publicité ciblée | targeted ads","un code de sécurité | security code","être joint(e) | to be reachable"],
["Sans téléphone, on a plus de temps.","On protège sa vie privée.","La vie quotidienne devient compliquée.","On peut se sentir exclu.","On peut tous réduire notre dépendance."],
["Pronom « en » | …presque tout le monde en possède un.","Infinitif sujet | Ne pas avoir de téléphone permet d'échapper à la dépendance.","Sans + nom | Sans smartphone, on est moins exposé.","Conditionnel | Nous pourrions tous essayer de moins dépendre de notre téléphone."])

# ---- Batch 15 (6 Dec 2026): questions 291–313, the last ones ----
M['309'] = M['60']   # same subject as #60 (tourism and development)

add(291, [
"Beaucoup de gens partagent leur vie privée sur les réseaux sociaux : photos de famille, adresse, vacances. Pourquoi devrait-on éviter de le faire ?",
"Selon moi, il faut être prudent pour trois raisons : la sécurité, la réputation et le respect des autres.",
"D'abord, publier sa vie privée peut mettre en danger. Annoncer qu'on part en vacances, par exemple, peut informer des cambrioleurs que la maison est vide. Les photos d'enfants peuvent aussi être récupérées par des personnes mal intentionnées.",
"Ensuite, ce qu'on publie peut rester en ligne pour toujours. Une photo ou un commentaire publié il y a des années peut nuire à une candidature, car beaucoup d'employeurs vérifient les réseaux sociaux des candidats.",
"Certes, partager quelques moments heureux avec ses proches n'est pas un problème en soi, surtout quand on vit loin de sa famille. Il suffit de limiter ses publications à un cercle restreint et de régler ses paramètres de confidentialité.",
"En définitive, il faut éviter de trop partager sa vie privée en ligne ; il faudrait toujours se demander, avant de publier, qui pourra voir ce contenu et comment il pourrait être utilisé."],
["la vie privée | private life","publier | to post","mettre en danger | to endanger","un cambrioleur | burglar","récupérer | to take","mal intentionné(e) | ill-intentioned","la réputation | reputation","une candidature | job application","un cercle restreint | small circle","les paramètres de confidentialité | privacy settings"],
["Publier peut mettre en danger.","Tout reste en ligne.","Les employeurs vérifient les réseaux.","Il faut protéger les enfants.","Il faut régler ses paramètres."],
["Relatif « ce qu' » | Ce qu'on publie peut rester en ligne pour toujours.","Participe passé | Une photo publiée il y a des années peut nuire.","Il suffit de + infinitif | Il suffit de limiter ses publications.","Il faudrait + infinitif | Il faudrait toujours se demander qui pourra voir ce contenu."])

add(292, [
"Certains affirment que, pour être en bonne santé, il faut arrêter complètement de manger de la viande. Cette affirmation me paraît trop radicale.",
"Pour ma part, je pense qu'il est bon de réduire sa consommation de viande, mais qu'il n'est pas nécessaire de l'arrêter totalement.",
"D'abord, il est vrai que manger trop de viande rouge et de charcuterie peut être mauvais pour la santé à long terme. Les médecins recommandent d'ailleurs de varier les sources de protéines, avec des légumineuses, du poisson ou des œufs.",
"Ensuite, beaucoup de végétariens sont en excellente santé, ce qui montre qu'on peut très bien vivre sans viande, à condition d'avoir une alimentation équilibrée.",
"Certes, la viande apporte aussi des nutriments importants, et une personne qui en mange modérément peut être en parfaite santé. De plus, la santé dépend de nombreux autres facteurs : l'activité physique, le sommeil, le stress.",
"En somme, il n'est pas indispensable d'arrêter la viande pour être en bonne santé ; l'essentiel est de manger de façon variée et équilibrée, en réduisant les excès."],
["la viande | meat","radical(e) | extreme","réduire | to reduce","la viande rouge | red meat","la charcuterie | cured meats","les protéines | protein","les légumineuses | legumes","un nutriment | nutrient","modérément | in moderation","équilibré(e) | balanced"],
["Trop de viande rouge n'est pas bon.","On peut vivre sans viande.","Il faut varier les protéines.","La santé dépend de plusieurs facteurs.","L'équilibre est essentiel."],
["Il n'est pas nécessaire de | Il n'est pas nécessaire de l'arrêter totalement.","Relatif « ce qui » | …ce qui montre qu'on peut vivre sans viande.","À condition de + infinitif | …à condition d'avoir une alimentation équilibrée.","Gérondif | …en réduisant les excès."])

add(293, [
"Dans certains pays, l'entrée à l'université est très sélective ; dans d'autres, elle est presque libre. Faut-il que les universités soient accessibles à tous, sans sélection ?",
"Pour ma part, je pense que l'université doit être accessible au plus grand nombre, mais qu'une certaine sélection reste nécessaire.",
"D'abord, l'accès aux études supérieures ne devrait pas dépendre de l'origine sociale ou des moyens financiers. Ouvrir largement l'université permet à des jeunes de milieux modestes d'avoir une chance de réussir.",
"Ensuite, chacun mérite une deuxième chance. Un élève qui n'a pas brillé au secondaire peut se révéler à l'université s'il trouve une matière qui le passionne.",
"Certes, sans aucune sélection, les universités risquent d'être surchargées, et de nombreux étudiants mal préparés risquent d'échouer, ce qui est décourageant et coûteux. Certaines formations, comme la médecine, exigent aussi un niveau élevé.",
"En définitive, l'idéal serait une université ouverte à tous, mais avec des cours de mise à niveau et une orientation qui aide chaque étudiant à choisir la formation qui lui convient."],
["l'université | university","la sélection | selective admission","accessible | open","les études supérieures | higher education","l'origine sociale | social background","un milieu modeste | low-income background","se révéler | to blossom","surchargé(e) | overcrowded","échouer | to fail","une mise à niveau | catch-up course"],
["L'université doit être ouverte.","L'origine sociale ne doit pas compter.","Chacun mérite une deuxième chance.","Sans sélection, beaucoup échouent.","L'orientation est essentielle."],
["Conditionnel | L'accès ne devrait pas dépendre de l'origine sociale.","Si + présent | …s'il trouve une matière qui le passionne.","Relatif « ce qui » | …ce qui est décourageant et coûteux.","Conditionnel | L'idéal serait une université ouverte à tous."])

add(294, [
"Le stress fait partie de la vie moderne : travail, études, finances, famille. Certains pensent qu'on ne peut rien faire contre lui.",
"Pour ma part, je ne suis pas d'accord : on ne peut pas supprimer complètement le stress, mais on peut apprendre à le gérer.",
"D'abord, il existe de nombreuses techniques efficaces : faire du sport, pratiquer la respiration ou la méditation, bien dormir et prendre des pauses. Depuis que je fais du yoga deux fois par semaine, je me sens beaucoup plus calme.",
"Ensuite, on peut agir sur certaines causes du stress. Mieux organiser son temps, apprendre à dire non ou parler de ses difficultés avec un proche permet souvent de réduire la pression.",
"Certes, certaines situations, comme la perte d'un emploi ou une maladie, provoquent un stress qu'on ne peut pas éviter. Il est vrai aussi qu'un peu de stress peut être utile, car il nous motive avant un examen. Dans les cas graves, il faut demander l'aide d'un professionnel.",
"En définitive, on peut lutter contre le stress, à condition d'en connaître les causes et d'adopter de bonnes habitudes au quotidien."],
["le stress | stress","gérer | to manage","supprimer | to eliminate","la respiration | breathing","la méditation | meditation","une pause | break","dire non | to say no","la pression | pressure","un professionnel | professional","une habitude | habit"],
["Le sport réduit le stress.","Il faut savoir dire non.","Parler aide beaucoup.","Un peu de stress motive.","Il faut demander de l'aide si besoin."],
["Depuis que + indicatif | Depuis que je fais du yoga, je me sens plus calme.","Infinitifs sujets | Mieux organiser son temps permet de réduire la pression.","Relatif « qu' » | …un stress qu'on ne peut pas éviter.","À condition de + infinitif | …à condition d'en connaître les causes."])

add(295, [
"On dit souvent que, pour être efficace au travail, il faut aimer son métier. Est-ce vraiment le cas ?",
"Pour ma part, je pense qu'aimer son métier aide beaucoup à être productif, même si ce n'est pas la seule condition.",
"D'abord, une personne passionnée par son travail est naturellement plus motivée. Elle s'investit davantage, cherche à progresser et ne compte pas ses efforts. Les journées passent plus vite et la fatigue se fait moins sentir.",
"Ensuite, aimer son métier rend plus créatif. Quand on s'intéresse vraiment à ce qu'on fait, on a plus d'idées et on trouve plus facilement des solutions aux problèmes.",
"Certes, beaucoup de gens sont très productifs sans aimer particulièrement leur métier, simplement par sens des responsabilités ou parce qu'ils ont de bonnes conditions de travail. De plus, l'ambiance, la reconnaissance et un salaire juste comptent aussi énormément.",
"En définitive, aimer son métier favorise la productivité, mais il faudrait aussi que les entreprises offrent de bonnes conditions pour que chacun puisse donner le meilleur de lui-même."],
["aimer son métier | to love one's job","productif / productive | productive","passionné(e) | passionate","s'investir | to commit oneself","progresser | to improve","créatif / créative | creative","le sens des responsabilités | sense of duty","les conditions de travail | working conditions","la reconnaissance | recognition","donner le meilleur de soi | to give one's best"],
["La passion motive.","On est plus créatif.","On peut être productif sans passion.","L'ambiance compte aussi.","Les entreprises ont un rôle à jouer."],
["Quand + présent | Quand on s'intéresse à ce qu'on fait, on a plus d'idées.","Pronominal | La fatigue se fait moins sentir.","Parce que | …parce qu'ils ont de bonnes conditions de travail.","Pour que + subjonctif | …pour que chacun puisse donner le meilleur de lui-même."])

add(296, [
"Dans de nombreux pays, comme le Canada, l'État finance une grande partie des dépenses de santé. Est-ce vraiment son rôle ?",
"Pour ma part, je suis convaincu(e) que oui : la santé est un droit fondamental que l'État doit garantir.",
"D'abord, un système public permet à chacun de se soigner, quel que soit son revenu. Sans lui, beaucoup de personnes renonceraient aux soins ou s'endetteraient pour une opération, comme c'est le cas dans certains pays.",
"Ensuite, financer la santé est aussi un investissement pour la société. Une population en bonne santé travaille mieux, et la prévention coûte moins cher que le traitement de maladies graves.",
"Certes, ce système coûte très cher et repose sur des impôts élevés. Il est vrai aussi que les délais d'attente peuvent être longs, comme dans les urgences au Québec. C'est pourquoi certains proposent de combiner public et privé.",
"En définitive, c'est bien le rôle de l'État de financer la santé, mais il faudrait qu'il améliore l'organisation du système pour le rendre plus efficace."],
["les dépenses de santé | health spending","financer | to fund","un droit fondamental | fundamental right","garantir | to guarantee","un système public | public system","se soigner | to get treatment","renoncer aux soins | to forgo care","s'endetter | to go into debt","la prévention | prevention","les délais d'attente | waiting times"],
["La santé est un droit.","Le système public protège tout le monde.","La prévention coûte moins cher.","Les impôts sont élevés.","Il faut améliorer l'organisation."],
["Quel que soit | …quel que soit son revenu.","Conditionnel | Sans lui, beaucoup renonceraient aux soins.","Comparatif | La prévention coûte moins cher que le traitement.","Il faudrait que + subjonctif | Il faudrait qu'il améliore l'organisation."])

add(297, [
"Chaque année, les entreprises lancent de nouveaux produits : téléphones, vêtements, voitures, applications. Que penser de cette course à la nouveauté ?",
"Pour ma part, je pense qu'elle est parfois utile, mais souvent excessive.",
"D'abord, l'innovation permet de vrais progrès. De nouveaux médicaments, des voitures électriques ou des appareils moins énergivores améliorent notre vie et protègent l'environnement. Sans cette créativité, la société n'avancerait pas.",
"Ensuite, beaucoup de nouveaux produits ne sont que de légères modifications des anciens. Les entreprises les présentent comme révolutionnaires pour nous pousser à acheter, si bien que nous remplaçons des objets qui fonctionnent encore.",
"Certes, les entreprises doivent innover pour rester compétitives et créer des emplois. Il n'en reste pas moins que cette logique de renouvellement permanent produit énormément de déchets.",
"En définitive, il faudrait que les entreprises innovent de façon plus responsable, en concevant des produits durables et réparables plutôt que de multiplier les nouveautés inutiles."],
["un nouveau produit | new product","la nouveauté | novelty","l'innovation | innovation","énergivore | energy-hungry","une modification | change","révolutionnaire | groundbreaking","compétitif / compétitive | competitive","le renouvellement | turnover","durable | long-lasting","réparable | repairable"],
["L'innovation apporte des progrès.","Beaucoup de produits sont inutiles.","On remplace des objets qui marchent.","Cela crée des déchets.","Il faut des produits durables."],
["Ne … que | Beaucoup de produits ne sont que de légères modifications.","Si bien que | …si bien que nous remplaçons des objets qui fonctionnent.","Conditionnel | Sans cette créativité, la société n'avancerait pas.","Plutôt que de + infinitif | …plutôt que de multiplier les nouveautés inutiles."])

add(298, [
"Depuis quelques années, de plus en plus de personnes préfèrent travailler de chez elles. Pour quelles raisons ?",
"Selon moi, les principales raisons sont le gain de temps, la flexibilité et le confort.",
"D'abord, travailler à la maison évite les trajets, parfois longs et fatigants. Une personne qui passe deux heures par jour dans les transports récupère ce temps pour sa famille, son sport ou son repos.",
"Ensuite, le télétravail offre plus de liberté dans l'organisation de la journée. On peut adapter ses horaires, aller chercher ses enfants à l'école ou prendre rendez-vous chez le médecin plus facilement. Certaines personnes disent aussi être plus concentrées loin du bruit du bureau.",
"Certes, travailler de chez soi présente aussi des inconvénients : l'isolement, la difficulté à séparer vie privée et vie professionnelle, ou un espace de travail peu adapté. C'est pourquoi beaucoup préfèrent un mode hybride.",
"En définitive, on préfère travailler de chez soi pour mieux équilibrer sa vie, mais il faudrait que chacun garde des moments de contact avec ses collègues."],
["travailler de chez soi | to work from home","un trajet | commute","récupérer | to get back","la flexibilité | flexibility","adapter ses horaires | to adjust one's hours","concentré(e) | focused","l'isolement | isolation","un espace de travail | workspace","un mode hybride | hybrid model","équilibrer | to balance"],
["On évite les trajets.","On gagne du temps pour sa famille.","On organise mieux sa journée.","On peut se sentir isolé.","Le mode hybride est un bon compromis."],
["Infinitif sujet | Travailler à la maison évite les trajets.","Relatif « qui » | Une personne qui passe deux heures dans les transports récupère ce temps.","Infinitif passé ou présent | Certaines personnes disent être plus concentrées.","Il faudrait que + subjonctif | Il faudrait que chacun garde des moments de contact."])

add(299, [
"Avec l'essor du commerce en ligne, certains pensent que les magasins physiques vont disparaître. Cette prédiction me semble exagérée.",
"Pour ma part, je pense que les magasins vont changer, mais qu'ils ne disparaîtront pas.",
"D'abord, il est vrai que les achats en ligne progressent fortement. Ils sont pratiques, rapides et souvent moins chers, si bien que de nombreuses boutiques ont déjà fermé, en particulier dans les centres commerciaux.",
"Ensuite, les magasins offrent ce qu'Internet ne peut pas donner : la possibilité de toucher, d'essayer, de demander conseil à un vendeur et de repartir immédiatement avec son achat. Faire les boutiques reste aussi une sortie agréable pour beaucoup de gens.",
"Certes, pour survivre, les magasins devront s'adapter : proposer des expériences, des services personnalisés ou combiner vente en ligne et en boutique. Les petits commerces de quartier pourraient aussi profiter du désir de consommer local.",
"En définitive, les magasins ne vont pas disparaître, mais ils devront se réinventer pour rester attractifs face au commerce en ligne."],
["le commerce en ligne | e-commerce","un magasin physique | brick-and-mortar shop","l'essor | rise","un centre commercial | shopping mall","essayer | to try on","demander conseil | to ask for advice","faire les boutiques | to go shopping","personnalisé(e) | personalised","se réinventer | to reinvent oneself","attractif / attractive | appealing"],
["Les achats en ligne progressent.","On aime toucher et essayer.","Faire les boutiques est une sortie.","Les magasins doivent s'adapter.","Le local a de l'avenir."],
["Futur | Ils ne disparaîtront pas.","Relatif « ce qu' » | …ce qu'Internet ne peut pas donner.","Futur | Les magasins devront s'adapter.","Conditionnel | Les petits commerces pourraient profiter du désir de consommer local."])

add(300, [
"On entend souvent dire que les jeunes d'aujourd'hui sont moins engagés que ceux d'avant. Cette idée me semble discutable.",
"Pour ma part, je ne pense pas que les jeunes soient moins engagés ; ils s'engagent simplement autrement.",
"D'abord, beaucoup de jeunes sont très mobilisés pour le climat. Les grandes marches pour l'environnement ont été organisées en grande partie par des adolescents, qui ont réussi à attirer l'attention du monde entier.",
"Ensuite, les jeunes s'engagent souvent sur les réseaux sociaux, dans des associations ou à travers leur consommation : ils achètent d'occasion, mangent moins de viande ou soutiennent des causes sociales. Ces formes d'engagement sont moins visibles que les partis politiques, mais elles sont réelles.",
"Certes, il est vrai que beaucoup de jeunes votent peu et se méfient des partis traditionnels. Certains se sentent aussi découragés face à l'ampleur des problèmes.",
"En définitive, les jeunes ne sont pas moins engagés, mais il faudrait que les institutions les écoutent davantage pour qu'ils participent aussi à la vie politique."],
["engagé(e) | committed","s'engager | to get involved","mobilisé(e) | mobilised","une marche pour le climat | climate march","attirer l'attention | to draw attention","une cause sociale | social cause","un parti politique | political party","se méfier de | to distrust","découragé(e) | discouraged","l'ampleur | scale"],
["Les jeunes se mobilisent pour le climat.","Ils s'engagent autrement.","Leur consommation est un engagement.","Beaucoup votent peu.","Il faut les écouter."],
["Je ne pense pas que + subjonctif | Je ne pense pas que les jeunes soient moins engagés.","Relatif « qui » | …des adolescents, qui ont réussi à attirer l'attention.","Comparatif | Ces formes sont moins visibles que les partis politiques.","Pour que + subjonctif | …pour qu'ils participent à la vie politique."])

add(301, [
"Depuis la pandémie, certains proposent de rendre le télétravail obligatoire pour tous ceux qui peuvent travailler à distance. Est-ce une bonne idée ?",
"Pour ma part, je ne pense pas qu'il faille le rendre obligatoire ; il devrait rester un choix.",
"D'abord, le télétravail présente des avantages collectifs : moins de trafic, moins de pollution et moins de bureaux à chauffer. Pendant la pandémie, il a aussi permis de limiter la propagation du virus.",
"Ensuite, tout le monde ne vit pas bien le travail à domicile. Certaines personnes vivent dans de petits logements, ont de jeunes enfants ou se sentent isolées. Les obliger à rester chez elles pourrait nuire à leur santé mentale et à leur motivation.",
"Certes, en cas de crise, comme une pandémie ou une tempête, le télétravail obligatoire peut être justifié temporairement. Mais en temps normal, le contact avec les collègues reste important pour la collaboration et la formation.",
"En définitive, le télétravail doit être encouragé mais pas imposé ; il faudrait que chaque salarié puisse choisir la formule qui lui convient le mieux."],
["le télétravail | remote work","obligatoire | compulsory","travailler à distance | to work remotely","collectif / collective | shared","la propagation | spread","à domicile | at home","la santé mentale | mental health","temporairement | temporarily","la collaboration | collaboration","imposer | to impose"],
["Le télétravail réduit la pollution.","Tout le monde ne le vit pas bien.","Le contact avec les collègues compte.","En crise, il peut être justifié.","Il doit rester un choix."],
["Je ne pense pas qu'il faille | Je ne pense pas qu'il faille le rendre obligatoire.","Conditionnel | Les obliger à rester chez elles pourrait nuire à leur santé mentale.","Mais | Mais en temps normal, le contact reste important.","Il faudrait que + subjonctif | Il faudrait que chaque salarié puisse choisir."])

add(302, [
"Certains pensent que tous les jeunes devraient vivre au moins six mois à l'étranger pour apprendre à se débrouiller. Cette idée est intéressante.",
"Pour ma part, je trouve que c'est une excellente expérience, mais qu'elle ne devrait pas être obligatoire.",
"D'abord, vivre à l'étranger apprend l'autonomie. Loin de sa famille, il faut gérer son budget, faire ses démarches, se faire des amis et résoudre seul ses problèmes. On revient souvent plus mûr et plus confiant.",
"Ensuite, c'est une ouverture extraordinaire sur le monde. On apprend une langue, on découvre une autre culture et on comprend mieux sa propre identité. Ces compétences sont très appréciées par les employeurs.",
"Certes, tous les jeunes n'ont pas les moyens financiers de partir, et certains ont des contraintes familiales ou de santé. Rendre cette expérience obligatoire serait donc injuste, à moins que l'État ne la finance.",
"En définitive, partir six mois à l'étranger est une très bonne idée, et il faudrait que les programmes d'échange soient accessibles à tous les jeunes, et pas seulement aux plus favorisés."],
["vivre à l'étranger | to live abroad","se débrouiller | to manage on one's own","l'autonomie | independence","gérer son budget | to manage one's budget","mûr(e) | mature","confiant(e) | confident","l'ouverture | openness","l'identité | identity","une contrainte | constraint","un programme d'échange | exchange programme"],
["Partir apprend l'autonomie.","On revient plus mûr.","On apprend une langue.","Tous n'ont pas les moyens.","Les échanges devraient être accessibles à tous."],
["Conditionnel | Elle ne devrait pas être obligatoire.","Conditionnel | Rendre cette expérience obligatoire serait injuste.","À moins que + subjonctif | …à moins que l'État ne la finance.","Il faudrait que + subjonctif | Il faudrait que les programmes d'échange soient accessibles à tous."])

add(303, [
"Les sorties scolaires — au musée, au théâtre, dans la nature — sont-elles aussi importantes que les matières enseignées en classe ?",
"Pour ma part, je pense qu'elles sont tout aussi importantes, car elles complètent les cours de façon concrète.",
"D'abord, les sorties rendent l'apprentissage vivant. Les élèves retiennent beaucoup mieux une leçon d'histoire après avoir visité un site historique, ou une leçon de biologie après une sortie en forêt.",
"Ensuite, elles développent d'autres compétences : l'autonomie, le respect des règles en groupe, la curiosité. Pour certains enfants, c'est aussi la seule occasion d'aller au musée ou au théâtre.",
"Certes, les sorties ne peuvent pas remplacer les matières de base, comme la lecture ou les mathématiques, qui demandent un apprentissage régulier en classe. Il est vrai aussi qu'elles coûtent cher et demandent beaucoup d'organisation.",
"En définitive, les sorties scolaires sont aussi importantes que les cours, à condition qu'elles soient bien préparées et reliées au programme."],
["une sortie scolaire | school trip","une matière | subject","compléter | to complement","concret / concrète | concrete","retenir | to remember","un site historique | historic site","la curiosité | curiosity","une occasion | opportunity","les matières de base | core subjects","relier | to link"],
["Les sorties rendent l'apprentissage vivant.","On retient mieux.","Elles développent l'autonomie.","Elles ne remplacent pas les cours.","Elles doivent être bien préparées."],
["Tout aussi + adjectif | Elles sont tout aussi importantes.","Après + infinitif passé | …après avoir visité un site historique.","Relatif « qui » | …les matières de base, qui demandent un apprentissage régulier.","À condition que + subjonctif | …à condition qu'elles soient bien préparées."])

add(304, [
"On entend souvent dire qu'il est facile de respecter l'environnement au quotidien. Est-ce vraiment le cas ?",
"Pour ma part, je pense que certains gestes sont faciles, mais que d'autres demandent beaucoup d'efforts ou de moyens.",
"D'abord, de nombreuses actions simples sont à la portée de tous : trier ses déchets, éteindre les lumières, utiliser une gourde au lieu de bouteilles en plastique ou prendre des douches plus courtes. Ces gestes ne coûtent rien et deviennent vite des habitudes.",
"Ensuite, d'autres changements sont plus difficiles. Renoncer à la voiture quand on habite loin des transports en commun, acheter bio quand on a un petit budget ou rénover sa maison pour mieux l'isoler n'est pas facile pour tout le monde.",
"Certes, les villes et les gouvernements peuvent faciliter ces choix, par exemple en développant les pistes cyclables ou en offrant des subventions. Sans ces aides, l'effort repose trop sur les individus.",
"En définitive, respecter l'environnement est facile pour les petits gestes, mais il faudrait que les pouvoirs publics rendent les grands changements accessibles à tous."],
["respecter l'environnement | to respect the environment","au quotidien | day to day","trier ses déchets | to sort waste","une gourde | water bottle","une habitude | habit","renoncer à | to give up","les transports en commun | public transit","isoler | to insulate","une subvention | subsidy","les pouvoirs publics | authorities"],
["Les petits gestes sont faciles.","Certains changements coûtent cher.","Tout le monde ne peut pas renoncer à la voiture.","Les villes doivent aider.","Les grands changements doivent être accessibles."],
["À la portée de | …à la portée de tous.","Au lieu de + nom | …au lieu de bouteilles en plastique.","Infinitifs sujets | Renoncer à la voiture n'est pas facile pour tout le monde.","Il faudrait que + subjonctif | Il faudrait que les pouvoirs publics rendent les changements accessibles."])

add(305, [
"Avec les téléphones, nous photographions presque tout : repas, voyages, fêtes. Est-il vraiment important de prendre des photos de chaque moment important de sa vie ?",
"Pour ma part, je pense que les photos sont précieuses, mais qu'il ne faut pas que l'appareil nous empêche de vivre le moment.",
"D'abord, les photos sont des souvenirs inestimables. Des années plus tard, revoir une photo de mariage, de naissance ou d'un voyage fait revivre des émotions. Pour les familles éloignées, elles permettent aussi de partager ces moments.",
"Ensuite, les photos transmettent une histoire familiale aux générations suivantes. Je regarde souvent les vieilles photos de mes grands-parents, qui me racontent d'où je viens.",
"Certes, à force de vouloir tout photographier, on regarde le monde à travers un écran au lieu de profiter vraiment du moment. De plus, on accumule des milliers de photos qu'on ne regarde jamais.",
"En définitive, il est important de garder des traces des moments forts, mais il vaudrait mieux prendre quelques belles photos et ranger ensuite son téléphone pour vivre pleinement l'instant."],
["prendre une photo | to take a photo","un souvenir | memory","inestimable | priceless","revivre | to relive","transmettre | to pass on","une génération | generation","à force de | by dint of","un écran | screen","accumuler | to pile up","vivre l'instant | to live in the moment"],
["Les photos sont des souvenirs précieux.","Elles transmettent l'histoire familiale.","On regarde parfois le monde à travers un écran.","On accumule trop de photos.","Il faut vivre l'instant."],
["Infinitif sujet | Revoir une photo fait revivre des émotions.","Relatif « qui » | …les vieilles photos, qui me racontent d'où je viens.","À force de + infinitif | À force de vouloir tout photographier, on regarde à travers un écran.","Il vaudrait mieux + infinitif | Il vaudrait mieux prendre quelques belles photos."])

add(306, [
"Grâce à Internet, on peut regarder des films, écouter de la musique ou visiter des expositions virtuelles depuis chez soi. Cela favorise-t-il l'accès à la culture pour tous ?",
"Pour ma part, je pense qu'Internet a énormément démocratisé la culture, même si des inégalités demeurent.",
"D'abord, Internet rend la culture accessible à des personnes qui vivent loin des grandes villes ou qui n'ont pas les moyens d'aller au théâtre ou au musée. Pendant la pandémie, de nombreux musées ont proposé des visites virtuelles gratuites.",
"Ensuite, il permet de découvrir des œuvres du monde entier. On peut écouter de la musique africaine, regarder un film coréen ou suivre un concert à Paris depuis Montréal, ce qui élargit nos horizons.",
"Certes, tout le monde n'a pas une bonne connexion ou les compétences numériques nécessaires. De plus, voir une œuvre sur un écran ne remplace pas l'émotion d'un vrai concert ou d'une visite au musée. Les artistes, enfin, ne sont pas toujours bien rémunérés pour la diffusion en ligne.",
"En définitive, Internet favorise l'accès à la culture, mais il faudrait réduire la fracture numérique et mieux rémunérer les artistes."],
["la diffusion | distribution","une exposition | exhibition","l'accès à la culture | access to culture","démocratiser | to democratise","une visite virtuelle | virtual tour","une œuvre | work of art","élargir ses horizons | to broaden one's horizons","une connexion | connection","la fracture numérique | digital divide","rémunérer | to pay"],
["Internet rend la culture accessible.","On découvre des œuvres du monde entier.","Tout le monde n'a pas de connexion.","Rien ne remplace un vrai concert.","Les artistes doivent être bien payés."],
["Relatif « qui » | …des personnes qui vivent loin des grandes villes.","Relatif « ce qui » | …ce qui élargit nos horizons.","Infinitif sujet | Voir une œuvre sur un écran ne remplace pas l'émotion.","Il faudrait + infinitif | Il faudrait réduire la fracture numérique."])

add(307, [
"Certaines personnes affirment que les amis sont ce qu'il y a de plus important dans la vie. Cette idée mérite réflexion.",
"Pour ma part, je pense que les amis sont essentiels, mais qu'ils ne sont pas forcément plus importants que la famille ou la santé.",
"D'abord, les amis apportent un soutien précieux. Ce sont eux qu'on choisit, avec qui on partage nos passions et nos secrets. Quand je suis arrivé(e) au Canada, ce sont mes nouveaux amis qui m'ont aidé(e) à me sentir chez moi.",
"Ensuite, l'amitié rend la vie plus joyeuse. Les fêtes, les voyages ou les simples soirées entre amis créent des souvenirs inoubliables et aident à surmonter les difficultés.",
"Certes, pour beaucoup de gens, la famille reste le pilier principal, surtout dans les moments graves. La santé, le travail ou l'amour comptent aussi énormément. Ce qui est le plus important dépend donc de chacun et des périodes de la vie.",
"En somme, les amis font partie des choses les plus importantes de la vie, mais le bonheur repose sur un équilibre entre plusieurs relations et plusieurs valeurs."],
["un ami | friend","important(e) | important","le soutien | support","une passion | passion","un secret | secret","se sentir chez soi | to feel at home","l'amitié | friendship","inoubliable | unforgettable","surmonter | to overcome","un pilier | pillar"],
["Les amis apportent du soutien.","On choisit ses amis.","L'amitié rend la vie joyeuse.","La famille reste un pilier.","Le bonheur repose sur un équilibre."],
["Mise en relief | Ce sont eux qu'on choisit.","Pronom relatif « avec qui » | …avec qui on partage nos passions.","Mise en relief | Ce sont mes nouveaux amis qui m'ont aidé(e).","Superlatif | …les choses les plus importantes de la vie."])

add(308, [
"On dit souvent que les enfants s'intègrent facilement dans un pays étranger. En tant que parent immigrant, j'ai pu observer cela de près.",
"Pour ma part, je suis plutôt d'accord : les enfants s'adaptent généralement plus vite que les adultes, même si ce n'est pas toujours simple.",
"D'abord, les enfants apprennent une nouvelle langue très rapidement, souvent en quelques mois, et presque sans accent. Ma fille parlait déjà couramment français après un an d'école au Québec.",
"Ensuite, l'école leur offre un cadre idéal pour s'intégrer : ils se font des amis, participent aux activités et découvrent la culture du pays au quotidien. Les enfants sont aussi plus ouverts et ont moins de préjugés.",
"Certes, l'intégration peut être difficile pour certains enfants, surtout les adolescents. Ils peuvent souffrir de l'éloignement de leurs amis, subir des moqueries ou se sentir partagés entre deux cultures. Le soutien des parents et de l'école est alors essentiel.",
"En définitive, les enfants s'intègrent souvent facilement, mais il ne faut pas sous-estimer leurs difficultés ; il faudrait toujours les écouter et les accompagner."],
["s'intégrer | to integrate","s'adapter | to adapt","couramment | fluently","un cadre | setting","se faire des amis | to make friends","un préjugé | prejudice","un adolescent | teenager","une moquerie | teasing","partagé(e) entre | torn between","sous-estimer | to underestimate"],
["Les enfants apprennent vite la langue.","L'école aide beaucoup.","Les adolescents ont plus de difficultés.","Ils peuvent se sentir entre deux cultures.","Il faut les accompagner."],
["Comparatif | Les enfants s'adaptent plus vite que les adultes.","Plus-que-parfait / imparfait | Ma fille parlait déjà couramment français après un an.","Partagé entre | …se sentir partagés entre deux cultures.","Il faudrait + infinitif | Il faudrait toujours les écouter et les accompagner."])

add(310, [
"Certaines personnes préfèrent ne jamais photographier leurs voyages, pour mieux profiter du moment. Ce choix peut surprendre à l'époque des smartphones.",
"Pour ma part, je comprends ce choix, même si j'aime garder quelques souvenirs en images.",
"D'abord, ne pas prendre de photos permet d'être pleinement présent. Au lieu de chercher le bon angle ou de vérifier son écran, on regarde vraiment le paysage, on écoute les sons et on parle avec les habitants. Le souvenir devient alors plus fort.",
"Ensuite, cette attitude libère de la pression des réseaux sociaux. Beaucoup de voyageurs photographient surtout pour publier, si bien qu'ils vivent leur voyage pour les autres plutôt que pour eux-mêmes.",
"Certes, les photos permettent de revivre ses voyages des années plus tard et de les partager avec sa famille. Sans elles, certains souvenirs finissent par s'effacer.",
"En définitive, l'idéal est sans doute de trouver un équilibre : prendre quelques photos, puis ranger son téléphone pour profiter pleinement de l'instant."],
["photographier | to photograph","profiter du moment | to enjoy the moment","être présent(e) | to be present","un angle | angle","un paysage | landscape","libérer | to free","publier | to post","revivre | to relive","s'effacer | to fade","un équilibre | balance"],
["Sans photos, on vit mieux le moment.","On regarde vraiment le paysage.","On voyage pour soi, pas pour les autres.","Les photos aident à se souvenir.","Il faut un équilibre."],
["Au lieu de + infinitif | Au lieu de chercher le bon angle, on regarde le paysage.","Si bien que | …si bien qu'ils vivent leur voyage pour les autres.","Plutôt que | …pour les autres plutôt que pour eux-mêmes.","Sans + pronom | Sans elles, certains souvenirs s'effacent."])

add(311, [
"Avant de choisir un restaurant, un hôtel ou une activité, beaucoup de gens consultent les avis sur Internet. Cette habitude nous empêche-t-elle de faire nos propres découvertes ?",
"Pour ma part, je pense que les avis sont utiles, mais qu'ils peuvent effectivement limiter notre spontanéité.",
"D'abord, les avis en ligne nous aident à éviter les mauvaises surprises. Quand on arrive dans une ville inconnue, lire les commentaires d'autres clients permet de trouver un bon restaurant ou un hôtel propre.",
"Ensuite, si l'on suit toujours les avis, on va tous aux mêmes endroits, souvent les plus touristiques. On perd le plaisir de la découverte, de l'imprévu, et parfois les meilleures adresses, qui sont peu connues.",
"Certes, certains avis sont faux ou exagérés, si bien qu'il faut les lire avec prudence. Il est vrai aussi qu'une mauvaise expérience peut devenir un bon souvenir, et que se perdre fait partie du voyage.",
"En définitive, les avis sont un outil pratique, mais il faudrait parfois oser les ignorer et laisser une place au hasard pour vivre de vraies découvertes."],
["un avis | review","consulter | to check","une découverte | discovery","la spontanéité | spontaneity","une mauvaise surprise | unpleasant surprise","un commentaire | comment","touristique | touristy","l'imprévu | the unexpected","une adresse | place","le hasard | chance"],
["Les avis évitent les mauvaises surprises.","On va tous aux mêmes endroits.","On perd le plaisir de la découverte.","Certains avis sont faux.","Il faut laisser une place au hasard."],
["Quand + présent | Quand on arrive dans une ville inconnue, lire les avis aide.","Si + présent | Si l'on suit toujours les avis, on va aux mêmes endroits.","Relatif « qui » | …les meilleures adresses, qui sont peu connues.","Il faudrait + infinitif | Il faudrait parfois oser les ignorer."])

add(312, [
"Certaines personnes préfèrent ne pas parler de leurs projets à leur entourage avant de les avoir réalisés. Est-ce une bonne idée ?",
"Pour ma part, je pense que c'est souvent une bonne idée, surtout pour les projets importants ou incertains.",
"D'abord, garder ses projets pour soi évite la pression et les jugements. Quand on annonce un projet, comme un changement de carrière ou une immigration, certaines personnes donnent des avis négatifs qui peuvent décourager. Quand j'ai préparé mon départ pour le Canada, j'ai attendu d'avoir mon visa avant d'en parler.",
"Ensuite, certaines études montrent que parler trop tôt de ses objectifs peut donner une satisfaction immédiate, si bien qu'on est ensuite moins motivé pour les atteindre.",
"Certes, partager ses projets peut aussi apporter du soutien, des conseils utiles et de l'aide concrète. Il est vrai que, pour certains projets familiaux, il est normal d'en parler avec ses proches.",
"En définitive, il vaut souvent mieux garder ses projets discrets jusqu'à ce qu'ils soient bien avancés, tout en les partageant avec quelques personnes de confiance."],
["un projet | plan","l'entourage | people around you","réaliser | to carry out","incertain(e) | uncertain","la pression | pressure","un jugement | judgement","décourager | to discourage","une satisfaction immédiate | instant gratification","atteindre un objectif | to reach a goal","une personne de confiance | trusted person"],
["Garder ses projets évite la pression.","Certains avis découragent.","Parler trop tôt réduit la motivation.","Partager apporte du soutien.","On peut se confier à quelques personnes."],
["Avant de + infinitif passé | …avant de les avoir réalisés.","Si bien que | …si bien qu'on est moins motivé.","Jusqu'à ce que + subjonctif | …jusqu'à ce qu'ils soient bien avancés.","Tout en + participe | …tout en les partageant avec quelques personnes."])

add(313, [
"Aujourd'hui, beaucoup de gens cherchent à transformer leurs loisirs en source de revenus : vendre ses créations, donner des cours ou devenir créateur de contenu. Est-ce une bonne chose ?",
"Pour ma part, je pense que cela peut être positif, mais qu'il faut faire attention à ne pas perdre le plaisir.",
"D'abord, gagner de l'argent grâce à une passion est une belle opportunité. Une personne qui aime cuisiner peut vendre ses pâtisseries, un photographe amateur peut vendre ses photos. Pour certains, cela permet même de changer de carrière et de faire un métier qui les passionne.",
"Ensuite, ces revenus complémentaires peuvent aider les familles face à l'augmentation du coût de la vie.",
"Certes, quand un loisir devient une obligation, il peut perdre tout son charme. On ressent la pression des clients, des délais et des résultats, si bien que ce qui était une source de détente devient une source de stress. Il est important de garder aussi des activités qu'on fait seulement pour le plaisir.",
"En définitive, transformer un loisir en revenu peut être une bonne chose, à condition de préserver l'équilibre et de ne pas oublier pourquoi on aimait cette activité au départ."],
["un loisir | hobby","une source de revenus | source of income","une création | creation","un créateur de contenu | content creator","une passion | passion","un revenu complémentaire | side income","le coût de la vie | cost of living","une obligation | obligation","la détente | relaxation","préserver | to preserve"],
["Une passion peut rapporter de l'argent.","Cela peut changer une carrière.","Le loisir peut perdre son charme.","La pression peut créer du stress.","Il faut garder des activités pour le plaisir."],
["Relatif « qui » | …un métier qui les passionne.","Quand + présent | Quand un loisir devient une obligation, il perd son charme.","Si bien que | …si bien que ce qui était une détente devient un stress.","À condition de + infinitif | …à condition de préserver l'équilibre."])

json.dump(M, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print('Tâche 3 models:', len(M))
