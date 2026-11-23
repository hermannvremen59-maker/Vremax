# Série « Cas d'usage par secteur » (programmée du 8 au 14 décembre 2026, 12h Africa/Abidjan).
# Utilisation : copier ce fichier en <S>/gen/data.py puis lancer build.py et shoot.cjs.
# Fonctionnalités vérifiées dans VREMAX_Caisse.html (23/11/2026) : types d'établissement
# (restaurant, pharmacie, station-service, supermarché, boulangerie, quincaillerie), pompage
# carburant montant <-> litres avec stock en litres, scanner code-barres et fidélité supermarché
# (points gagnés, points utilisés en réduction), Assistant IA spécialisé par métier, ventes à crédit
# et créances. Intégrations Caisse -> Comptabilité et Stock -> Comptabilité : compta.html / stock.html.
# Pas de mode hôtel dans la Caisse : secteur hôtel volontairement non traité.
# Photos Pexels : fr = 3801439, fb = 6097885, fst = 5032848, fsm = 30688912, fq = 19756443.

DAYS = [
 dict(mod='caisse', file='VREMAX_Secteurs_01', date='2026-12-08T12:00:00',
  L='photo', bg='ink', photo='fr', ppos='70% center', k='Restaurants et maquis', h='De la table|à la cuisine.',
  s='Commande par table, envoi en cuisine et au bar, écran cuisine en temps réel, clôture par mode de paiement.',
  cap="Restaurant, maquis, bar : le soir, le chiffre doit tomber juste.\n\nAvec VREMAX Caisse en mode restaurant, le serveur prend la commande à la table : les plats partent en cuisine, les boissons au bar. L'addition ne s'encaisse que lorsque les plats sont prêts.\n\nÀ la fermeture, la clôture détaille les encaissements par mode de paiement et par caissier, espèces comme Mobile Money."),
 dict(mod='caisse', file='VREMAX_Secteurs_02', date='2026-12-09T12:00:00',
  L='compare', bg='paper', k='Pharmacies', h='Chaque lot suivi,|chaque date connue.',
  left=['Péremptions découvertes en rayon', 'Lots notés sur un cahier', 'Prises en charge assurance à part', 'Ruptures constatées trop tard', 'Inventaire refait à la main'],
  right=['Médicaments suivis par lots et dates', 'Lots proches de l\'expiration signalés', 'Prise en charge assurance à l\'encaissement', 'Seuil d\'alerte par médicament', 'Assistant IA spécialisé en officine'],
  cap="En pharmacie, le stock se gère au lot près.\n\nEn mode pharmacie, VREMAX Caisse suit chaque médicament par lots avec leur date d'expiration et signale ceux qui approchent de la péremption. À l'encaissement, la part prise en charge par une assurance s'enregistre avec le paiement.\n\nUn seuil d'alerte par médicament vous prévient avant la rupture."),
 dict(mod='caisse', file='VREMAX_Secteurs_03', date='2026-12-10T12:00:00',
  L='photo', bg='gold', photo='fst', ppos='55% center', k='Stations-service', h='Un montant,|des litres.',
  s='Le client annonce 10 000 F : VREMAX calcule les litres au prix du jour et déduit le carburant du stock, en litres.',
  cap="À la pompe, le client annonce un montant. VREMAX fait le calcul.\n\nEn mode station-service, VREMAX Caisse convertit le montant en litres, ou les litres en montant, au prix du carburant. Le stock de chaque carburant est suivi en litres, et la vente est bloquée si la cuve enregistrée est insuffisante.\n\nLa boutique de la station passe par la même caisse."),
 dict(mod='caisse', file='VREMAX_Secteurs_04', date='2026-12-11T12:00:00',
  L='photo', bg='paper', photo='fsm', ppos='40% center', k='Supermarchés et supérettes', h='Scannez.|Fidélisez.',
  s='Lecture des codes-barres en caisse et programme de fidélité : les clients gagnent des points à chaque achat et les utilisent en réduction.',
  cap="En supermarché, la file d'attente se joue à la caisse.\n\nEn mode supermarché, VREMAX Caisse lit les codes-barres et signale tout de suite un produit inconnu ou en rupture. Le programme de fidélité enregistre vos clients par nom et téléphone : ils gagnent des points à chaque achat et les utilisent en réduction.\n\nVous suivez le nombre de clients fidèles et le chiffre d'affaires qu'ils représentent."),
 dict(mod='caisse', file='VREMAX_Secteurs_05', date='2026-12-12T12:00:00',
  L='photo', bg='ink', photo='fb', ppos='45% center', k='Boulangeries et pâtisseries', h='Moins d\'invendus,|plus de marge.',
  s='L\'Assistant IA de la caisse répond à partir de vos ventes et de votre stock : produits qui partent, marges, alertes.',
  cap="« Comment limiter mes invendus ? » « Quelle est ma marge sur mes produits ? »\n\nDans VREMAX Caisse, l'Assistant IA s'adapte à votre métier. En boulangerie-pâtisserie, il répond à vos questions à partir de vos propres chiffres : ventes du jour et des 7 derniers jours, produits les plus vendus, articles sous le seuil d'alerte, valeur du stock.\n\nIl vous éclaire, vous décidez."),
 dict(mod='caisse', file='VREMAX_Secteurs_06', date='2026-12-13T12:00:00',
  L='photo', bg='gold', photo='fq', ppos='60% center', k='Quincailleries et matériaux', h='Le crédit client,|sous contrôle.',
  s='Vente à crédit enregistrée à l\'encaissement, créances suivies client par client, stock et seuils d\'alerte par article.',
  cap="En quincaillerie, on vend souvent à crédit aux artisans et aux chantiers.\n\nAvec VREMAX Caisse, le crédit est un mode de paiement comme les autres : la vente est enregistrée, le reste dû est suivi dans les créances, client par client.\n\nChaque vente déduit le stock, et un seuil d'alerte par article vous prévient avant la rupture."),
 dict(mod='plateforme', file='VREMAX_Secteurs_07', date='2026-12-14T12:00:00',
  L='statement', bg='paper', k='Groupes et entreprises multi-activités', h='Une seule plateforme.|Des modules qui se parlent.',
  s='Les ventes de la Caisse alimentent la Comptabilité, les réceptions du Stock passent les écritures fournisseurs, le Budget lit le réalisé.',
  chips=['Caisse', 'Stock & Achats', 'Comptabilité', 'Budgets', 'Logistique', 'École', 'Immobilier'],
  cap="Une boutique, un dépôt, une flotte de livraison : pourquoi trois logiciels ?\n\nVREMAX réunit vos activités sur une seule plateforme. Les ventes de la Caisse s'intègrent dans la Comptabilité SYSCOHADA. Les réceptions et les factures du Stock & Achats passent les écritures d'achat, de TVA et de dettes fournisseurs. La rubrique Budgets lit le réalisé dans vos écritures.\n\nVous activez les modules dont vous avez besoin."),
]

HASHTAGS = {
 1: '#VREMAX #VremaxCaisse #Restaurant #Maquis #LogicielDeCaisse #CoteDIvoire #Abidjan',
 2: '#VREMAX #VremaxCaisse #Pharmacie #Officine #GestionDeStock #CoteDIvoire #Abidjan',
 3: '#VREMAX #VremaxCaisse #StationService #Carburant #LogicielDeCaisse #CoteDIvoire #Abidjan',
 4: '#VREMAX #VremaxCaisse #Supermarche #Superette #Fidelite #CoteDIvoire #Abidjan',
 5: '#VREMAX #VremaxCaisse #Boulangerie #Patisserie #AssistantIA #CoteDIvoire #Abidjan',
 6: '#VREMAX #VremaxCaisse #Quincaillerie #Materiaux #CreditClient #CoteDIvoire #Abidjan',
 7: '#VREMAX #VremaxPlateforme #LogicielDeGestion #Comptabilite #SYSCOHADA #CoteDIvoire #Abidjan',
}
