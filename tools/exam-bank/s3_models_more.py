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

json.dump(M, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print('Tâche 3 models:', len(M))
