# Série « Fin d'année par secteur » (programmée du 22 au 28 décembre 2026, 12h Africa/Abidjan).
# Utilisation : copier ce fichier en <S>/gen/data.py puis lancer build.py et shoot.cjs.
# Fonctionnalités vérifiées le 07/12/2026 :
# - École : vremax-ecole-avancement.md (portail parents : connexion téléphone + code, enfants du parent
#   seulement, notes et moyenne de classe, absences, devoirs, emploi du temps, annonces, frais,
#   déclaration de paiement Mobile Money traitée par l'école).
# - Immobilier : immobilier.html (encaissement partiel, reçu, quittance à solde, écriture, reversement
#   = encaissé - honoraires - travaux, relevé de gestion ; écran « À faire aujourd'hui » ; automatisations
#   du matin : échéanciers, e-mails de rappel et de relance réglables).
# - Comptabilité : séries précédentes (saisie IA, import Excel/Sage .pnc/.pnm, révision 9 contrôles,
#   brouillard, compte Assistant de saisie, clôture en un clic, affectation du résultat).
# - Stock : inventaire par site/dépôt, écarts calculés, contre-écriture, journal d'audit.
# - Logistique : documents expirant dans 30 jours ou moins / expirés, entretien en date ou en km.
# Photos Pexels (déjà dans fetch/out/pexels) : fe = 5728209, fi = 31015267, fd = 4483943, ft = 6995144.

DAYS = [
 dict(mod='ecole', file='VREMAX_FinAnnee_01', date='2026-12-22T12:00:00',
  L='photo', bg='paper', photo='fe', ppos='50% center', k='Écoles privées', h='Les parents suivent|sur leur téléphone.',
  s='Portail parents : notes, absences, devoirs, emploi du temps, frais et déclaration de paiement Mobile Money.',
  cap="Les vacances passent vite, la rentrée de janvier arrive. Vos parents d'élèves savent-ils où en sont leurs enfants ?\n\nAvec le portail parents de VREMAX École, chaque famille se connecte depuis son téléphone avec son numéro et un code personnel. Elle ne voit que ses propres enfants : notes et moyenne de classe, absences, devoirs, emploi du temps, annonces et frais de scolarité.\n\nLe parent peut déclarer un paiement Mobile Money, que l'école vérifie avant de le valider."),
 dict(mod='immobilier', file='VREMAX_FinAnnee_02', date='2026-12-23T12:00:00',
  L='photo', bg='ink', photo='fi', ppos='50% center', k='Agences et gestionnaires de biens', h='Loyers encaissés.|Propriétaires reversés.',
  s='Paiement partiel accepté, reçu immédiat, quittance dès que l\'échéance est soldée, reversement net d\'honoraires en un clic.',
  cap="Fin de mois, fin d'année : les loyers tombent et les propriétaires attendent leur reversement.\n\nDans VREMAX Immobilier, vous encaissez un loyer, même partiel : le reçu sort tout de suite, la quittance dès que l'échéance est soldée, et l'écriture comptable se passe.\n\nLe reversement se calcule seul : loyers encaissés, moins les honoraires, moins les travaux à la charge du propriétaire. Un clic pour verser, avec le relevé de gestion."),
 dict(mod='comptabilite', file='VREMAX_FinAnnee_03', date='2026-12-24T12:00:00',
  L='compare', bg='paper', k='Cabinets comptables', h='La saison des clôtures|commence.',
  left=['Pièces ressaisies une par une', 'Reprise des dossiers à la main', 'Contrôles faits à la main', 'Un stagiaire qui voit tous les chiffres', 'Écritures définitives trop tôt'],
  right=['Saisie IA en français ou en photo', 'Import Excel et Sage (.pnc, .pnm)', 'Révision assistée : 9 contrôles', 'Compte « Assistant de saisie » limité', 'Brouillard, puis validation numérotée'],
  cap="Cabinets comptables : la saison des clôtures commence.\n\nVREMAX Comptabilité vous fait gagner du temps là où il se perd. L'IA propose les écritures à partir d'une description en français ou d'une photo de facture : vous vérifiez, vous validez. L'existant s'importe depuis Excel ou Sage.\n\nAvant de clôturer, la révision assistée passe 9 contrôles de cohérence et donne un score de fiabilité. En mode brouillard, les écritures restent modifiables jusqu'à leur validation."),
 dict(mod='stock', file='VREMAX_FinAnnee_04', date='2026-12-25T12:00:00',
  L='photo', bg='gold', photo='fd', ppos='55% center', k='Distributeurs et grossistes', h='L\'inventaire|de fin d\'année.',
  s='Saisissez les quantités comptées par site ou par dépôt : VREMAX calcule les écarts et les corrige à la validation.',
  cap="Fin décembre, c'est souvent le moment de l'inventaire.\n\nDans VREMAX Stock & Achats, vous saisissez les quantités comptées, site par site ou dépôt par dépôt. Les écarts sont calculés et corrigés à la validation.\n\nUn mouvement n'est jamais supprimé : une erreur se corrige par contre-écriture, et chaque action est inscrite dans le journal d'audit. Vous démarrez l'année avec un stock auquel vous pouvez vous fier."),
 dict(mod='logistique', file='VREMAX_FinAnnee_05', date='2026-12-26T12:00:00',
  L='photo', bg='paper', photo='ft', ppos='50% center', k='Transporteurs et livreurs', h='Vos papiers,|toujours à jour.',
  s='Assurance, vignette, visite technique : le tableau de bord signale les documents qui expirent dans 30 jours ou moins.',
  cap="Nouvelle année, mêmes questions : l'assurance de ce camion est-elle encore valable ? À quand la prochaine visite technique ?\n\nDans VREMAX Logistique, chaque véhicule a ses documents et leurs dates d'expiration. Le tableau de bord signale ceux qui expirent dans 30 jours ou moins, et ceux qui sont déjà expirés.\n\nMême suivi pour l'entretien : prochaine échéance en date ou en kilomètres, garage et coût."),
 dict(mod='comptabilite', file='VREMAX_FinAnnee_06', date='2026-12-27T12:00:00',
  L='statement', bg='ink', k='Clôture de l\'exercice 2026', h='Fermer 2026.|Ouvrir 2027.',
  s='Comptes de charges et de produits soldés vers le résultat, période verrouillée par le serveur, exercice suivant ouvert.',
  pills=['Révision : 9 contrôles', 'États financiers', 'Clôture en un clic', 'Période verrouillée', 'Affectation du résultat'],
  cap="Le 31 décembre approche. Votre clôture 2026 est-elle prête ?\n\nDans VREMAX Comptabilité, la révision assistée vérifie d'abord vos comptes : 9 contrôles et un score de fiabilité. Les états financiers de synthèse se préparent ensuite, comme document préparatoire à la DSF à valider avec votre conseil.\n\nLa clôture se fait en un clic : comptes de charges et de produits soldés vers le résultat, période verrouillée, exercice suivant ouvert. Puis « Affecter le résultat » le transfère au report à nouveau."),
 dict(mod='immobilier', file='VREMAX_FinAnnee_07', date='2026-12-28T12:00:00',
  L='statement', bg='gold', k='Agences immobilières', h='Un seul écran,|chaque matin.',
  s='« À faire aujourd\'hui » rassemble tout ce qui demande une action. Chaque ligne s\'exécute en un clic.',
  chips=['Relances', 'Rappels', 'Baux à renouveler', 'Révisions de loyer', 'Reversements', 'Dépôts à restituer', 'Travaux'],
  cap="Nouvelle année : des baux à renouveler, des loyers à réviser, et toujours quelques impayés.\n\nDans VREMAX Immobilier, l'écran « À faire aujourd'hui » rassemble tout ce qui demande une action : relances, rappels, baux à renouveler, révisions de loyer, reversements aux propriétaires, dépôts de garantie à restituer, travaux en cours. Chaque ligne s'exécute en un clic.\n\nChaque matin, les automatisations prolongent les échéanciers et envoient les e-mails de rappel et de relance, selon vos réglages."),
]

HASHTAGS = {
 1: '#VREMAX #VremaxEcole #EcolePrivee #PortailParents #Scolarite #CoteDIvoire #Abidjan',
 2: '#VREMAX #VremaxImmobilier #GestionLocative #AgenceImmobiliere #Loyers #CoteDIvoire #Abidjan',
 3: '#VREMAX #VremaxComptabilite #CabinetComptable #SYSCOHADA #Cloture #CoteDIvoire #Abidjan',
 4: '#VREMAX #VremaxStock #Inventaire #GestionDeStock #Distribution #CoteDIvoire #Abidjan',
 5: '#VREMAX #VremaxLogistique #GestionDeFlotte #Transport #Logistique #CoteDIvoire #Abidjan',
 6: '#VREMAX #VremaxComptabilite #ClotureExercice #SYSCOHADA #Comptabilite #CoteDIvoire #Abidjan',
 7: '#VREMAX #VremaxImmobilier #GestionLocative #AgenceImmobiliere #Baux #CoteDIvoire #Abidjan',
}
