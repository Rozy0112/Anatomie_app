from kivy.clock import Clock
import random
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.scatter import Scatter
from kivy.uix.textinput import TextInput
from kivy.graphics import Color, RoundedRectangle
from kivy.core.window import Window
Window.clearcolor=(0.04,0.07,0.18,1)
DOSSIER="/storage/emulated/0/python/"
SYSTEMES={}
SYSTEMES["Squelettique"]=("squelettique.jpg","""DEFINITION
206 os chez l'adulte, environ 300 a la naissance. Certains fusionnent en grandissant, comme ceux du crane et du bassin. L'os n'est pas mort : il se detruit et se reconstruit en permanence. En 10 ans, presque tout ton squelette est renouvele.

LES 5 FONCTIONS
1. Soutien : il tient le corps debout contre la gravite.
2. Protection : crane pour le cerveau, cage thoracique pour coeur et poumons, colonne pour la moelle epiniere.
3. Mouvement : les muscles tirent sur les os comme sur des leviers.
4. Fabrication du sang : la moelle rouge, au centre des os, fabrique globules rouges, blancs et plaquettes. Des milliards chaque jour.
5. Reserve : 99 pour cent du calcium du corps est stocke dans les os. Quand le sang en manque, le corps puise dedans.

COMPOSITION
- Crane 22 os, mandibule seul mobile, pour macher.
- Colonne 33 vertebres : 7 cervicales, 12 dorsales, 5 lombaires, 5 sacrees fusionnees, 4 coccygiennes. Entre elles, des disques de cartilage amortissent comme des coussins. Sans eux, chaque pas serait un choc dans le cerveau.
- Cage thoracique 12 paires de cotes + sternum. Les 2 dernieres paires sont flottantes, attachees seulement derriere.
- Bras : humerus, radius cote pouce, cubitus cote petit doigt. C'est le radius qui tourne autour du cubitus quand tu tournes la main.
- Jambe : femur plus long et plus solide, il supporte plusieurs fois ton poids. Rotule devant le genou, tibia principal, perone fin sur le cote.
- Main 27 os, pied 26 os. Plus de la moitie de tes os sont dans les mains et les pieds.

L'OS DE L'INTERIEUR
Dehors, l'os compact, dur comme de la pierre. Dedans, l'os spongieux, plein de petits trous comme une eponge, leger mais solide. Au centre, la moelle : rouge chez l'enfant, elle devient jaune, graisseuse, chez l'adulte, sauf dans le bassin, les cotes et les vertebres.

ARTICULATIONS
Fixes comme le crane, semi-mobiles comme la colonne, mobiles comme le genou et l'epaule. Le cartilage couvre les extremites, lisse comme du verre, il empeche les os de se frotter. La synovie lubrifie. Ligament relie os a os, tendon relie muscle a os. Ne confonds jamais les deux.

CROISSANCE ET REPARATION
L'os grandit par ses extremites, les cartilages de croissance. Quand ils se ferment vers 18-20 ans, on ne grandit plus. Un os casse se repare seul : un cal se forme, puis se transforme en vrai os. C'est pour ca qu'on immobilise avec un platre, pour qu'il se ressoude droit.

MALADIES
Fracture, osteoporose os qui devient poreux avec l'age, arthrose cartilage use, scoliose colonne deviee, rachitisme manque de vitamine D chez l'enfant, hernie discale disque qui sort et ecrase un nerf.

A RETENIR
Femur plus long, etrier plus petit dans l'oreille. Moelle rouge fabrique le sang. Ligament os-os, tendon muscle-os.""")
SYSTEMES["Musculaire"]=("musculaire.jpg","""DEFINITION
Plus de 600 muscles, environ 40 pour cent du poids du corps. Meme au repos, tes muscles travaillent : tenir ta tete, garder l'equilibre, respirer, faire battre le coeur.

LES 3 TYPES
1. Squelettiques : volontaires, attaches aux os, rayes au microscope. Ceux que tu commandes.
2. Cardiaque : seulement dans le coeur, involontaire, ne se fatigue jamais. Il bat environ 100000 fois par jour, toute la vie, sans pause.
3. Lisses : involontaires, dans l'estomac, l'intestin, les vaisseaux, la vessie. Ils poussent la nourriture et reglent le diametre des arteres sans que tu y penses.

PRINCIPAUX MUSCLES
Deltoide epaule, biceps devant le bras, triceps derriere, pectoraux poitrine, grand dorsal dos, abdominaux ventre, fessiers les plus puissants, quadriceps devant la cuisse, ischio-jambiers derriere, mollet pour marcher et sauter, diaphragme pour respirer, masseter machoire, un des plus forts par rapport a sa taille.

COMMENT UN MUSCLE SE CONTRACTE
Le muscle ne pousse jamais, il tire seulement. C'est pour ca qu'ils travaillent par paires antagonistes : le biceps plie le coude, le triceps le tend. Quand l'un travaille, l'autre se relache.
A l'interieur, deux proteines glissent l'une sur l'autre : l'actine et la myosine. Le cerveau envoie un signal electrique, du calcium est libere, la myosine s'accroche a l'actine et tire, des millions de fois en meme temps. L'energie vient de l'ATP, fabriquee avec le glucose et l'oxygene.
Sans assez d'oxygene, par exemple en sprint, le muscle fabrique de l'acide lactique. C'est la brulure que tu sens, et les crampes.

FORCE ET ENTRAINEMENT
Un muscle grossit quand on le force : de petites dechirures se reparen plus epaisses. Sans usage, il fond, c'est l'atrophie. Les proteines de la nourriture servent de briques. Le repos compte autant que l'effort, c'est pendant le repos qu'il se reconstruit.

CHALEUR
Les muscles produisent la chaleur du corps. Quand tu as froid, ils tremblent tout seuls pour te rechauffer : c'est le frisson.

MALADIES
Entorse ligament etire, claquage fibres dechirees, tendinite tendon enflamme, crampes, myopathie muscle qui degeneere, tetanos muscle bloque contracte.

A RETENIR
Le muscle tire, ne pousse jamais. Paires antagonistes. Diaphragme respiration, masseter macher, fessiers plus puissants.""")
SYSTEMES["Cardiovasculaire"]=("cardiovasculaire.jpg","""DEFINITION
Coeur, vaisseaux et environ 5 litres de sang. Si on mettait tous tes vaisseaux bout a bout, ils feraient environ 100000 km, plus de deux fois le tour de la Terre.

LE COEUR
Une pompe de la taille du poing, environ 300 grammes. 4 cavites : 2 oreillettes en haut qui recoivent, 2 ventricules en bas qui envoient. Le cote gauche est plus epais, il envoie le sang dans tout le corps. Le cote droit envoie seulement aux poumons, tout pres.
Les valves sont des portes a sens unique : le sang avance, il ne peut pas reculer. C'est leur fermeture qu'on entend : boum-boum.
Le rythme vient du noeud sinusal, le pacemaker naturel, un petit groupe de cellules qui envoie une impulsion electrique 60 a 100 fois par minute. Le cerveau peut accelerer ou ralentir, mais le coeur peut battre tout seul, meme hors du corps, tant qu'il recoit de l'oxygene.
Systole contraction, diastole relachement. Tension normale 12/8.

LES DEUX CIRCULATIONS
Petite circulation : coeur droit, poumons, coeur gauche. Le sang y depose le CO2 et prend l'oxygene.
Grande circulation : coeur gauche, tout le corps, coeur droit. Le sang livre oxygene et nourriture, ramasse les dechets.
Attention au piege : l'artere pulmonaire transporte du sang pauvre en oxygene, et la veine pulmonaire du sang riche. Artere veut dire qui part du coeur, pas riche en oxygene.

LES VAISSEAUX
Arteres parois epaisses, elles supportent la pression. Veines parois fines, avec des valvules anti-retour, les muscles des jambes les aident a remonter le sang. Capillaires fins comme un cheveu, c'est la seulement que se font les echanges avec les cellules.
Aorte plus grosse artere, coronaires nourrissent le coeur lui-meme, carotides montent au cerveau.

LE SANG
Globules rouges transportent l'oxygene grace a l'hemoglobine et son fer. Ils n'ont pas de noyau, vivent 120 jours, puis la rate les detruit.
Globules blancs defense, plaquettes coagulation, elles bouchent les blessures.
Plasma liquide jaune, surtout de l'eau, transporte hormones, sucre, dechets.
Groupes A, B, AB, O. O negatif donneur universel, AB positif receveur universel.

MALADIES
Hypertension pression trop forte qui use les vaisseaux, infarctus artere coronaire bouchee, le muscle du coeur meurt, AVC vaisseau du cerveau bouche ou eclate, anemie manque de globules rouges, varices veines fatiguees.

A RETENIR
Gauche riche en oxygene, droit pauvre. Artere part du coeur, veine revient, capillaire echange.""")
SYSTEMES["Respiratoire"]=("respiratoire.jpg","""DEFINITION
Son travail n'est pas de respirer de l'air, c'est d'echanger des gaz : faire entrer l'oxygene dans le sang et faire sortir le CO2, le dechet de tes cellules. Tu respires environ 20000 fois par jour sans y penser.

LE TRAJET DE L'AIR
Fosses nasales, pharynx, larynx, trachee, bronches, bronchioles, alveoles.
Le nez n'est pas un simple trou : il filtre avec ses poils, rechauffe l'air a la temperature du corps et l'humidifie. Respirer par la bouche laisse passer air froid et poussieres.
Le pharynx est un carrefour dangereux : l'air et la nourriture y passent tous les deux. L'epiglotte, un petit clapet, ferme la trachee quand tu avales. Quand elle rate, tu tousses : c'est la fausse route.
Le larynx contient les cordes vocales. L'air qui sort les fait vibrer, c'est ta voix. Plus elles sont longues, plus la voix est grave.
La trachee, 10 a 12 cm, est tenue ouverte par des anneaux de cartilage en forme de C. Sans eux, elle s'ecraserait a chaque inspiration.
Les bronches se divisent comme les branches d'un arbre, de plus en plus fines, jusqu'aux bronchioles.

LES ALVEOLES, LE VRAI LIEU D'ECHANGE
Environ 300 millions de minuscules sacs, surface totale environ 70 metres carres, un terrain de tennis dans ta poitrine. Leurs parois sont si fines que l'oxygene traverse par simple diffusion, du plus concentre vers le moins concentre, sans aucun effort. Le CO2 fait le chemin inverse.
Tout le reste du trajet ne sert qu'a amener l'air jusque la.

LES POUMONS
Droit 3 lobes, gauche 2 lobes, parce que le coeur prend la place a gauche. La plevre, une double membrane, les colle a la cage thoracique. Sans elle, les poumons se degonfleraient comme des ballons.

LE MECANISME
Le poumon ne bouge pas tout seul, il n'a pas de muscle. C'est le diaphragme, une grande coupole sous les poumons, qui fait le travail. Inspiration : il descend, la poitrine s'agrandit, l'air entre tout seul. Expiration : il remonte, l'air sort. 12 a 20 fois par minute au repos.
Le cerveau regle le rythme selon le CO2 dans le sang, pas selon l'oxygene. C'est l'accumulation de CO2 qui te donne l'envie irresistible de respirer quand tu retiens ton souffle.

MALADIES
Asthme bronches qui se retrecissent, pneumonie alveoles remplies de liquide, tuberculose bacterie qui detruit le poumon, bronchite, emphyseme alveoles detruites par le tabac.

A RETENIR
Echange dans les alveoles seulement. Diaphragme muscle principal. Epiglotte protege la trachee.""")
SYSTEMES["Digestif"]=("digestif.jpg","""DEFINITION
Un tube d'environ 9 metres, de la bouche a l'anus, plus des glandes annexes. Son travail : transformer la nourriture en molecules assez petites pour traverser dans le sang. Tant qu'un aliment est dans ce tube, il est encore, en quelque sorte, a l'exterieur de ton corps.

LA BOUCHE
Les dents broient, 32 chez l'adulte. La salive mouille et commence deja le travail : son enzyme digere l'amidon. C'est pour ca que du pain mache longtemps devient sucre. La langue melange, goute, et pousse la boulee vers le fond.

L'OESOPHAGE
Il ne laisse pas tomber la nourriture par gravite. Ses muscles la poussent par vagues, le peristaltisme. Tu pourrais avaler la tete en bas.

L'ESTOMAC
Une poche musculaire qui malaxe. Il produit de l'acide chlorhydrique, assez fort pour dissoudre du metal, et de la pepsine qui commence a digerer les proteines. Pourquoi l'estomac ne se digere-t-il pas lui-meme ? Il secrete un mucus protecteur et renouvelle sa paroi tous les quelques jours. Quand la protection rate, c'est l'ulcere.
Le resultat est une bouillie acide : le chyme.

L'INTESTIN GRELE, LE LIEU PRINCIPAL
6 a 7 metres replie dans le ventre. C'est la que presque tout se joue. Le pancreas y envoie ses enzymes, le foie y envoie la bile qui decoupe les graisses en gouttelettes, comme du savon sur l'huile.
Sa paroi est couverte de villosites, des millions de petits doigts qui multiplient la surface d'absorption jusqu'a environ 200 metres carres. Les nutriments traversent et passent dans le sang, qui les emmene d'abord au foie pour controle.

LE GROS INTESTIN
Il absorbe l'eau et les sels. Des milliards de bacteries y vivent, elles fabriquent la vitamine K et finissent ce que tu n'as pas digere. Ce qui reste forme les selles, stockees dans le rectum.
L'appendice, petit doigt au debut du gros intestin, sert de reserve de bonnes bacteries.

LES GLANDES ANNEXES
Foie plus gros organe interne, environ 1,5 kg : bile, detoxification, stockage du sucre, fabrication de proteines du sang. Il peut repousser si on en coupe une partie.
Vesicule biliaire stocke la bile. Pancreas enzymes et insuline.

MALADIES
Ulcere, reflux acide qui remonte, hepatite foie enflamme, appendicite, diarrhee eau non absorbee, constipation eau trop absorbee.

A RETENIR
Absorption dans l'intestin grele. Bile pour les graisses. Foie controle tout ce qui vient de l'intestin.""")
SYSTEMES["Nerveux"]=("nerveux.jpg","""DEFINITION
Le systeme de commande rapide. La ou les hormones mettent des minutes, le nerf met des millisecondes. Il recoit les informations, decide, et envoie les ordres.

ORGANISATION
Central : cerveau et moelle epiniere, les centres de decision.
Peripherique : les nerfs, les cables qui relient le centre au corps.
Autonome : involontaire, coeur, digestion, pupilles. Sympathique accelere en cas de danger, parasympathique calme et digere.

LE CERVEAU
Environ 1,4 kg, 86 milliards de neurones, il consomme 20 pour cent de ton energie alors qu'il ne fait que 2 pour cent de ton poids.
Lobes : frontal decision et personnalite, parietal sensations, temporal audition et memoire, occipital vision.
Cervelet derriere, equilibre et precision des mouvements. Tronc cerebral, respiration et coeur, les fonctions vitales. Hypothalamus, faim, soif, temperature, sommeil.
Il est protege par le crane, les meninges et le liquide cephalo-rachidien dans lequel il flotte. Sans ce liquide, son propre poids l'ecraserait.
L'hemisphere gauche commande le cote droit du corps, et inversement. Le langage est le plus souvent a gauche.

LE NEURONE
Dendrites recoivent, corps cellulaire decide, axone transmet, synapse transmet au suivant.
Le signal est electrique dans le neurone, chimique entre deux neurones : des neurotransmetteurs comme la dopamine et la serotonine traversent la synapse.
La myeline, une gaine de graisse autour de l'axone, accelere le signal jusqu'a 100 metres par seconde. Sans elle, comme dans la sclerose en plaques, les messages ralentissent et se perdent.
12 paires de nerfs craniens, 31 paires de nerfs rachidiens.

LE REFLEXE
Touche quelque chose de brulant : ta main se retire avant meme que tu sentes la douleur. Le signal n'est pas monte jusqu'au cerveau, il a fait demi-tour dans la moelle epiniere. Le cerveau est informe apres. C'est un raccourci de survie.

LA MEMOIRE
Apprendre, ce n'est pas stocker des fichiers. C'est renforcer des connexions entre neurones. Plus un chemin est utilise, plus il devient rapide. C'est pour ca que reviser plusieurs fois vaut mieux qu'une seule longue fois.

MALADIES
AVC vaisseau du cerveau bouche ou eclate, epilepsie tempete electrique, Alzheimer memoire qui s'efface, Parkinson mouvements qui tremblent par manque de dopamine, meningite meninges infectees.

A RETENIR
Reflexe par la moelle, pensee par le cortex. Electrique dans le neurone, chimique a la synapse.""")
SYSTEMES["Urinaire"]=("urinaire.jpg","""DEFINITION
Il filtre le sang et elimine les dechets azotes, surtout l'uree, fabriquee quand le corps casse les proteines. Sans lui, ces dechets empoisonnent le sang en quelques jours.

LES REINS
Deux organes en forme de haricot, dans le dos, de chaque cote de la colonne, au niveau des dernieres cotes. Le droit est un peu plus bas, pousse par le foie.
Chaque rein contient environ 1 million de nephrons, les unites de filtration. Ensemble, tes reins filtrent environ 180 litres par jour. Tu n'urines pourtant que 1,5 litre : presque tout est reabsorbe. C'est un tri tres fin, pas un simple filtre.

LE NEPHRON
Le glomerule, une pelote de capillaires, laisse passer l'eau et les petites molecules sous pression, mais garde les cellules et les proteines. Puis le tubule recupere ce qui est utile : eau, glucose, sels, selon les besoins du corps. Ce qui reste devient l'urine.
Si on trouve du glucose ou des proteines dans l'urine, c'est un signe que le filtre ou la reabsorption ne marche plus.

LES AUTRES ROLES DU REIN
Il ne fait pas que filtrer. Il regle la quantite d'eau du corps, les sels, l'acidite du sang et la tension arterielle avec la renine. Il fabrique l'erythropoietine, l'hormone qui ordonne a la moelle de fabriquer des globules rouges. Il active la vitamine D pour les os.
Un seul rein suffit pour vivre normalement, c'est pour ca qu'on peut en donner un.

LE TRAJET DE L'URINE
Reins, ureteres, vessie, uretre.
Les ureteres poussent l'urine par vagues musculaires, elle ne coule pas par gravite.
La vessie stocke 300 a 500 ml. Ses parois s'etirent, des capteurs previennent le cerveau vers 200 ml : c'est l'envie d'uriner. Le sphincter, un muscle en anneau, garde la sortie fermee. Chez le bebe, le controle n'est pas encore appris.
L'uretre evacue vers l'exterieur, plus court chez la femme, ce qui explique les infections urinaires plus frequentes.

MALADIES
Infection urinaire bacteries qui remontent, calculs pierres formees de sels cristallises, tres douloureux quand ils bougent, insuffisance renale reins qui ne filtrent plus, on remplace par la dialyse, une machine qui filtre le sang.

A RETENIR
Uretere vers la vessie, uretre vers l'exterieur. 180 litres filtres, 1,5 litre d'urine. Le rein regle aussi la tension.""")
SYSTEMES["Endocrinien"]=("endocrinien.jpg","""DEFINITION
Le deuxieme systeme de commande, apres le nerveux. Il envoie des hormones dans le sang : messages lents mais durables, qui agissent pendant des heures, des jours, parfois des annees, comme la croissance et la puberte.
Une hormone ne parle qu'aux cellules qui ont son recepteur, comme une cle qui n'ouvre qu'une serrure.

LE CHEF D'ORCHESTRE
L'hypothalamus, dans le cerveau, surveille le corps et commande l'hypophyse, une glande de la taille d'un pois sous le cerveau. L'hypophyse commande presque toutes les autres glandes : thyroide, surrenales, ovaires, testicules. Elle fabrique aussi l'hormone de croissance, la prolactine pour le lait, l'ocytocine pour l'accouchement et l'attachement.

LES GLANDES
Thyroide, dans le cou, regle la vitesse du metabolisme avec l'iode. Trop active : on maigrit, le coeur s'emballe. Pas assez : fatigue, prise de poids, goitre quand elle grossit.
Parathyroides, 4 petites glandes derriere la thyroide, reglent le calcium du sang.
Surrenales, sur les reins : adrenaline pour l'alerte immediate, coeur qui bat, pupilles dilatees ; cortisol pour le stress long, il libere du sucre ; aldosterone pour le sel et l'eau.
Pancreas : insuline baisse le sucre du sang en le faisant entrer dans les cellules, glucagon le fait remonter. Ils travaillent en oppose pour garder le sucre stable.
Ovaires : oestrogenes et progesterone, cycle et grossesse. Testicules : testosterone, muscles, voix, spermatozoides.
Epiphyse : melatonine, hormone du sommeil, fabriquee dans le noir. La lumiere des ecrans le soir la bloque.

LES BOUCLES DE RETROCONTROLE
Le systeme se regle tout seul. Le sucre monte, l'insuline le baisse, puis sa production s'arrete. Comme un thermostat. Presque toutes les hormones fonctionnent ainsi, par retrocontrole negatif.

MALADIES
Diabete type 1 pancreas qui ne fabrique plus d'insuline, type 2 cellules qui ne repondent plus a l'insuline, hyper et hypothyroidie, nanisme et gigantisme par hormone de croissance.

A RETENIR
Insuline baisse le sucre, glucagon le monte. Adrenaline alerte, cortisol stress long, melatonine sommeil. Hypophyse chef, hypothalamus commande.""")
SYSTEMES["Reproducteur"]=("reproducteur.jpg","""DEFINITION
Le seul systeme qui ne sert pas a garder l'individu en vie, mais a en creer un nouveau. Il fabrique les gametes, des cellules speciales a 23 chromosomes, la moitie du nombre normal. A la fecondation, 23 + 23 = 46, un nouvel individu unique.

CHEZ L'HOMME
Les testicules fabriquent les spermatozoides et la testosterone. Ils sont dans le scrotum, a l'exterieur du corps, parce que la fabrication exige environ 35 degres, un peu moins que la temperature du corps.
Un spermatozoide est presque rien : une tete avec l'ADN, un flagelle pour nager. Des millions sont fabriques chaque jour, de la puberte a la fin de la vie.
Epididyme maturation et stockage, canal deferent transport, prostate et vesicules seminales fabriquent le liquide qui nourrit et protege les spermatozoides. L'ensemble forme le sperme.

CHEZ LA FEMME
Les ovaires contiennent des la naissance tous les ovules, environ 400 arriveront a maturite dans une vie. Chaque mois, un seul est libere : l'ovulation, vers le 14e jour du cycle.
Les trompes captent l'ovule. C'est la, dans la trompe, que se fait la fecondation, pas dans l'uterus.
L'uterus se prepare chaque mois : sa paroi interne, l'endometre, s'epaissit pour recevoir un embryon. S'il n'y a pas de grossesse, cette paroi tombe : ce sont les regles. Le cycle dure environ 28 jours, commande par les oestrogenes et la progesterone.
Le col de l'uterus s'ouvre sur le vagin.

LA GROSSESSE
L'oeuf feconde descend dans l'uterus et s'y implante, la nidation, environ 6 jours apres la fecondation.
Le placenta se forme : il laisse passer oxygene et nourriture de la mere vers le foetus, et les dechets en sens inverse, sans que les deux sangs se melangent. Le cordon ombilical relie le foetus au placenta.
Environ 9 mois. Les premiers battements du coeur vers 3 semaines, tous les organes sont formes a 3 mois, ensuite le foetus surtout grandit.

LA PUBERTE
L'hypothalamus reveille l'hypophyse, qui reveille ovaires et testicules. Hormones sexuelles, croissance rapide, caracteres sexuels secondaires : voix, pilosite, seins, hanches.

MALADIES
IST infections sexuellement transmissibles, sterilite, cancers du col de l'uterus, de la prostate et du sein, grossesse extra-uterine oeuf implante dans la trompe, dangereuse.

A RETENIR
Fecondation dans la trompe, developpement dans l'uterus. 23 + 23 = 46 chromosomes. Ovulation vers le 14e jour.""")
SYSTEMES["Immunitaire"]=("immunitaire.jpg","""DEFINITION
L'armee du corps. Son travail : reconnaitre ce qui est a toi et attaquer ce qui ne l'est pas, virus, bacteries, parasites, cellules anormales. Le probleme est enorme : reconnaitre des millions de microbes jamais vus, sans jamais attaquer ton propre corps.

PREMIERE LIGNE, LES BARRIERES
Peau, mucus du nez et des bronches qui piege les poussieres, cils qui les repoussent, acide de l'estomac, larmes et salive avec des enzymes antibacteriennes. La plupart des microbes meurent la, sans entrer.

DEUXIEME LIGNE, LA DEFENSE RAPIDE
Si un microbe entre, par une coupure, les neutrophiles et macrophages arrivent et le mangent : c'est la phagocytose. Les vaisseaux se dilatent pour amener plus de soldats, d'ou l'inflammation : rougeur, chaleur, gonflement, douleur. La fievre fait partie de la defense, elle rend le corps trop chaud pour beaucoup de microbes et accelere les reactions.

TROISIEME LIGNE, LA DEFENSE PRECISE
Chaque microbe porte des marques, les antigenes. Tes lymphocytes naissent avec des recepteurs tous differents, fabriques au hasard : des milliards de combinaisons. Quand un antigene tombe exactement sur le recepteur d'un lymphocyte, celui-ci se multiplie en milliers de copies. C'est la selection clonale : l'arme est fabriquee apres avoir vu l'ennemi.
Lymphocytes B : fabriquent les anticorps. Un anticorps ne tue pas, il marque le microbe comme un drapeau. Ensuite les macrophages le mangent, ou le complement perce sa membrane.
Lymphocytes T : certains coordonnent la bataille, d'autres tuent tes propres cellules quand un virus s'y est cache. C'est necessaire, un virus dans une cellule est invisible pour les anticorps.

LE TRI DU THYMUS
Les recepteurs etant fabriques au hasard, certains reconnaissent ton propre corps. Les lymphocytes T passent donc par le thymus, une ecole tres dure : ceux qui attaquent le soi sont detruits. Plus de 95 pour cent meurent pendant ce tri. Quand le tri rate, maladies auto-immunes.

LA MEMOIRE ET LES VACCINS
Apres la bataille, des cellules memoire restent des annees. Si le meme microbe revient, il est detruit avant que tu tombes malade. Le vaccin montre un microbe affaibli ou un morceau de microbe a l'armee : elle s'entraine sans danger, et le jour de la vraie attaque elle est prete.
On attrape le rhume plusieurs fois parce que ses virus changent sans cesse de visage. La varicelle, presque une seule fois, parce qu'elle ne change pas.

LES ORGANES
Moelle osseuse fabrique tous les globules blancs, thymus trie les T, rate filtre le sang et detruit les vieux globules rouges, ganglions filtrent la lymphe, amygdales gardent l'entree de la gorge.

MALADIES
Allergie armee qui attaque l'inoffensif comme le pollen, avec les anticorps IgE. Asthme. Maladies auto-immunes. Leucemie globules blancs cancereux. SIDA : le VIH attaque les lymphocytes T coordinateurs, les chefs. L'armee existe mais ne sait plus quoi faire.

A RETENIR
B = anticorps, T = tue les cellules infectees. L'anticorps marque, il ne tue pas. Vaccin = entrainement de la memoire.""")
SYSTEMES["Lymphatique"]=("lymphatique.jpg","""DEFINITION
Le systeme de drainage et de transport des defenses. On le connait peu, mais sans lui le corps gonflerait et l'armee immunitaire ne circulerait pas.

D'OU VIENT LA LYMPHE
A chaque battement, la pression pousse un peu de plasma hors des capillaires, dans les tissus. La plus grande partie revient dans le sang, mais il en reste environ 3 litres par jour. Ce liquide, charge de dechets et parfois de microbes, doit etre ramene. C'est le travail des vaisseaux lymphatiques.
La lymphe est claire, sans globules rouges, mais pleine de lymphocytes.

LE TRAJET
Capillaires lymphatiques dans les tissus, vaisseaux de plus en plus gros, ganglions, puis le canal thoracique, le plus gros vaisseau lymphatique, qui se jette dans une veine sous la clavicule. La lymphe retourne ainsi dans le sang.
Elle ne circule que dans un sens, grace a des valvules. Il n'y a pas de pompe comme le coeur : ce sont les muscles qui, en se contractant quand tu bouges, la poussent. Rester assis longtemps fait gonfler les jambes, en partie pour cette raison.

LES GANGLIONS
Des centaines de petites stations de filtration, cou, aisselles, aine, ventre. La lymphe y ralentit et les lymphocytes y inspectent tout ce qui passe. Si un microbe est trouve, les lymphocytes se multiplient sur place : le ganglion gonfle et devient douloureux. Un ganglion gonfle n'est pas la maladie, c'est le signe que la bataille a lieu pres de la.

LES AUTRES ORGANES
Rate, a gauche sous les cotes : filtre le sang, detruit les vieux globules rouges, stocke des lymphocytes. On peut vivre sans, mais on se defend moins bien.
Thymus, derriere le sternum : tres actif chez l'enfant, il retrecit a l'age adulte.
Amygdales et appendice : gardes aux entrees, gorge et intestin.

LE TRANSPORT DES GRAISSES
Les graisses digerees sont trop grosses pour entrer directement dans les capillaires sanguins de l'intestin. Elles passent d'abord par les vaisseaux lymphatiques, qui deviennent blancs et laiteux apres un repas gras, puis rejoignent le sang.

MALADIES
Oedeme liquide qui s'accumule, lymphoedeme vaisseaux bloques ou detruits, lymphome cancer des lymphocytes, filariose parasite qui bouche les vaisseaux et fait enormement gonfler un membre.

A RETENIR
Lymphe dans un seul sens, vers le coeur, poussee par les muscles. Ganglion gonfle = bataille en cours.""")
SYSTEMES["Tegumentaire"]=("tegumentaire.jpg","""DEFINITION
Peau, cheveux, poils, ongles et glandes. La peau est le plus gros organe du corps : environ 2 metres carres et 4 a 5 kg. Elle se renouvelle entierement en environ un mois. La poussiere de ta maison, c'est en grande partie de la peau morte.

LES 3 COUCHES
Epiderme, dehors : couche fine, sans vaisseaux sanguins. Les cellules naissent en bas, montent, meurent et tombent en surface. La melanine y donne la couleur de la peau et protege des rayons ultraviolets. Plus il y a de soleil dans un pays, plus la peau est foncee, c'est une protection.
Derme, au milieu : vaisseaux, nerfs, glandes, racines des poils. C'est lui qui donne l'elasticite, grace au collagene. Avec l'age le collagene diminue, la peau se ride.
Hypoderme, en dessous : graisse. Reserve d'energie, protection contre les chocs et isolation contre le froid.

LES FONCTIONS
Protection : barriere contre microbes, produits chimiques, chocs et soleil.
Temperature : quand il fait chaud, les vaisseaux de la peau se dilatent, on rougit, et les glandes sudoripares produisent la sueur. En s'evaporant, elle refroidit. Quand il fait froid, les vaisseaux se ferment pour garder la chaleur, et les poils se dressent, la chair de poule.
Sensation : des recepteurs specialises pour le toucher fin, la pression, la douleur, le chaud et le froid. Le bout des doigts et les levres en sont pleins, le dos en a peu.
Vitamine D : fabriquee dans la peau avec le soleil, necessaire pour absorber le calcium des os.
Elimination : la sueur emporte un peu de sel et de dechets.

LES GLANDES
Sudoripares : sueur, surtout paumes, plantes des pieds, aisselles.
Sebacees : sebum, huile qui graisse peau et cheveux et les empeche de secher. A la puberte elles s'activent sous l'effet des hormones : quand elles se bouchent et s'infectent, c'est l'acne.

CHEVEUX ET ONGLES
Faits de keratine, une proteine tres resistante. La partie visible est morte, c'est pour ca que couper les cheveux ne fait pas mal. L'ongle protege le bout du doigt et aide a saisir les petits objets.

MALADIES
Acne, eczema peau qui demange et s'enflamme, psoriasis renouvellement trop rapide, brulures, vitiligo perte de melanine par plaques, cancer de la peau favorise par le soleil excessif.

A RETENIR
Epiderme dehors, derme milieu, hypoderme graisse. Melanine protege du soleil. Sueur refroidit par evaporation.""")
QUESTIONS=[
("Combien d'os chez l'adulte ?",["206","150","320"],0),("Os le plus long ?",["Tibia","Femur","Humerus"],1),("Os le plus petit ?",["Etrier","Rotule","Carpe"],0),("Combien de vertebres ?",["24","33","40"],1),("Vertebres cervicales ?",["5","7","12"],1),
("Paires de cotes ?",["10","11","12"],2),("Seul os mobile de la tete ?",["Maxillaire","Mandibule","Frontal"],1),("Moelle rouge fabrique ?",["Bile","Cellules du sang","Hormones"],1),("Ligament relie ?",["Muscle-os","Os-os","Nerf-muscle"],1),("Tendon relie ?",["Muscle-os","Os-os","Peau-os"],0),
("Combien de muscles ?",["200","400","Plus de 600"],2),("Muscle plie le coude ?",["Triceps","Biceps","Deltoide"],1),("Muscle tend le coude ?",["Triceps","Biceps","Pectoral"],0),("Muscle respiration ?",["Diaphragme","Fessier","Mollet"],0),("Muscles plus puissants ?",["Abdominaux","Fessiers","Deltoides"],1),
("Muscle cardiaque ?",["Volontaire","Involontaire","Lisse"],1),("Sans oxygene muscle produit ?",["Acide lactique","Bile","Insuline"],0),("Cavites du coeur ?",["2","3","4"],2),("Oreillettes ?",["Envoient","Recoivent","Filtrent"],1),("Plus grosse artere ?",["Carotide","Aorte","Pulmonaire"],1),
("Artere pauvre en oxygene ?",["Aorte","Pulmonaire","Coronaire"],1),("Echanges dans ?",["Arteres","Veines","Capillaires"],2),("Globules rouges transportent ?",["Oxygene","Microbes","Sucre"],0),("Globules blancs ?",["Coaguler","Defendre","Respirer"],1),("Plaquettes ?",["Coaguler","Digerer","Filtrer"],0),
("Tension normale ?",["12/8","20/10","8/4"],0),("Rythme cardiaque repos ?",["30-40","60-100","120-150"],1),("Apres larynx ?",["Bronches","Trachee","Alveoles"],1),("Echange oxygene ?",["Bronches","Alveoles","Trachee"],1),("Lobes poumon droit ?",["2","3","4"],1),
("Lobes poumon gauche ?",["2","3","4"],0),("Cordes vocales ?",["Pharynx","Larynx","Trachee"],1),("Ferme trachee en avalant ?",["Uvule","Epiglotte","Langue"],1),("Respirations par minute ?",["5-8","12-20","30-40"],1),("Proteines digestion commence ?",["Bouche","Estomac","Colon"],1),
("Absorption nutriments ?",["Estomac","Intestin grele","Gros intestin"],1),("Foie fabrique ?",["Insuline","Bile","Salive"],1),("Bile digere ?",["Proteines","Graisses","Sucres"],1),("Longueur intestin grele ?",["1 m","6 a 7 m","15 m"],1),("Gros intestin absorbe ?",["Eau","Proteines","Oxygene"],0),
("Salive digere ?",["Amidon","Graisses","Proteines"],0),("Lobe vision ?",["Frontal","Temporal","Occipital"],2),("Equilibre ?",["Cervelet","Hypothalamus","Moelle"],0),("Centre reflexes ?",["Cerveau","Moelle epiniere","Nerfs"],1),("Unite nerveuse ?",["Neurone","Nephron","Alveole"],0),
("Jonction neurones ?",["Axone","Synapse","Myeline"],1),("Nerfs craniens paires ?",["12","21","31"],0),("Nerfs rachidiens paires ?",["12","21","31"],2),("Unite filtration rein ?",["Neurone","Nephron","Alveole"],1),("Urine par jour ?",["0,5 L","1,5 L","4 L"],1),
("Vessie stocke ?",["100 ml","300 a 500 ml","2 L"],1),("Uretere vers ?",["Exterieur","Vessie","Rein"],1),("Glande chef ?",["Thyroide","Hypophyse","Surrenale"],1),("Insuline ?",["Monte sucre","Baisse sucre","Rien"],1),("Glucagon ?",["Monte sucre","Baisse sucre","Digere"],0),
("Adrenaline par ?",["Thyroide","Surrenales","Pancreas"],1),("Thyroide besoin ?",["Fer","Iode","Calcium"],1),("Fecondation ?",["Uterus","Trompe","Ovaire"],1),("Chromosomes fecondation ?",["23","46","92"],1),("Ovulation jour ?",["1er","14e","28e"],1),
("Dents adulte ?",["28","32","36"],1),("Plus gros organe interne ?",["Coeur","Foie","Rein"],1),("Os cuisse ?",["Femur","Tibia","Perone"],0),("Os bras ?",["Radius","Cubitus","Humerus"],2),("Rotule au ?",["Coude","Genou","Epaule"],1),
("Clavicule relie ?",["Bras-tronc","Jambe-bassin","Tete-cou"],0),("Mollet sert a ?",["Marcher","Respirer","Macher"],0),("Masseter sert a ?",["Macher","Courir","Voir"],0),("Valve gauche ?",["Tricuspide","Mitrale","Aortique"],1),("Pacemaker coeur ?",["Noeud sinusal","Valve","Aorte"],0),
("Arteres du coeur ?",["Carotides","Coronaires","Pulmonaires"],1),("Donneur universel ?",["AB+","O-","A+"],1),("Vie globule rouge ?",["30 jours","120 jours","1 an"],1),("Volume sang ?",["2 L","5 L","10 L"],1),("Trachee mesure ?",["5 cm","10 a 12 cm","25 cm"],1),
("Surface alveoles ?",["7 m2","70 m2","700 m2"],1),("Membrane poumons ?",["Plevre","Pericarde","Meninge"],0),("Estomac produit ?",["Bile","Chyme","Salive"],1),("Appendice au ?",["Colon","Caecum","Rectum"],1),("Vitamine bacteries colon ?",["C","K","A"],1),
("Poids cerveau ?",["700 g","1,4 kg","3 kg"],1),("Membranes cerveau ?",["Plevre","Meninges","Peritoine"],1),("Liquide protege cerveau ?",["Plasma","Cephalo-rachidien","Synovie"],1),("Langage hemisphere ?",["Droit","Gauche","Egal"],1),("Nephrons par rein ?",["10000","100000","1 million"],2),
("Dechet urine ?",["Glucose","Uree","Proteines"],1),("Hormone sommeil ?",["Adrenaline","Melatonine","Insuline"],1),("Hormone croissance ?",["Hypophyse","Thyroide","Pancreas"],0),("Cortisol par ?",["Surrenales","Ovaires","Thyroide"],0),("Testosterone par ?",["Prostate","Testicules","Epididyme"],1),
("Progesterone par ?",["Corps jaune","Trompe","Uterus"],0),("Grossesse duree ?",["7 mois","9 mois","12 mois"],1),("Nidation ?",["Trompe","Uterus","Ovaire"],1),("Placenta ?",["Echanges mere-foetus","Regles","Ovulation"],0),("Cellule oeuf chromosomes ?",["23","46","69"],1),
("Peau organe plus ?",["Petit","Lourd","Fragile"],1),("Sueur par glande ?",["Sebacee","Sudoripare","Salivaire"],1),("Melanine donne ?",["Couleur peau","Force","Vision"],0),("Retine dans ?",["Oreille","Oeil","Nez"],1),("Osselets oreille ?",["2","3","5"],1),
]
QUESTIONS+=[
("Os avant-bras cote pouce ?",["Radius","Cubitus","Tibia"],0),("Os avant-bras cote petit doigt ?",["Radius","Cubitus","Perone"],1),("Os jambe principal ?",["Perone","Tibia","Femur"],1),("Os fin jambe ?",["Tibia","Perone","Rotule"],1),("Os epaule plat ?",["Omoplate","Clavicule","Sternum"],0),
("Os poitrine devant ?",["Cote","Sternum","Vertebre"],1),("Os bassin ?",["Sacrum seul","Os iliaque","Femur"],1),("Os main 27, pied ?",["26","27","30"],0),("Cartilage sert a ?",["Amortir","Fabriquer sang","Digerer"],0),("Synovie sert a ?",["Lubrifier articulation","Nourrir os","Proteger peau"],0),
("Osteoporose touche ?",["Muscles","Os","Nerfs"],1),("Arthrose touche ?",["Cartilage","Foie","Rein"],0),("Scoliose touche ?",["Colonne","Coeur","Poumon"],0),("Muscle epaule ?",["Deltoide","Biceps","Mollet"],0),("Muscle devant cuisse ?",["Ischio","Quadriceps","Fessier"],1),
("Muscle derriere cuisse ?",["Quadriceps","Ischio-jambiers","Adducteur"],1),("Muscle poitrine ?",["Dorsal","Pectoral","Abdominal"],1),("Muscle dos large ?",["Pectoral","Grand dorsal","Deltoide"],1),("Contraction muscle utilise ?",["ATP","Bile","Uree"],0),("Proteines contraction ?",["Actine myosine","Insuline","Keratine"],0),
("Crampes souvent par ?",["Acide lactique","Bile","Sucre"],0),("Tendinite touche ?",["Tendon","Os","Nerf"],0),("Entorse touche ?",["Ligament","Muscle seul","Peau"],0),("Ventricule gauche envoie vers ?",["Poumons","Corps","Oreillette"],1),("Ventricule droit envoie vers ?",["Corps","Poumons","Foie"],1),
("Veine cave revient au ?",["Coeur","Foie","Rein"],0),("Arteres carotides vers ?",["Bras","Cerveau","Jambes"],1),("Systole veut dire ?",["Relachement","Contraction","Repos"],1),("Diastole veut dire ?",["Contraction","Relachement","Arret"],1),("Hemoglobine contient ?",["Fer","Calcium","Iode"],0),
("Plasma contient surtout ?",["Eau","Globules","Os"],0),("Receveur universel ?",["O-","AB+","A-"],1),("Infarctus touche ?",["Coeur","Rein","Foie"],0),("AVC touche ?",["Cerveau","Poumon","Estomac"],0),("Anemie manque de ?",["Globules rouges","Globules blancs","Plaquettes"],0),
("Nez rechauffe ?",["Air","Sang","Nourriture"],0),("Sinus servent a ?",["Alleger crane","Digerer","Filtrer sang"],0),("Bronchioles avant ?",["Trachee","Alveoles","Larynx"],1),("Diaphragme descend a ?",["Expiration","Inspiration","Toux"],1),("CO2 sort par ?",["Alveoles","Peau seule","Rein seul"],0),
("Asthme retrecit ?",["Bronches","Arteres","Intestin"],0),("Pneumonie touche ?",["Poumons","Foie","Coeur"],0),("Tuberculose touche surtout ?",["Poumons","Os","Peau"],0),("Dents servent a ?",["Broier","Absorber","Filtrer"],0),("Langue sert au ?",["Gout","Filtration","Equilibre"],0),
("Oesophage pousse par ?",["Peristaltisme","Gravite seule","Respiration"],0),("Acide estomac ?",["Chlorhydrique","Lactique","Urique"],0),("Pepsine digere ?",["Proteines","Graisses","Amidon"],0),("Villosites dans ?",["Estomac","Intestin grele","Colon"],1),("Vesicule stocke ?",["Bile","Insuline","Urine"],0),
("Foie detoxifie ?",["Sang","Air","Urine"],0),("Pancreas enzymes vers ?",["Estomac","Duodenum","Colon"],1),("Colon autre nom ?",["Gros intestin","Intestin grele","Rectum"],0),("Rectum stocke ?",["Urine","Selles","Bile"],1),("Ulcere touche souvent ?",["Estomac","Poumon","Rein"],0),
("Lobe frontal sert a ?",["Vision","Decision","Audition"],1),("Lobe temporal sert a ?",["Audition memoire","Vision","Toucher seul"],0),("Lobe parietal sert a ?",["Sensations","Vision","Decision"],0),("Hypothalamus regle ?",["Faim soif temperature","Vision","Audition"],0),("Tronc cerebral regle ?",["Respiration coeur","Memoire","Langage"],0),
("Myeline sert a ?",["Accelerer signal","Ralentir","Bloquer"],0),("Axone transmet ?",["Signal nerveux","Sang","Hormone"],0),("Dendrites ?",["Recoivent","Envoient loin","Filtrent"],0),("Dopamine est ?",["Neurotransmetteur","Hormone digestive","Enzyme"],0),("Epilepsie touche ?",["Cerveau","Rein","Foie"],0),
("Parkinson touche ?",["Mouvements","Digestion","Vision seule"],0),("Alzheimer touche ?",["Memoire","Os","Poumons"],0),("Meningite touche ?",["Meninges","Plevre","Pericarde"],0),("Reins situes ?",["Ventre devant","Dos lombaire","Thorax"],1),("Glomerule filtre ?",["Sang","Air","Bile"],0),
("Uretre evacue ?",["Urine","Selles","Bile"],0),("Calcul renal est ?",["Pierre","Tumeur","Bacterie"],0),("Dialyse remplace ?",["Foie","Rein","Coeur"],1),("Erythropoietine stimule ?",["Globules rouges","Globules blancs","Plaquettes"],0),("Renine regle ?",["Tension","Sucre","Temperature"],0),
("TSH stimule ?",["Thyroide","Surrenale","Ovaire"],0),("Prolactine sert a ?",["Lait","Croissance","Sucre"],0),("Ocytocine sert a ?",["Accouchement","Digestion","Vision"],0),("ADH regle ?",["Eau urine","Sucre","Calcium"],0),("Parathormone regle ?",["Calcium","Sucre","Fer"],0),
("Aldosterone regle ?",["Sodium eau","Sucre","Iode"],0),("Diabete type 1 manque ?",["Insuline","Glucagon","Adrenaline"],0),("Goitre touche ?",["Thyroide","Hypophyse","Pancreas"],0),("Spermatozoide nage grace au ?",["Flagelle","Cil","Noyau"],0),("Ovule produit par ?",["Uterus","Ovaire","Trompe"],1),
("Endometre dans ?",["Uterus","Ovaire","Vagin"],0),("Col uterus vers ?",["Vagin","Trompe","Ovaire"],0),("Prostate chez ?",["Femme","Homme","Les deux"],1),("Scrotum contient ?",["Testicules","Ovaires","Vessie"],0),("Cycle menstruel dure ?",["14 jours","28 jours","40 jours"],1),
("Regles sont chute de ?",["Endometre","Ovaire","Trompe"],0),("IST infection ?",["Sexuellement transmissible","Respiratoire","Urinaire"],0),("Cornee dans ?",["Oeil","Oreille","Nez"],0),("Iris donne couleur de ?",["Peau","Oeil","Cheveux"],1),("Tympan dans ?",["Oeil","Oreille","Nez"],1),
("Papilles sur ?",["Langue","Peau","Nez"],0),("Epiderme couche ?",["Externe peau","Interne peau","Muscle"],0),("Derme contient ?",["Vaisseaux nerfs","Os","Cartilage"],0),("Keratine dans ?",["Cheveux ongles","Sang","Os"],0),("Temperature corps normale ?",["35","37","39"],1),
]
DICTIONNAIRE={
"femur":"Os de la cuisse, le plus long et le plus solide du corps.",
"tibia":"Gros os de la jambe, il supporte le poids du corps.",
"humerus":"Os du bras, entre l'epaule et le coude.",
"radius":"Os de l'avant-bras, cote pouce. Il tourne quand tu tournes la main.",
"cubitus":"Os de l'avant-bras, cote petit doigt.",
"rotule":"Petit os devant le genou, il protege l'articulation.",
"vertebre":"Un des 33 os de la colonne vertebrale.",
"crane":"Boite osseuse qui protege le cerveau, 22 os.",
"mandibule":"Os de la machoire inferieure, seul os mobile de la tete.",
"cartilage":"Tissu lisse qui couvre les extremites des os et amortit les chocs.",
"ligament":"Relie un os a un autre os.",
"tendon":"Relie un muscle a un os.",
"biceps":"Muscle devant le bras, il plie le coude.",
"triceps":"Muscle derriere le bras, il tend le coude.",
"diaphragme":"Grand muscle sous les poumons, principal muscle de la respiration.",
"quadriceps":"Muscle devant la cuisse, il tend le genou.",
"fessier":"Muscle de la fesse, le plus puissant du corps.",
"coeur":"Pompe musculaire a 4 cavites qui fait circuler le sang.",
"aorte":"Plus grosse artere, elle part du coeur vers tout le corps.",
"artere":"Vaisseau qui part du coeur.",
"veine":"Vaisseau qui revient vers le coeur.",
"capillaire":"Vaisseau tres fin ou se font les echanges avec les cellules.",
"sang":"Liquide rouge, environ 5 litres, transporte oxygene, nourriture et dechets.",
"hemoglobine":"Proteine des globules rouges qui transporte l'oxygene, elle contient du fer.",
"plaquette":"Petit element du sang qui bouche les blessures, coagulation.",
"alveole":"Minuscule sac dans le poumon ou l'oxygene passe dans le sang.",
"trachee":"Tube qui conduit l'air du larynx vers les bronches.",
"bronche":"Tube qui conduit l'air dans chaque poumon.",
"larynx":"Organe de la voix, il contient les cordes vocales.",
"epiglotte":"Clapet qui ferme la trachee quand on avale.",
"foie":"Plus gros organe interne, bile, detoxification, stockage du sucre.",
"bile":"Liquide fabrique par le foie, il decoupe les graisses.",
"estomac":"Poche musculaire acide qui malaxe la nourriture.",
"pancreas":"Glande qui fabrique les enzymes digestives et l'insuline.",
"insuline":"Hormone qui baisse le sucre du sang.",
"glucagon":"Hormone qui monte le sucre du sang.",
"intestin":"Tube ou les nutriments passent dans le sang, surtout l'intestin grele.",
"villosite":"Petit doigt de la paroi de l'intestin qui absorbe les nutriments.",
"neurone":"Cellule nerveuse qui transmet les messages electriques.",
"synapse":"Jonction entre deux neurones, le message y devient chimique.",
"cerveau":"Centre de decision, environ 1,4 kg et 86 milliards de neurones.",
"cervelet":"Partie du cerveau qui regle l'equilibre et la precision.",
"moelle":"Moelle epiniere : cable nerveux dans la colonne, centre des reflexes.",
"myeline":"Gaine de graisse autour de l'axone, elle accelere le signal nerveux.",
"rein":"Organe qui filtre le sang et fabrique l'urine.",
"nephron":"Unite de filtration du rein, environ 1 million par rein.",
"vessie":"Poche qui stocke l'urine, 300 a 500 ml.",
"uree":"Dechet azote elimine dans l'urine.",
"hormone":"Message chimique transporte par le sang.",
"hypophyse":"Glande chef sous le cerveau, elle commande les autres glandes.",
"thyroide":"Glande du cou qui regle la vitesse du metabolisme, besoin d'iode.",
"adrenaline":"Hormone de l'alerte, coeur qui bat vite, fabriquee par les surrenales.",
"melatonine":"Hormone du sommeil, fabriquee dans le noir.",
"testosterone":"Hormone masculine, muscles, voix, spermatozoides.",
"oestrogene":"Hormone feminine, cycle menstruel et caracteres feminins.",
"ovulation":"Liberation d'un ovule par l'ovaire, vers le 14e jour du cycle.",
"fecondation":"Rencontre du spermatozoide et de l'ovule, dans la trompe.",
"placenta":"Organe des echanges entre la mere et le foetus pendant la grossesse.",
"anticorps":"Proteine fabriquee par les lymphocytes B, elle marque les microbes.",
"lymphocyte":"Globule blanc de la defense precise, types B et T.",
"vaccin":"Microbe affaibli qui entraine la memoire immunitaire.",
"ganglion":"Station de filtration de la lymphe, il gonfle pendant une infection.",
"lymphe":"Liquide clair qui draine les tissus et transporte les lymphocytes.",
"rate":"Organe qui filtre le sang et detruit les vieux globules rouges.",
"epiderme":"Couche externe de la peau.",
"derme":"Couche du milieu de la peau, vaisseaux et nerfs.",
"melanine":"Pigment qui donne la couleur de la peau et protege du soleil.",
"keratine":"Proteine dure des cheveux et des ongles.",
"estomac":"Poche qui melange les aliments avec des sucs acides pour commencer la digestion.",
"intestin":"Long tube ou les nutriments des aliments passent dans le sang.",
"rein":"Organe qui filtre le sang et fabrique l'urine. On en a deux.",
"vessie":"Poche qui garde l'urine avant qu'elle sorte du corps.",
"rate":"Organe qui filtre le sang et aide a lutter contre les infections.",
"pancreas":"Organe qui fabrique l'insuline et des sucs pour digerier.",
"oesophage":"Tube qui conduit les aliments de la bouche vers l'estomac.",
"trachee":"Tube qui conduit l'air de la gorge vers les poumons.",
"larynx":"Partie de la gorge qui contient les cordes vocales, pour parler.",
"humerus":"Os long du bras, entre l'epaule et le coude.",
"radius":"Os de l'avant-bras, du cote du pouce.",
"cubitus":"Os de l'avant-bras, du cote du petit doigt. On l'appelle aussi ulna.",
"rotule":"Petit os rond devant le genou, il protege l'articulation.",
"clavicule":"Os fin en haut de la poitrine, entre l'epaule et le sternum.",
"omoplate":"Os plat derriere l'epaule, en forme de triangle.",
"sternum":"Os plat au milieu de la poitrine, les cotes s'y attachent.",
"perone":"Os fin de la jambe, a cote du tibia. On l'appelle aussi fibula.",
"metatarse":"Ensemble des os du milieu du pied, entre la cheville et les orteils.",
"pectoraux":"Muscles de la poitrine, ils servent a pousser avec les bras.",
"abdominaux":"Muscles du ventre, ils protegent les organes et aident a se pencher.",
"mollet":"Muscle derriere la jambe, il sert a marcher, courir et sauter.",
"trapeze":"Muscle du haut du dos et du cou, il leve les epaules.",
"deltoide":"Muscle rond de l'epaule, il leve le bras sur le cote.",
"dorsaux":"Grands muscles du dos, ils servent a tirer avec les bras.",
"fessiers":"Muscles des fesses, les plus puissants du corps, pour se lever et courir.",
"adducteurs":"Muscles de l'interieur de la cuisse, ils rapprochent les jambes.",
"nerf":"Fil qui transporte les messages entre le cerveau et le corps.",
"artere":"Vaisseau qui transporte le sang du coeur vers le corps.",
"veine":"Vaisseau qui ramene le sang du corps vers le coeur.",
"cartilage":"Tissu souple qui recouvre le bout des os dans les articulations.",
"ligament":"Bande solide qui relie deux os dans une articulation.",
"tendon":"Bande qui relie un muscle a un os.",
"neurone":"Cellule du systeme nerveux qui transmet les messages electriques.",
}
def gauche(texte,taille):
    l=Label(text=texte,font_size=taille,bold=True,halign="left",valign="middle")
    l.bind(size=lambda x,s:setattr(x,"text_size",s));return l
class Demarrage(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        fond=FloatLayout()
        fond.add_widget(Image(source=DOSSIER+"accueil.jpg",allow_stretch=True,keep_ratio=False,size_hint=(1,1),pos_hint={"x":0,"y":0}))
        start=Button(text="",background_color=(0,0,0,0),size_hint=(0.82,0.09),pos_hint={"center_x":0.5,"y":0.035})
        start.bind(on_press=self.entrer);fond.add_widget(start);self.add_widget(fond)
    def entrer(self,*args):
        App.get_running_app().sm.current="accueil"
class Carte(Image):
    def __init__(self,nom,ouvrir,fichier=None,**kw):
        super().__init__(source=DOSSIER+(fichier or "icone_"+nom.lower()+".jpg"),allow_stretch=True,keep_ratio=False,size_hint_y=None,height=210,**kw)
        self.nom=nom;self.ouvrir=ouvrir
    def on_touch_down(self,touch):
        if self.collide_point(*touch.pos):
            self.ouvrir(self.nom);return True
        return super().on_touch_down(touch)
class Accueil(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        boite=BoxLayout(orientation="vertical",padding=15,spacing=10)
        titre=gauche("Anatomie",36);titre.size_hint_y=None;titre.height=55;boite.add_widget(titre)
        msg=gauche("Bonjour,\nPret a explorer le corps humain ?",25)
        msg.size_hint_y=None;msg.height=85;boite.add_widget(msg)
        self.recherche=TextInput(hint_text="Rechercher un organe, os, muscle...",font_size=19,multiline=False,size_hint_y=None,height=60,background_color=(1,1,1,1),foreground_color=(0,0,0,1),hint_text_color=(0.4,0.4,0.4,1),padding=(15,15))
        self.recherche.bind(text=self.filtrer)
        boite.add_widget(self.recherche)
        self.definition=Label(text="",font_size=19,halign="left",valign="middle",size_hint_y=None,height=0)
        self.definition.bind(size=lambda x,s:setattr(x,"text_size",s))
        boite.add_widget(self.definition)
        st=gauche("Systemes du Corps",28);st.size_hint_y=None;st.height=45;boite.add_widget(st)
        scroll=ScrollView();self.grille=GridLayout(cols=3,spacing=12,size_hint_y=None)
        self.grille.bind(minimum_height=self.grille.setter("height"))
        scroll.add_widget(self.grille);boite.add_widget(scroll);self.add_widget(boite)
        self.filtrer()
        import random
        _m,_d=random.choice(list(DICTIONNAIRE.items()))
        self.definition.text="Mot du jour : "+_m.capitalize()+" : "+_d
        self.definition.height=90
    def filtrer(self,*args):
        mot=self.recherche.text.strip().lower()
        mot=mot.replace("œ","oe")
        import unicodedata;mot="".join(c for c in unicodedata.normalize("NFD",mot) if unicodedata.category(c)!="Mn")
        if mot not in DICTIONNAIRE and len(mot)>=3:
            for _k in DICTIONNAIRE:
                if _k.startswith(mot):mot=_k;break
        if mot in DICTIONNAIRE:
            self.definition.text=mot.capitalize()+" : "+DICTIONNAIRE[mot]
            self.definition.height=75
        else:
            self.definition.text="";self.definition.height=0
        self.grille.clear_widgets()
        for nom in SYSTEMES:
            fichier,texte=SYSTEMES[nom]
            if mot=="" or mot in nom.lower() or mot in texte.lower():
                self.grille.add_widget(Carte(nom,self.ouvrir))
        if mot=="" or mot in "quiz":
            self.grille.add_widget(Carte("Quiz",lambda nom:self.lancer_quiz(),fichier="quiz.jpg"))
    def ouvrir(self,nom):
        app=App.get_running_app();app.fiche.afficher(nom);app.sm.current="fiche"
    def lancer_quiz(self,*args):
        self.manager.current="jeux"
class ImageCliquable(Image):
    def on_touch_down(self,touch):
        if self.collide_point(*touch.pos):
            app=App.get_running_app();app.plein_ecran.afficher(self.source);app.sm.current="plein";return True
        return super().on_touch_down(touch)
class Fiche(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        boite=BoxLayout(orientation="vertical",padding=15,spacing=10)
        self.titre=Label(font_size=32,bold=True,size_hint_y=None,height=60)
        self.image=ImageCliquable(size_hint_y=0.32,allow_stretch=True,keep_ratio=True)
        self.texte=Label(font_size=20,valign="top",size_hint_y=None,line_height=1.25)
        self.texte.bind(width=lambda l,w:setattr(l,"text_size",(w,None)))
        self.texte.bind(texture_size=lambda l,s:setattr(l,"height",s[1]))
        scroll=ScrollView();scroll.add_widget(self.texte)
        retour=Button(text="Retour",font_size=20,size_hint_y=None,height=60,background_color=(0.1,0.35,0.75,1))
        retour.bind(on_press=lambda b:setattr(App.get_running_app().sm,"current","accueil"))
        boite.add_widget(self.titre);boite.add_widget(self.image);boite.add_widget(scroll);boite.add_widget(retour);self.add_widget(boite)
    def afficher(self,nom):
        fichier,texte=SYSTEMES[nom];self.titre.text=nom
        self.image.source=DOSSIER+fichier;self.image.reload()
        self.texte.text=texte+"\n\nTouche l'image pour l'agrandir."
class PleinEcran(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        boite=BoxLayout(orientation="vertical")
        self.scatter=Scatter(scale_min=1,scale_max=5,do_rotation=False)
        self.image=Image(allow_stretch=True,keep_ratio=True,size=Window.size)
        self.scatter.add_widget(self.image)
        retour=Button(text="Retour a la fiche",font_size=20,size_hint_y=None,height=60,background_color=(0.1,0.35,0.75,1))
        retour.bind(on_press=lambda b:setattr(App.get_running_app().sm,"current","fiche"))
        boite.add_widget(self.scatter);boite.add_widget(retour);self.add_widget(boite)
    def afficher(self,source):
        self.image.source=source;self.image.reload();self.scatter.scale=1;self.scatter.pos=(0,0)
def lire_meilleur():
    try:
        f=open(DOSSIER+"score.txt","r")
        ligne=f.read().strip();f.close()
        nom,score=ligne.split(";")
        return nom,int(score)
    except:
        return "",0
def sauver_meilleur(nom,score):
    ancien_nom,ancien_score=lire_meilleur()
    if score>ancien_score:
        f=open(DOSSIER+"score.txt","w")
        f.write(nom+";"+str(score));f.close()
        return True
    return False
class Quiz(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        self.nom="";self.numero=0;self.score=0;self.fini=False;self.liste=[]
        self.total=20;self.seuil=10;self.niveau="Facile"
        self.boite=BoxLayout(orientation="vertical",padding=20,spacing=15)
        self.add_widget(self.boite)
    def demarrer(self):
        self.boite.clear_widgets()
        meilleur_nom,meilleur_score=lire_meilleur()
        if meilleur_score>0:
            texte_meilleur="Meilleur score : "+meilleur_nom+" - "+str(meilleur_score)
        else:
            texte_meilleur="Aucun score enregistre"
        titre=Label(text="Quiz Anatomie",font_size=34,bold=True,size_hint_y=None,height=70)
        meilleur=Label(text=texte_meilleur,font_size=20,size_hint_y=None,height=45)
        demande=Label(text="Entre ton nom :",font_size=24,size_hint_y=None,height=50)
        self.saisie=TextInput(hint_text="Ton nom",font_size=24,multiline=False,size_hint_y=None,height=70)
        choix=Label(text="Choisis ton niveau :",font_size=22,size_hint_y=None,height=45)
        facile=Button(text="FACILE - 20 questions",font_size=22,bold=True,size_hint_y=None,height=70,background_color=(0.1,0.6,0.2,1))
        facile.bind(on_press=lambda b:self.commencer("Facile",20,10))
        moyen=Button(text="MOYEN - 35 questions",font_size=22,bold=True,size_hint_y=None,height=70,background_color=(0.85,0.55,0.1,1))
        moyen.bind(on_press=lambda b:self.commencer("Moyen",35,18))
        difficile=Button(text="DIFFICILE - 50 questions",font_size=22,bold=True,size_hint_y=None,height=70,background_color=(0.8,0.15,0.15,1))
        difficile.bind(on_press=lambda b:self.commencer("Difficile",50,25))
        retour=Button(text="Retour a l'accueil",font_size=20,size_hint_y=None,height=60,background_color=(0.09,0.13,0.25,1))
        retour.bind(on_press=lambda b:setattr(App.get_running_app().sm,"current","accueil"))
        self.boite.add_widget(Label(size_hint_y=1))
        self.boite.add_widget(titre);self.boite.add_widget(meilleur);self.boite.add_widget(demande);self.boite.add_widget(self.saisie)
        self.boite.add_widget(choix);self.boite.add_widget(facile);self.boite.add_widget(moyen);self.boite.add_widget(difficile)
        self.boite.add_widget(Label(size_hint_y=1))
        self.boite.add_widget(retour)
    def commencer(self,niveau,total,seuil):
        self.nom=self.saisie.text.strip() or "Champion"
        self.niveau=niveau;self.total=total;self.seuil=seuil
        self.liste=random.sample(QUESTIONS,total)
        self.numero=0;self.score=0;self.fini=False
        self.boite.clear_widgets()
        self.progression=Label(font_size=20,size_hint_y=None,height=45)
        self.question=Label(font_size=28,bold=True,halign="center",valign="middle",size_hint_y=None,height=150)
        self.question.bind(size=lambda x,s:setattr(x,"text_size",s))
        self.boutons=[]
        for i in range(3):
            b=Button(font_size=23,size_hint_y=None,height=75,background_color=(0.09,0.13,0.25,1))
            b.bind(on_press=lambda btn,i=i:self.repondre(i));self.boutons.append(b)
        self.resultat=Label(font_size=22,bold=True,halign="center",size_hint_y=None,height=80)
        self.resultat.bind(size=lambda x,s:setattr(x,"text_size",s))
        self.suivant=Button(text="Question suivante",font_size=21,size_hint_y=None,height=65,background_color=(0.1,0.35,0.75,1),opacity=0,disabled=True)
        self.suivant.bind(on_press=self.avancer)
        retour=Button(text="Retour a l'accueil",font_size=20,size_hint_y=None,height=60,background_color=(0.09,0.13,0.25,1))
        retour.bind(on_press=lambda b:setattr(App.get_running_app().sm,"current","accueil"))
        self.boite.add_widget(self.progression);self.boite.add_widget(self.question)
        for b in self.boutons:self.boite.add_widget(b)
        self.boite.add_widget(self.resultat);self.boite.add_widget(self.suivant);self.boite.add_widget(retour)
        self.afficher()
    def afficher(self):
        q,choix,bonne=self.liste[self.numero]
        self.progression.text=self.nom+" - "+self.niveau+"   Question "+str(self.numero+1)+" / "+str(self.total)+"   Score : "+str(self.score)
        self.question.text=q;self.resultat.text=""
        for i,b in enumerate(self.boutons):
            b.text=choix[i];b.disabled=False;b.background_color=(0.09,0.13,0.25,1)
        self.suivant.opacity=0;self.suivant.disabled=True
    def repondre(self,i):
        q,choix,bonne=self.liste[self.numero]
        for b in self.boutons:b.disabled=True
        self.boutons[bonne].background_color=(0.1,0.6,0.2,1)
        if i==bonne:
            self.score+=1;self.resultat.text="Bonne reponse !"
        else:
            self.boutons[i].background_color=(0.8,0.15,0.15,1)
            self.resultat.text="Mauvaise reponse. C'etait : "+choix[bonne]
        self.progression.text=self.nom+" - "+self.niveau+"   Question "+str(self.numero+1)+" / "+str(self.total)+"   Score : "+str(self.score)
        self.suivant.text="Voir le resultat" if self.numero==self.total-1 else "Question suivante"
        self.suivant.opacity=1;self.suivant.disabled=False
    def avancer(self,*args):
        if self.fini:
            self.demarrer()
        elif self.numero<self.total-1:
            self.numero+=1;self.afficher()
        else:
            self.fini=True
            nouveau=sauver_meilleur(self.nom,self.score)
            if self.score>=self.seuil:
                message="Bravo "+self.nom+", tu as reussi "+str(self.score)+" questions sur "+str(self.total)
            else:
                message="Dommage "+self.nom+", tu as reussi "+str(self.score)+" questions sur "+str(self.total)
            if nouveau:
                message=message+"\nNouveau meilleur score !"
            self.question.text="Quiz termine !"
            self.progression.text="";self.resultat.text=message
            for b in self.boutons:b.text="";b.disabled=True;b.background_color=(0.04,0.07,0.18,1)
            self.suivant.text="Refaire le quiz"
class VraiFaux(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        boite=BoxLayout(orientation="vertical",padding=20,spacing=15)
        titre=Label(text="VRAI OU FAUX ?",font_size=34,bold=True,color=(1,0.85,0.2,1),size_hint_y=None,height=60)
        boite.add_widget(titre)
        self.question=Label(text="",font_size=24,halign="center",valign="middle")
        self.question.bind(size=lambda x,s:setattr(x,"text_size",s))
        boite.add_widget(self.question)
        self.bv=Button(text="VRAI",font_size=30,bold=True,background_normal="",background_color=(0.2,0.75,0.35,1),size_hint_y=None,height=90)
        self.bv.bind(on_press=lambda b:self.repondre(True))
        boite.add_widget(self.bv)
        self.bf=Button(text="FAUX",font_size=30,bold=True,background_normal="",background_color=(0.85,0.2,0.25,1),size_hint_y=None,height=90)
        self.bf.bind(on_press=lambda b:self.repondre(False))
        boite.add_widget(self.bf)
        self.resultat=Label(text="",font_size=24,color=(1,0.85,0.2,1),size_hint_y=None,height=50)
        boite.add_widget(self.resultat)
        retour=Button(text="Retour",font_size=24,background_normal="",background_color=(0.4,0.4,0.4,1),size_hint_y=None,height=70)
        retour.bind(on_press=lambda b:setattr(self.manager,"current","accueil"))
        boite.add_widget(retour)
        self.add_widget(boite)
    def on_enter(self):
        self.score=0;self.numero=0;self.charger()
    def charger(self):
        import random
        if self.numero>=10:
            self.question.text="Termine ! Score : "+str(self.score)+"/10"
            self.bv.disabled=True;self.bf.disabled=True;return
        self.bv.disabled=False;self.bf.disabled=False
        self.resultat.text="Question "+str(self.numero+1)+"/10 - Score : "+str(self.score)
        mots=list(DICTIONNAIRE.keys())
        self.mot=random.choice(mots)
        self.vrai=random.choice([True,False])
        definition=DICTIONNAIRE[self.mot] if self.vrai else DICTIONNAIRE[random.choice(mots)]
        self.question.text=self.mot.capitalize()+" : "+definition
    def repondre(self,choix):
        if choix==self.vrai:
            self.score+=1;self.resultat.text="Bravo !"
        else:
            self.resultat.text="Non ! C'etait "+("VRAI" if self.vrai else "FAUX")
        self.numero+=1
        self.bv.disabled=True;self.bf.disabled=True
        Clock.schedule_once(lambda dt:self.charger(),1.2)
class Jeux(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        boite=BoxLayout(orientation="vertical",padding=25,spacing=20)
        titre=Label(text="JEUX",font_size=40,bold=True,color=(1,0.85,0.2,1),size_hint_y=None,height=80)
        boite.add_widget(titre)
        b1=Button(text="QUIZ CLASSIQUE",font_size=28,bold=True,background_normal="",background_color=(0.15,0.55,0.85,1),size_hint_y=None,height=110)
        b1.bind(on_press=lambda b:self.lancer())
        boite.add_widget(b1)
        b2=Button(text="VRAI OU FAUX",font_size=28,bold=True,background_normal="",background_color=(0.55,0.35,0.85,1),size_hint_y=None,height=110)
        b2.bind(on_press=lambda b:setattr(self.manager,"current","vrai_faux"))
        boite.add_widget(b2)
        b3=Button(text="MEMOIRE",font_size=28,bold=True,background_normal="",background_color=(0.9,0.55,0.15,1),size_hint_y=None,height=110)
        b3.bind(on_press=lambda b:setattr(self.manager,"current","memoire"))
        boite.add_widget(b3)
        b4=Button(text="MOT MELANGE",font_size=28,bold=True,background_normal="",background_color=(0.85,0.25,0.45,1),size_hint_y=None,height=110)
        b4.bind(on_press=lambda b:setattr(self.manager,"current","melange"))
        boite.add_widget(b4)
        espace=Label(text="")
        boite.add_widget(espace)
        retour=Button(text="Retour",font_size=24,background_normal="",background_color=(0.4,0.4,0.4,1),size_hint_y=None,height=70)
        retour.bind(on_press=lambda b:setattr(self.manager,"current","accueil"))
        boite.add_widget(retour)
        self.add_widget(boite)
    def lancer(self):
        app=App.get_running_app();app.quiz.demarrer();self.manager.current="quiz"
class Memoire(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        boite=BoxLayout(orientation="vertical",padding=20,spacing=15)
        titre=Label(text="MEMOIRE",font_size=36,bold=True,color=(1,0.85,0.2,1),size_hint_y=None,height=60)
        boite.add_widget(titre)
        self.resultat=Label(text="",font_size=24,color=(1,0.85,0.2,1),size_hint_y=None,height=45)
        boite.add_widget(self.resultat)
        self.grille=GridLayout(cols=2,spacing=12)
        boite.add_widget(self.grille)
        retour=Button(text="Retour",font_size=24,background_normal="",background_color=(0.4,0.4,0.4,1),size_hint_y=None,height=70)
        retour.bind(on_press=lambda b:setattr(self.manager,"current","jeux"))
        boite.add_widget(retour)
        self.add_widget(boite)
    def on_enter(self):
        import random
        self.grille.clear_widgets()
        self.premiere=None;self.bloque=False;self.paires=0
        self.resultat.text="Paires trouvees : 0/4"
        mots=random.sample(list(DICTIONNAIRE.keys()),4)
        cartes=[]
        for mot in mots:
            cartes.append((mot.capitalize(),mot))
            cartes.append((DICTIONNAIRE[mot][:50],mot))
        random.shuffle(cartes)
        self.boutons=[]
        for texte,paire in cartes:
            b=Button(text="?",font_size=34,bold=True,background_normal="",background_color=(0.2,0.45,0.75,1))
            b.texte=texte;b.paire=paire;b.trouve=False
            b.bind(on_press=self.retourner)
            self.boutons.append(b);self.grille.add_widget(b)
    def retourner(self,b):
        if self.bloque or b.trouve or b is self.premiere:
            return
        b.text=b.texte;b.font_size=17
        if self.premiere is None:
            self.premiere=b;return
        if b.paire==self.premiere.paire:
            b.trouve=True;self.premiere.trouve=True
            b.background_color=(0.2,0.75,0.35,1)
            self.premiere.background_color=(0.2,0.75,0.35,1)
            self.premiere=None;self.paires+=1
            self.resultat.text="Paires trouvees : "+str(self.paires)+"/4"
            if self.paires==4:
                self.resultat.text="Bravo, tu as tout trouve !"
        else:
            self.bloque=True
            Clock.schedule_once(lambda dt:self.cacher(b),1)
    def cacher(self,b):
        b.text="?";b.font_size=34
        self.premiere.text="?";self.premiere.font_size=34
        self.premiere=None;self.bloque=False
class Melange(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        boite=BoxLayout(orientation="vertical",padding=20,spacing=15)
        titre=Label(text="MOT MELANGE",font_size=34,bold=True,color=(1,0.85,0.2,1),size_hint_y=None,height=60)
        boite.add_widget(titre)
        self.definition=Label(text="",font_size=22,halign="center",valign="middle")
        self.definition.bind(size=lambda x,s:setattr(x,"text_size",s))
        boite.add_widget(self.definition)
        self.lettres=Label(text="",font_size=40,bold=True,color=(0.3,0.8,1,1),size_hint_y=None,height=70)
        boite.add_widget(self.lettres)
        self.saisie=TextInput(hint_text="Ecris le mot ici",font_size=26,multiline=False,size_hint_y=None,height=70)
        boite.add_widget(self.saisie)
        valider=Button(text="VALIDER",font_size=28,bold=True,background_normal="",background_color=(0.2,0.75,0.35,1),size_hint_y=None,height=85)
        valider.bind(on_press=lambda b:self.verifier())
        boite.add_widget(valider)
        passer=Button(text="Passer",font_size=22,background_normal="",background_color=(0.85,0.55,0.15,1),size_hint_y=None,height=65)
        passer.bind(on_press=lambda b:self.verifier(passe=True))
        boite.add_widget(passer)
        self.resultat=Label(text="",font_size=24,color=(1,0.85,0.2,1),size_hint_y=None,height=50)
        boite.add_widget(self.resultat)
        retour=Button(text="Retour",font_size=24,background_normal="",background_color=(0.4,0.4,0.4,1),size_hint_y=None,height=70)
        retour.bind(on_press=lambda b:setattr(self.manager,"current","jeux"))
        boite.add_widget(retour)
        self.add_widget(boite)
    def on_enter(self):
        self.score=0;self.numero=0;self.charger()
    def charger(self):
        import random
        if self.numero>=10:
            self.definition.text="Termine ! Score : "+str(self.score)+"/10"
            self.lettres.text="";self.resultat.text="";return
        self.resultat.text="Mot "+str(self.numero+1)+"/10 - Score : "+str(self.score)
        mots=[m for m in DICTIONNAIRE if m.isalpha() and 4<=len(m)<=10]
        self.mot=random.choice(mots)
        lettres=list(self.mot.upper())
        random.shuffle(lettres)
        self.lettres.text=" ".join(lettres)
        self.definition.text=DICTIONNAIRE[self.mot]
        self.saisie.text=""
    def verifier(self,passe=False):
        if self.numero>=10:
            return
        reponse=self.saisie.text.strip().lower()
        if not passe and reponse==self.mot.lower():
            self.score+=1;self.resultat.text="Bravo !"
        else:
            self.resultat.text="C'etait : "+self.mot
        self.numero+=1
        Clock.schedule_once(lambda dt:self.charger(),1.4)
class AnatomieApp(App):
    def build(self):
        self.sm=ScreenManager();self.fiche=Fiche(name="fiche");self.plein_ecran=PleinEcran(name="plein");self.quiz=Quiz(name="quiz")
        self.sm.add_widget(Demarrage(name="demarrage"));self.sm.add_widget(Accueil(name="accueil"))
        self.sm.add_widget(VraiFaux(name="vrai_faux"))
        self.sm.add_widget(Jeux(name="jeux"))
        self.sm.add_widget(Memoire(name="memoire"))
        self.sm.add_widget(Melange(name="melange"))
        self.sm.add_widget(self.fiche);self.sm.add_widget(self.plein_ecran);self.sm.add_widget(self.quiz);return self.sm
AnatomieApp().run()