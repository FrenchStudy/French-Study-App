// Exam themes for the past-exam speaking questions (Speaking → Questions).
// The real Tâche 2 and Tâche 3 questions are grouped into a few big exam themes instead of
// the 70 Vocab themes: 7 for Tâche 2 (the role-play scenes) and 9 for Tâche 3 (the opinion
// themes). Made from the user's lists EO_Tache_2/3_20261201.txt (5 Dec 2026); the key is the
// past-exam number (q.n in content/tcf/speaking-list.json).
window.EXAM_THEMES = {
 "S2": [
  {
   "k": "logement",
   "e": "🏠",
   "name": "Housing"
  },
  {
   "k": "hotel",
   "e": "🏨",
   "name": "Hotel & holidays"
  },
  {
   "k": "loisirs",
   "e": "🎨",
   "name": "Classes & leisure"
  },
  {
   "k": "transports",
   "e": "🚌",
   "name": "Transport & town"
  },
  {
   "k": "evenements",
   "e": "🎉",
   "name": "Volunteering & events"
  },
  {
   "k": "emploi",
   "e": "💼",
   "name": "Jobs & services"
  },
  {
   "k": "canada",
   "e": "🍁",
   "name": "Life in Canada & health"
  }
 ],
 "S3": [
  {
   "k": "technologie",
   "e": "📱",
   "name": "Technology, Internet & media"
  },
  {
   "k": "immigration",
   "e": "🌍",
   "name": "Living abroad & integration"
  },
  {
   "k": "travail",
   "e": "💼",
   "name": "Work & career"
  },
  {
   "k": "famille",
   "e": "👨‍👩‍👧",
   "name": "Family & relationships"
  },
  {
   "k": "sante",
   "e": "🥗",
   "name": "Health, food & well-being"
  },
  {
   "k": "societe",
   "e": "🤝",
   "name": "Society, culture & citizenship"
  },
  {
   "k": "environnement",
   "e": "🌱",
   "name": "Environment & consumption"
  },
  {
   "k": "education",
   "e": "🎓",
   "name": "Education & languages"
  },
  {
   "k": "voyage",
   "e": "🧳",
   "name": "Travel & tourism"
  }
 ]
};
window.EXAM_THEME_OF = {"S2":{"1":"loisirs","2":"emploi","3":"logement","4":"hotel","5":"transports","6":"emploi","7":"logement","8":"transports","9":"hotel","10":"loisirs","11":"logement","12":"canada","13":"loisirs","14":"transports","15":"emploi","16":"logement","17":"emploi","18":"logement","19":"transports","20":"hotel","21":"loisirs","22":"emploi","23":"loisirs","24":"hotel","25":"evenements","26":"logement","27":"loisirs","28":"loisirs","29":"evenements","30":"canada","31":"emploi","32":"loisirs","33":"hotel","34":"hotel","35":"evenements","36":"hotel","37":"evenements","38":"hotel","39":"logement","40":"evenements","41":"evenements","42":"loisirs","43":"loisirs","44":"hotel","45":"loisirs","46":"transports","47":"loisirs","48":"emploi","49":"evenements","50":"loisirs","51":"canada","52":"evenements","53":"loisirs","54":"loisirs","55":"transports","56":"canada","57":"loisirs","58":"loisirs","59":"loisirs","60":"loisirs","61":"loisirs","62":"hotel","63":"hotel","64":"loisirs","65":"hotel","66":"evenements","67":"loisirs","68":"evenements","69":"hotel","70":"emploi","71":"hotel","72":"evenements","73":"canada","74":"loisirs","75":"loisirs","76":"hotel","77":"evenements","78":"evenements","79":"loisirs","80":"hotel","81":"emploi","82":"emploi","83":"hotel","84":"loisirs","85":"loisirs","86":"hotel","87":"loisirs","88":"evenements","89":"loisirs","90":"evenements","91":"loisirs","92":"loisirs","93":"transports","94":"loisirs","95":"emploi","96":"transports","97":"emploi","98":"emploi","99":"canada","100":"hotel","101":"hotel","102":"loisirs","103":"loisirs","104":"hotel","105":"loisirs","106":"emploi","107":"hotel","108":"canada","109":"transports","110":"loisirs","111":"loisirs","112":"transports","113":"hotel","114":"hotel","115":"evenements","116":"loisirs","117":"evenements","118":"canada","119":"transports","120":"hotel","121":"hotel","122":"canada","123":"emploi","124":"logement","125":"loisirs","126":"canada","127":"loisirs","128":"loisirs","129":"transports","130":"evenements","131":"evenements","132":"logement","133":"loisirs","134":"hotel","135":"loisirs","136":"evenements","137":"evenements","138":"transports","139":"logement","140":"loisirs","141":"transports","142":"loisirs","143":"evenements","144":"hotel","145":"loisirs","146":"transports","147":"loisirs","148":"logement","149":"loisirs","150":"logement","151":"loisirs","152":"evenements","153":"emploi","154":"hotel","155":"loisirs","156":"evenements","157":"loisirs","158":"emploi","159":"loisirs","160":"transports","161":"evenements","162":"hotel","163":"hotel","164":"evenements","165":"canada","166":"logement","167":"evenements","168":"emploi","169":"emploi","170":"transports","171":"hotel","172":"transports","173":"loisirs","174":"logement","175":"evenements","176":"loisirs","177":"evenements","178":"loisirs","179":"loisirs","180":"loisirs","181":"logement","182":"hotel","183":"hotel","184":"logement","185":"canada","186":"emploi","187":"canada","188":"transports","189":"evenements","190":"emploi","191":"hotel","192":"hotel","193":"canada","194":"logement","195":"evenements","196":"evenements","197":"evenements","198":"canada","199":"transports","200":"loisirs","201":"emploi","202":"evenements","203":"logement","204":"transports","205":"loisirs","206":"logement","207":"logement","208":"hotel","209":"evenements","210":"evenements","211":"loisirs","212":"canada","213":"logement","214":"loisirs","215":"evenements","216":"loisirs","217":"loisirs","218":"loisirs","219":"hotel","220":"emploi","221":"loisirs","222":"emploi","223":"loisirs","224":"hotel","225":"transports","226":"logement","227":"loisirs","228":"loisirs","229":"emploi","230":"loisirs","231":"evenements","232":"evenements","233":"logement","234":"emploi","235":"evenements","236":"emploi","237":"emploi","238":"canada","239":"loisirs","240":"loisirs","241":"hotel","242":"evenements","243":"hotel","244":"hotel","245":"loisirs","246":"loisirs","247":"loisirs","248":"emploi","249":"emploi","250":"transports","251":"loisirs","252":"logement","253":"canada","254":"canada","255":"hotel","256":"emploi","257":"hotel","258":"evenements","259":"loisirs","260":"emploi","261":"canada","262":"hotel","263":"canada","264":"evenements","265":"hotel","266":"hotel","267":"hotel","268":"canada","269":"transports","270":"canada","271":"emploi","272":"evenements","273":"loisirs","274":"hotel","275":"hotel","276":"loisirs","277":"evenements","278":"evenements","279":"loisirs","280":"logement","281":"loisirs","282":"transports","283":"logement","284":"emploi","285":"hotel","286":"emploi","287":"evenements","288":"loisirs","289":"transports","290":"evenements","291":"evenements","292":"loisirs","293":"canada","294":"hotel","295":"evenements","296":"emploi","297":"transports","298":"loisirs","299":"loisirs","300":"emploi","301":"loisirs","302":"hotel","303":"loisirs","304":"hotel","305":"logement","306":"logement","307":"canada","308":"loisirs","309":"transports","310":"loisirs","311":"hotel","312":"loisirs","313":"hotel","314":"loisirs","315":"emploi","316":"loisirs","317":"loisirs","318":"hotel","319":"evenements","320":"hotel","321":"loisirs","322":"loisirs","323":"transports","324":"loisirs","325":"emploi","326":"canada","327":"logement","328":"evenements","329":"emploi","330":"emploi","331":"canada","332":"emploi","333":"loisirs","334":"emploi","335":"evenements","336":"logement","337":"canada","338":"transports","339":"logement","340":"loisirs","341":"loisirs","342":"canada","343":"transports","344":"evenements","345":"canada","346":"evenements","347":"emploi","348":"loisirs","349":"loisirs"},"S3":{"1":"travail","2":"immigration","3":"immigration","4":"technologie","5":"famille","6":"environnement","7":"immigration","8":"technologie","9":"technologie","10":"travail","11":"technologie","12":"immigration","13":"immigration","14":"voyage","15":"immigration","16":"technologie","17":"environnement","18":"travail","19":"sante","20":"famille","21":"travail","22":"societe","23":"immigration","24":"voyage","25":"sante","26":"travail","27":"technologie","28":"technologie","29":"famille","30":"travail","31":"sante","32":"famille","33":"travail","34":"sante","35":"technologie","36":"travail","37":"societe","38":"travail","39":"technologie","40":"technologie","41":"voyage","42":"environnement","43":"sante","44":"education","45":"immigration","46":"technologie","47":"technologie","48":"immigration","49":"sante","50":"education","51":"technologie","52":"sante","53":"immigration","54":"travail","55":"education","56":"travail","57":"societe","58":"societe","59":"immigration","60":"voyage","61":"sante","62":"environnement","63":"technologie","64":"environnement","65":"technologie","66":"famille","67":"technologie","68":"travail","69":"societe","70":"famille","71":"travail","72":"famille","73":"environnement","74":"technologie","75":"education","76":"sante","77":"voyage","78":"famille","79":"famille","80":"voyage","81":"sante","82":"immigration","83":"technologie","84":"famille","85":"education","86":"sante","87":"travail","88":"education","89":"immigration","90":"societe","91":"sante","92":"travail","93":"societe","94":"immigration","95":"technologie","96":"education","97":"immigration","98":"immigration","99":"education","100":"environnement","101":"sante","102":"societe","103":"famille","104":"societe","105":"immigration","106":"famille","107":"famille","108":"immigration","109":"sante","110":"sante","111":"technologie","112":"famille","113":"societe","114":"famille","115":"education","116":"travail","117":"technologie","118":"environnement","119":"immigration","120":"societe","121":"education","122":"education","123":"voyage","124":"sante","125":"travail","126":"travail","127":"technologie","128":"famille","129":"sante","130":"immigration","131":"environnement","132":"education","133":"immigration","134":"famille","135":"environnement","136":"societe","137":"immigration","138":"education","139":"famille","140":"technologie","141":"travail","142":"travail","143":"education","144":"sante","145":"societe","146":"famille","147":"sante","148":"voyage","149":"immigration","150":"technologie","151":"education","152":"immigration","153":"travail","154":"famille","155":"environnement","156":"technologie","157":"travail","158":"technologie","159":"environnement","160":"travail","161":"environnement","162":"societe","163":"famille","164":"technologie","165":"education","166":"societe","167":"societe","168":"environnement","169":"immigration","170":"travail","171":"technologie","172":"immigration","173":"technologie","174":"education","175":"societe","176":"technologie","177":"immigration","178":"immigration","179":"immigration","180":"technologie","181":"immigration","182":"immigration","183":"environnement","184":"technologie","185":"immigration","186":"voyage","187":"environnement","188":"societe","189":"sante","190":"technologie","191":"immigration","192":"education","193":"sante","194":"education","195":"technologie","196":"technologie","197":"travail","198":"travail","199":"societe","200":"voyage","201":"education","202":"education","203":"travail","204":"famille","205":"societe","206":"societe","207":"travail","208":"technologie","209":"famille","210":"technologie","211":"education","212":"famille","213":"technologie","214":"immigration","215":"immigration","216":"famille","217":"immigration","218":"education","219":"immigration","220":"immigration","221":"environnement","222":"technologie","223":"technologie","224":"sante","225":"travail","226":"environnement","227":"travail","228":"famille","229":"travail","230":"technologie","231":"societe","232":"societe","233":"sante","234":"education","235":"technologie","236":"voyage","237":"sante","238":"societe","239":"voyage","240":"travail","241":"famille","242":"societe","243":"sante","244":"travail","245":"famille","246":"immigration","247":"immigration","248":"technologie","249":"sante","250":"immigration","251":"travail","252":"travail","253":"famille","254":"travail","255":"environnement","256":"technologie","257":"technologie","258":"technologie","259":"technologie","260":"travail","261":"immigration","262":"immigration","263":"immigration","264":"technologie","265":"travail","266":"famille","267":"environnement","268":"education","269":"sante","270":"environnement","271":"travail","272":"technologie","273":"technologie","274":"immigration","275":"technologie","276":"travail","277":"immigration","278":"environnement","279":"sante","280":"famille","281":"famille","282":"technologie","283":"technologie","284":"technologie","285":"education","286":"societe","287":"technologie","288":"societe","289":"famille","290":"environnement","291":"technologie","292":"sante","293":"education","294":"sante","295":"travail","296":"sante","297":"travail","298":"travail","299":"technologie","300":"societe","301":"travail","302":"immigration","303":"education","304":"environnement","305":"technologie","306":"technologie","307":"famille","308":"immigration","309":"voyage","310":"technologie","311":"technologie","312":"famille","313":"societe"}};
