#!/usr/bin/env python3
"""Give every question in content/tcf/<theme>.json a theme from the 70 (js/themes.js): field "th".

1. Keyword rules on the question's French and English title (first rule that matches wins).
2. Otherwise the default for its TCF topic (DEFAULT below).
3. themes-fix.tsv (this folder) overrides both: "<tcf slug> <id><TAB><theme number>", e.g. "voyages S2.104	23".
Re-run after build.py (build.py rewrites the exam questions without "th").

  python3 tools/exam-bank/themes.py          # writes the files and prints the counts
  python3 tools/exam-bank/themes.py --list   # also prints every question with its theme (to check)
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TCF = ROOT / 'content' / 'tcf'

# The closest of the 70 themes for each TCF topic
DEFAULT = {
    'sante': 45, 'travail': 27, 'environnement': 31, 'voyages': 22, 'loisirs': 26, 'technologie': 48,
    'logement': 37, 'education': 33, 'societe': 41, 'consommation': 19, 'immigration': 66, 'agriculture': 18,
    'culture': 39, 'egalite': 67, 'economie': 40, 'temps': 68, 'innovation': 42, 'avenir': 69,
    'psychologie': 46, 'justice': 43, 'medias': 38, 'politique': 41, 'mondialisation': 70, 'cadre-de-vie': 47,
}

# (theme, pattern) in order: the first match on "French title | English title" wins. Specific before general.
RULES = [
    (27, r"emploi dans|un emploi\b|poste de|un poste|offre d'emploi|entretien d'embauche|job in|job at|job interview"),
    (66, r"immigr|expatri|pays d'accueil|s'intégrer|intégration|intégrer|quitter son pays|à l'étranger.*(vivre|s'installer|habiter)|vivre à l'étranger|s'installer à l'étranger|nouvel arrivant|newcomer|\bimmigra|settling in canada|s'installer au canada|langue maternelle|culture d'origine|compatriotes|conseiller (en|d')immigration"),
    (67, r"égalité|femmes|filles et (les )?garçons|handicap|diversité|mixité|homme ou (d'une )?femme|équipes féminines|même salaire"),
    (23, r"hôtel|hotel|camping|chalet|hébergement|accommodation|se loger|chambre d'hôtel"),
    (35, r"cours de cuisine|atelier de cuisine|pâtisserie|cuisiner|cuisinent|recette|concours de cuisine|chef à domicile|chef cuisinier|services d'un chef|repas de famille avec un chef|cooking|pastry|private chef"),
    (18, r"restaurant|repas|dîner|manger|végétarien|alimentaire|alimentation|nourriture|plat|bio\b|produits bio|biologique|organic|légumes|petit-déjeuner|viande|food|meal|dish|eat"),
    (32, r"sport|piscine|natation|nager|yoga|course à pied|randonnée|ski|salle de sport|entraîn|stage de sport|gym|swim|hiking|running|cross-country|athlet|fitness"),
    (45, r"médecin|soins|malade|santé|hôpital|médicament|régime|stress\b|consultation|doctor|health|medicine|ill\b|tabac|alcool"),
    (29, r"animal|animaux|chat\b|chien|zoo|animalerie|espèces|pet\b|pets\b|dog\b|cat\b"),
    (36, r"fête|anniversaire|mariage|nouvel an|soirée d'ouverture|retraite.*fête|party|birthday|wedding|new year|festival"),
    (9,  r"enfant|famille|neveu|fils\b|sœur|frères et sœurs|baby-sitter|parents\b|garder la fille|child|family|babysit|nephew|siblings"),
    (26, r"ludothèque|cours de (piano|guitare|musique|danse|dessin|théâtre|photo)|professeur de (piano|guitare|musique)|école de (musique|danse)|musique à domicile|piano|guitare|instrument|toy and game"),
    (51, r"livres?\b|lecture|lire\b|bibliothèque|librairie|lisez|book|read|library|bookshop"),
    (38, r"télévis|télé\b|série|émission|jeu télévisé|presse|journal|journaux|actualités|médias|informations|tv\b|television|press\b|media"),
    (48, r"internet|en ligne|numérique|réseaux sociaux|écran|jeux vidéo|blog|site\b|technolog|ordinateur|outils numériques|online|social network|screen|video game|digital|computer"),
    (28, r"téléphone|portable|courrier|lettres|phone|letters"),
    (39, r"musée|exposition|spectacle|concert|théâtre|cinéma|film|festival|artiste|art\b|artistique|culturel|culture|musique|music|museum|show\b|theatre|cinema|cultural"),
    (33, r"école|université|étud|formation|cours de langue|cours du soir|langue étrangère|langues étrangères|apprendre (une|des) langue|scolaire|professeur|enseign|élèves|matière|stage de formation|auto-école|conduire|school|universit|stud|course\b|language|teach|pupil|lesson"),
    (27, r"travail|emploi|métier|carrière|entreprise|collègue|salaire|poste\b|entretien|employ|retraite|recrut|supérieur|vendeur|bureau|job|work|career|company|colleague|salary|interview"),
    (24, r"argent|riche|payé|prix\b|banque|bancaire|compte|carte de crédit|placements|bank|credit card|assurance|jeux de hasard|money|rich|insurance|gambl|cheap|pas cher|bon marché"),
    (31, r"environnement|planète|écolog|pollution|climat|énergie|énergies renouvelables|transports? en commun.*gratuit|produits locaux|eau et d'électricité|environment|planet|ecolog|pollution|climate|energy"),
    (22, r"transport|vélo|voiture|covoiturage|bus\b|train\b|avion|aéroport|déplacer|déplacements|location de|louer une voiture|croisière|voyage|vacances|séjour|excursion|circuit|tourisme|touriste|bike|car\b|carpool|plane|airport|travel|trip|holiday|cruise|tour"),
    (37, r"appartement|logement|colocation|colocataire|maison|déménag|immeuble|loyer|travaux|rénovation|chambre|quartier|apartment|housing|flat|house|move|building|neighbourhood|room"),
    (47, r"ville|campagne|urbain|city|countryside|cities"),
    (19, r"shopping|achat|achet|vêtements|magasin|courses|consomm|occasion|produits|vendre|vend\b|meuble|publicité|commerce|second-hand|clothes|shop|buy|sell|furniture|advertis"),
    (34, r"amis?\b|amitié|rencontre|voisins?\b|solitude|seul|friend|meet|neighbour|loneliness|alone"),
    (26, r"loisir|temps libre|week-end|weekend|sortie|passe-temps|jeux de société|photo|dessin|danse|instrument|piano|guitare|ludothèque|parc d'attractions|pique-nique|hobby|free time|outing|board game|drawing|dance|picnic"),
    (46, r"bonheur|heureux|beauté|beau ou belle|jeune|vieillir|rester jeune|gentillesse|épanoui|chirurgie|souvenir|happiness|happy|beauty|young|kindness|memory"),
    (41, r"politique|état\b|gouvernement|citoyen|aides sociales|associations?|bénévol|ong\b|solidarit|humanitaire|célébrités|politic|state\b|government|citizen|volunteer|charit"),
    (43, r"justice|loi\b|liberté d'expression|caméras|surveillance|vol\b|stolen|freedom of expression|camera"),
    (8,  r"météo|climat dans votre ville|saison|weather|season"),
]
# Reading and Listening texts: their subjects and topic cards (checked after RULES; js/theme-guess.js)
TEXT_RULES = [
    (8,  r"météo|weather|saisons?\b"),
    (52, r"philosoph|morale\b|libre arbitre|free will"),
    (51, r"littérat|roman\b|écrivain|poésie|poème|literary|novel|writer|poetry"),
    (49, r"mémoire & histoire|historique|commémor|patrimoine|history|heritage"),
    (42, r"sciences?\b|scientif|cerveau|bioéthique|innovation|research|brain"),
    (50, r"débat|rhétorique|plaidoirie|discours|debate|rhetoric"),
    (53, r"humour|chronique humoristique|idiom"),
    (66, r"langue & identité|francophonie|identité|belonging"),
    (58, r"ma journée|routine|daily life|vie quotidienne"),
    (9,  r"moi et ma famille|family and friends"),
    (15, r"ma maison|home\b"),
    (47, r"la ville|places in town"),
    (41, r"démocratie|society|société|vote"),
]
# every keyword must start a word (so 'eat' doesn't match 'theatre', 'site' doesn't match 'visite')
JS_RULES = TEXT_RULES + RULES   # texts: their specific subjects first
RULES = [(n, re.compile(r'(?<!\w)(?:' + p + ')', re.I)) for n, p in RULES]


def write_js():
    """js/theme-guess.js: the same rules for texts in the app (Reading, Listening): ThemeGuess.guess('title subject…') -> theme or 0"""
    body = ',\n'.join(f'    [{n}, {json.dumps(p, ensure_ascii=False)}]' for n, p in JS_RULES)
    js = ('// theme-guess.js - made by tools/exam-bank/themes.py: do not edit by hand.\n'
          '// ThemeGuess.guess(text) -> the first of the 70 themes (js/themes.js) whose keywords start a word in the text, or 0.\n'
          'window.ThemeGuess = (function () {\n    const RULES = [\n' + body + '\n    ].map(([n, p]) => [n, new RegExp(\'(?<![\\\\p{L}\\\\d_])(?:\' + p + \')\', \'iu\')]);\n'
          '    return { guess: (text) => { const s = String(text || \'\'); const r = RULES.find(([, rx]) => rx.test(s)); return r ? r[0] : 0; } };\n})();\n')
    (ROOT / 'js' / 'theme-guess.js').write_text(js, encoding='utf-8')


def main():
    write_js()
    fixes = {}
    fx = HERE / 'themes-fix.tsv'
    if fx.exists():
        for line in fx.read_text(encoding='utf-8').splitlines():
            if line.strip() and not line.startswith('#'):
                k, v = line.split('\t')[:2]
                fixes[k.strip()] = int(v)
    ix = json.loads((TCF / 'index.json').read_text(encoding='utf-8'))
    counts, how = {}, {'rule': 0, 'default': 0, 'fix': 0}
    rows, listing, wlisting = [], [], []
    for meta in ix['themes']:
        slug = meta['slug']
        path = TCF / f'{slug}.json'
        t = json.loads(path.read_text(encoding='utf-8'))
        for p in t['prompts']:
            key = f'{slug} {p["id"]}'
            text = f'{p.get("title", "")} | {p.get("title_en", "")}'
            th, why = None, 'default'
            if key in fixes:
                th, why = fixes[key], 'fix'
            else:
                for n, rx in RULES:
                    if rx.search(text):
                        th, why = n, 'rule'
                        break
            if th is None:
                th = DEFAULT[slug]
            p['th'] = th
            how[why] += 1
            if p['task'][0] == 'S':
                counts[th] = counts.get(th, 0) + 1
            rows.append((p['task'], th, why, slug, p['id'], p.get('title', '')))
        path.write_text(json.dumps(t, ensure_ascii=False), encoding='utf-8')
        for k, p in enumerate(t['prompts']):
            line = '' if p['task'] in ('S1', 'S3') else ' '.join(p['prompt'][:1])
            line = line.replace('Document 1. ', '')
            if len(line) > 110:
                line = line[:110].rsplit(' ', 1)[0] + '…'
            q = {'id': f'tcf-{slug}-{p["id"]}', 't': p['task'], 'th': p['th'], 's': 'exam' if p.get('src') == 'exam' else 'pack',
                 'n': p.get('exam', 0), 'fr': p.get('title', ''), 'en': p.get('title_en', ''), 'l': line}
            if p.get('freq'):
                q['f'] = p['freq']
            (listing if p['task'][0] == 'S' else wlisting).append(q)
    # Small files with every speaking / writing question for the Questions lists (the full question loads its theme file)
    listing.sort(key=lambda q: (q['t'], q['s'] != 'exam', q['n'] or 0, q['id']))
    (TCF / 'speaking-list.json').write_text(json.dumps({'v': 1, 'q': listing}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    wlisting.sort(key=lambda q: (q['t'], q['s'] != 'exam', q['n'] or 0, q['id']))
    (TCF / 'writing-list.json').write_text(json.dumps({'v': 1, 'q': wlisting}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print('Speaking questions per theme:', dict(sorted(counts.items())))
    print('How:', how)
    if '--list' in sys.argv:
        for r in sorted(rows):
            print('\t'.join(map(str, r)))


if __name__ == '__main__':
    main()
