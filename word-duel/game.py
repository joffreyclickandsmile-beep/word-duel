import random
import sys

WORDS = [
    # Nature
    ("SOLEIL",    "Je brille dans le ciel et réchauffe la Terre."),
    ("OCEAN",     "Je couvre plus de 70% de la surface de la planète."),
    ("MONTAGNE",  "Je suis plus haute qu'une colline, mais pas une planète."),
    ("NUAGE",     "Je flotte dans le ciel et parfois je pleure."),
    ("ETOILE",    "Je brille la nuit et suis à des années-lumière."),
    ("FORET",     "Je suis plein d'arbres et d'animaux sauvages."),
    ("RIVIERE",   "Je coule doucement vers la mer, mais je ne suis pas pressée."),
    ("VOLCAN",    "Je dors souvent, mais quand je me réveille, la lave coule."),
    ("DESERT",    "Il y fait très chaud le jour et très froid la nuit, sans une goutte d'eau."),
    ("GLACIER",   "Je suis une rivière de glace qui avance très lentement."),
    ("AURORE",    "Je suis un spectacle de lumières colorées dans le ciel polaire."),
    ("TORNADE",   "Je tourbillonne et dévaste tout sur mon passage."),
    ("CASCADE",   "Je suis de l'eau qui tombe en hauteur depuis une falaise."),
    ("MARAIS",    "Je suis entre la terre et l'eau, les grenouilles m'adorent."),
    # Animaux
    ("CHEVAL",    "Je cours vite, j'ai une crinière, et les cowboys m'adorent."),
    ("DAUPHIN",   "Je suis un mammifère marin très intelligent et joueur."),
    ("PAPILLON",  "Je commence ma vie en chenille avant de m'envoler."),
    ("CROCODILE", "Je suis un reptile très ancien qui se cache dans les rivières."),
    ("MANCHOT",   "Je porte un smoking naturel mais je ne vole pas."),
    ("RENARD",    "Je suis roux, rusé, et j'adore les poules."),
    ("BALEINE",   "Je suis le plus grand animal de la planète."),
    ("HIBOU",     "Je chasse la nuit et je peux tourner la tête à 270 degrés."),
    ("PIEUVRE",   "J'ai huit bras et je peux changer de couleur."),
    ("GIRAFE",    "Mon cou mesure jusqu'à deux mètres de long."),
    # Objets du quotidien
    ("LIVRE",     "Je contiens des histoires et du savoir, mais je ne parle pas."),
    ("HORLOGE",   "J'ai des aiguilles mais je ne couds pas."),
    ("GUITARE",   "Je chante quand on me touche, mais je n'ai pas de voix."),
    ("JARDIN",    "On m'arrose, on me taille, et j'offre des fleurs ou des légumes."),
    ("FENETRE",   "Je laisse entrer la lumière sans laisser entrer le vent."),
    ("CLAVIER",   "On me tape dessus pour écrire, mais je ne souffre pas."),
    ("PARAPLUIE", "Je m'ouvre quand il pleut et me ferme quand il fait beau."),
    ("MIROIR",    "Je te montre ton reflet, mais tout y est inversé."),
    ("BOUSSOLE",  "Je pointe toujours vers le nord, quoi qu'il arrive."),
    ("LOUPE",     "Je grossis les objets sans les toucher."),
    ("CADENAS",   "Je protège sans faire de bruit."),
    ("MARTEAU",   "Je frappe les clous mais je ne suis pas en colère."),
    ("LUNETTES",  "Je me pose sur le nez pour aider à voir."),
    ("BOUGIE",    "Je brille dans le noir et je fonds avec le temps."),
    # Nourriture
    ("FROMAGE",   "Plus je vieillis, plus j'ai de valeur — surtout en France."),
    ("CHOCOLAT",  "Je suis noir, au lait ou blanc, et je fonds dans la bouche."),
    ("BAGUETTE",  "Je suis longue, croustillante, et très française."),
    ("ANANAS",    "J'ai une couronne mais je ne suis pas un roi."),
    ("CERISE",    "Je suis rouge, petite, et j'arrive toujours en dernier sur le gâteau."),
    ("MOUTARDE",  "Je suis jaune, piquante, et indispensable dans les sandwichs."),
    ("CITRON",    "Je suis jaune et acide, mais on me met dans tous les cocktails."),
    # Lieux & constructions
    ("CHATEAU",   "Je suis une grande demeure fortifiée du Moyen Âge."),
    ("PHARE",     "Je guide les bateaux dans la nuit depuis le bord de mer."),
    ("PYRAMIDE",  "J'ai une base carrée et quatre faces triangulaires."),
    ("SOUTERRAIN","Je suis un passage creusé sous la terre."),
    ("LABYRINTHE","On entre facilement, mais on a du mal à sortir."),
    # Concepts & divers
    ("REVE",      "Je viens la nuit et disparais au réveil."),
    ("SILENCE",   "Je suis partout quand il n'y a aucun bruit."),
    ("OMBRE",     "Je suis ton double sombre qui te suit quand il y a du soleil."),
    ("MEMOIRE",   "Je garde le passé vivant dans ta tête."),
    ("HASARD",    "Je décide quand personne ne décide."),
]

HINTS = {
    "SOLEIL":     ["Je suis une étoile.", "Les plantes ont besoin de moi pour pousser.", "Je me lève à l'est."],
    "OCEAN":      ["Je suis salé.", "Des baleines vivent en moi.", "Je borde les continents."],
    "LIVRE":      ["Je me lis.", "J'ai des pages.", "On me trouve dans une bibliothèque."],
    "HORLOGE":    ["Je mesure quelque chose d'invisible.", "Je fais tic-tac.", "J'ai des chiffres de 1 à 12."],
    "MONTAGNE":   ["J'ai un sommet.", "On peut me skier en hiver.", "Je suis faite de roche."],
    "GUITARE":    ["J'ai des cordes.", "Je suis un instrument de musique.", "Les rockeurs m'adorent."],
    "NUAGE":      ["Je suis fait de vapeur d'eau.", "Je peux être blanc ou gris.", "Je précède la pluie."],
    "FROMAGE":    ["Je suis fabriqué à partir de lait.", "La France en produit plus de 1000 variétés.", "Je peux sentir fort."],
    "ETOILE":     ["Je suis un astre.", "Je brille la nuit.", "Certaines ont des planètes autour d'elles."],
    "JARDIN":     ["Je suis dehors.", "On peut y cultiver des légumes.", "Il faut m'entretenir."],
    "CHEVAL":     ["Je suis un mammifère.", "On peut me monter.", "Je hennis."],
    "FENETRE":    ["Je suis dans un mur.", "Je suis faite de verre.", "On peut m'ouvrir et me fermer."],
    "FORET":      ["Je suis composé d'arbres.", "Des champignons poussent en moi.", "Je produis de l'oxygène."],
    "CLAVIER":    ["Je suis un périphérique d'ordinateur.", "J'ai des touches avec des lettres.", "AZERTY ou QWERTY."],
    "RIVIERE":    ["Je suis de l'eau douce.", "J'ai deux rives.", "Je me jette dans un fleuve ou la mer."],
    "VOLCAN":     ["Je suis une montagne particulière.", "Du magma se trouve en moi.", "Je suis souvent sur une île."],
    "DESERT":     ["Je suis très grand et très sec.", "Le Sahara est le plus célèbre.", "Des dunes de sable me composent."],
    "GLACIER":    ["Je suis fait de glace ancienne.", "Je recule à cause du réchauffement.", "On me trouve en montagne ou aux pôles."],
    "AURORE":     ["Je me produis près des pôles.", "Je suis verte, rouge ou violette.", "Je suis causée par des particules solaires."],
    "TORNADE":    ["Je suis un phénomène météorologique.", "Je suis comme une toupie géante.", "Les États-Unis en ont beaucoup."],
    "CASCADE":    ["Je suis spectaculaire à regarder.", "Je produis un bruit de fond apaisant.", "Niagara est une des plus célèbres."],
    "MARAIS":     ["Je suis un écosystème très riche.", "On y trouve des roseaux.", "Je suis entre la terre ferme et l'eau."],
    "DAUPHIN":    ["Je communique par ultrasons.", "Je suis très intelligent.", "Je vis en groupe appelé 'pod'."],
    "PAPILLON":   ["Je passe par la chrysalide.", "Mes ailes ont des motifs.", "Je butine les fleurs."],
    "CROCODILE":  ["Je suis l'un des plus vieux reptiles.", "Mes dents restent visibles quand ma bouche est fermée.", "Je pleure faussement selon l'expression."],
    "MANCHOT":    ["Je vis dans l'hémisphère sud.", "Je nage très bien.", "Je suis l'emblème de Linux."],
    "RENARD":     ["Je suis un canidé.", "Mon cri s'appelle le glapissement.", "Mon pelage est souvent roux."],
    "BALEINE":    ["Je suis un mammifère, pas un poisson.", "Je respire par un évent.", "Ma chanson est célèbre."],
    "HIBOU":      ["Je suis un rapace nocturne.", "Mon cri s'appelle le hululement.", "Je peux voir dans le noir."],
    "PIEUVRE":    ["J'ai trois cœurs.", "Mon sang est bleu.", "Je peux régénérer mes bras."],
    "GIRAFE":     ["Je suis le plus grand animal terrestre.", "Ma langue est bleue-noire.", "Je vis en Afrique."],
    "PARAPLUIE":  ["Je suis pliant.", "Je suis souvent noir.", "Je me retourne par grand vent."],
    "MIROIR":     ["Je suis fait de verre argenté.", "Les vampires n'y voient pas leur reflet.", "Blanche-Neige en connaît un."],
    "BOUSSOLE":   ["J'utilise le champ magnétique terrestre.", "Je suis indispensable en randonnée.", "Mon aiguille est aimantée."],
    "LOUPE":      ["Je suis une lentille convexe.", "Sherlock Holmes m'utilise.", "Je peux aussi allumer du feu au soleil."],
    "CADENAS":    ["J'ai un code ou une clé.", "Je suis accroché à des ponts parfois.", "Je ferme sans être intégré à une porte."],
    "MARTEAU":    ["J'ai un manche et une tête.", "Thor en possède un légendaire.", "Je suis l'outil le plus basique."],
    "LUNETTES":   ["Je corrige la vue.", "Ray-Ban en fabrique.", "Je suis aussi utile au soleil."],
    "BOUGIE":     ["Je suis en cire.", "Je suis soufflée le jour d'anniversaire.", "Je donne une lumière tremblante."],
    "CHOCOLAT":   ["Je viens des fèves de cacao.", "La Belgique et la Suisse en sont célèbres.", "Je fond à 37°C, comme le corps humain."],
    "BAGUETTE":   ["Je suis cuite deux fois par jour.", "Je mesure 65 cm.", "Je suis classée au patrimoine de l'UNESCO."],
    "ANANAS":     ["Je pousse au sol, pas dans un arbre.", "Je contiens une enzyme qui digère les protéines.", "Je viens d'Amérique du Sud."],
    "CERISE":     ["Je pousse en grappes.", "Je suis la première à mûrir au printemps.", "Je sers à faire du kirsch."],
    "MOUTARDE":   ["Je viens de graines broyées.", "Dijon est ma capitale.", "Je suis utilisée depuis l'Antiquité."],
    "CITRON":     ["Je suis riche en vitamine C.", "Je suis originaire d'Asie.", "Mon zeste parfume les gâteaux."],
    "CHATEAU":    ["On m'a souvent entouré de douves.", "Je suis souvent visité en France.", "J'ai des tours et des créneaux."],
    "PHARE":      ["Je suis souvent sur une falaise ou un îlot.", "Ma lumière tourne.", "Virginia Woolf a écrit un roman sur moi."],
    "PYRAMIDE":   ["Les pharaons y étaient enterrés.", "Il y en a aussi au Mexique.", "Je suis l'une des 7 merveilles du monde."],
    "SOUTERRAIN": ["On me creuse pour passer dessous.", "Les catacombes en sont un exemple.", "Les taupes y vivent."],
    "LABYRINTHE": ["Le Minotaure y habitait selon les Grecs.", "On en trouve dans les jardins.", "Il faut trouver la sortie."],
    "REVE":       ["Je me passe pendant le sommeil.", "Freud m'a analysé.", "Je peux être prophétique ou cauchemardesque."],
    "SILENCE":    ["Je suis l'absence de son.", "John Cage a composé une œuvre de 4'33\" de moi.", "Je pèse parfois très lourd."],
    "OMBRE":      ["Je disparais quand il n'y a pas de lumière.", "Je suis plus longue le matin et le soir.", "Peter Pan a perdu la sienne."],
    "MEMOIRE":    ["Je peux être courte ou longue.", "Les éléphants en auraient une excellente.", "L'amnésie est ma perte."],
    "HASARD":     ["Les dés me représentent.", "Einstein disait que Dieu ne joue pas aux dés.", "Je me cache parfois derrière la chance."],
}

MAX_TRIES = 6


def display_word(guessed, word):
    return "  ".join(c if c in guessed else "_" for c in word)


def play_round(word, clue):
    guessed = set()
    tries_left = MAX_TRIES
    hint_index = 0
    wrong_letters = []

    print("\n" + "═" * 52)
    print(f"  INDICE : {clue}")
    print("═" * 52)

    while tries_left > 0:
        print(f"\n  Mot    : {display_word(guessed, word)}")
        print(f"  Essais : {'♥ ' * tries_left}{'· ' * (MAX_TRIES - tries_left)}")
        if wrong_letters:
            print(f"  Faux   : {', '.join(wrong_letters)}")

        action = input("\n  Lettre / mot entier (ou 'aide') : ").strip().upper()

        if not action:
            continue

        if action == "AIDE":
            hints = HINTS.get(word, [])
            if hint_index < len(hints):
                print(f"\n  >> Indice #{hint_index + 1} : {hints[hint_index]}")
                hint_index += 1
                tries_left -= 1
            else:
                print("  Pas d'autres indices disponibles !")
            continue

        if len(action) > 1:
            if action == word:
                print(f"\n  Mot    : {display_word(set(word), word)}")
                print(f"\n  Bravo ! Le mot était bien \"{word}\" !")
                return tries_left
            else:
                print(f"  Non, ce n'est pas \"{action}\".")
                tries_left -= 1
                continue

        if not action.isalpha():
            print("  Entrez une seule lettre ou le mot complet.")
            continue

        if action in guessed or action in wrong_letters:
            print(f"  Vous avez déjà essayé '{action}'.")
            continue

        if action in word:
            guessed.add(action)
            if all(c in guessed for c in word):
                print(f"\n  Mot    : {display_word(guessed, word)}")
                print(f"\n  Bravo ! Le mot était bien \"{word}\" !")
                return tries_left
            print(f"  Bien vu, '{action}' est dans le mot !")
        else:
            wrong_letters.append(action)
            tries_left -= 1
            print(f"  '{action}' n'est pas dans le mot.")

    print(f"\n  Perdu ! Le mot était : \"{word}\"")
    return 0


def main():
    print("\n" + "=" * 52)
    print("           W O R D   D U E L")
    print("=" * 52)
    print("  Devine le mot en moins de 6 essais.")
    print("  Tape une lettre, le mot entier, ou 'aide'.")
    print("  (Chaque indice coûte un essai.)\n")

    score = 0
    pool = random.sample(WORDS, min(5, len(WORDS)))

    for i, (word, clue) in enumerate(pool, 1):
        print(f"\n  --- Round {i}/{len(pool)} ---")
        score += play_round(word, clue)

        if i < len(pool):
            again = input("\n  Prochain mot ? (Entrée pour continuer, 'q' pour quitter) : ").strip().lower()
            if again == "q":
                break

    print("\n" + "=" * 52)
    print(f"  Score final : {score} points")
    print("=" * 52 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  A bientot !\n")
        sys.exit(0)
