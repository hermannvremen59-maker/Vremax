# Série Budget (programmée à partir du 1er décembre 2026, 12h Africa/Abidjan).
# Utilisation : copier ce fichier en <S>/gen/data.py puis lancer build.py et shoot.cjs.
# Fonctionnalités vérifiées dans compta.html : rubrique Budgets (prévisionnel annuel par compte
# ou famille de comptes, réalisé, écart, barre de consommation, graphique Budget vs réalisé),
# « L'essentiel en clair » (alerte à 85 % et à 100 %), Analytique (axe projet / chantier).
# Photos Pexels : fb5 = 5668876, fb3 = 5792860.

DAYS = [
 dict(mod='budget', file='VREMAX_Budget_01', date='2026-12-01T12:00:00',
  L='statement', bg='ink', k='Suivi budgétaire', h='Prévu contre réalisé.|En temps réel.',
  s='Vous fixez votre budget annuel par poste. Le réalisé se met à jour à chaque écriture comptable.',
  chips=['Achats', 'Masse salariale', 'Services extérieurs', 'Ventes', 'Écart', 'Consommation'],
  cap="Votre budget annuel ne doit pas dormir dans un fichier.\n\nDans VREMAX Comptabilité, la rubrique Budgets vous permet de fixer le prévisionnel de l'année par poste : achats, masse salariale, services extérieurs, ventes.\n\nLe réalisé est lu directement dans votre comptabilité et se met à jour à chaque écriture. Vous voyez l'écart et le pourcentage consommé, poste par poste."),
 dict(mod='budget', file='VREMAX_Budget_02', date='2026-12-02T12:00:00',
  L='photo', bg='gold', photo='fb5', ppos='50% 30%', k='ONG, projets, PME', h='Chaque franc|à sa ligne.',
  s='Un budget par compte ou par famille de comptes SYSCOHADA : 60, 62, 66, 70… L\'écart restant ou le dépassement s\'affiche seul.',
  cap="Une ligne de budget = un compte ou une famille de comptes SYSCOHADA.\n\n60 pour les achats, 66 pour le personnel, 62 pour les services extérieurs, 70 pour les ventes : vous choisissez le niveau de détail qui vous convient.\n\nPour chaque ligne, VREMAX affiche le budget annuel, le réalisé et l'écart : ce qui reste, ou le montant du dépassement."),
 dict(mod='budget', file='VREMAX_Budget_03', date='2026-12-03T12:00:00',
  L='compare', bg='paper', k='Pilotage', h='Le budget suit|votre comptabilité.',
  left=['Budget voté puis oublié dans un fichier', 'Réalisé recalculé à la main', 'Dépassement découvert trop tard', 'Plusieurs versions qui circulent', 'Aucune alerte avant la clôture'],
  right=['Budget annuel saisi une fois par poste', 'Réalisé lu dans vos écritures', 'Barre de consommation vert, orange, rouge', 'Une seule source : votre comptabilité', 'Alerte à 85 % sur le tableau de bord'],
  cap="Le problème d'un budget, ce n'est pas de le faire. C'est de le suivre.\n\nAvec VREMAX Comptabilité, le budget annuel est saisi une fois par poste, et le réalisé vient directement de vos écritures. Une barre de consommation passe du vert à l'orange puis au rouge quand le poste approche ou dépasse sa limite.\n\nPlus de recalcul à la main en fin d'année."),
 dict(mod='budget', file='VREMAX_Budget_04', date='2026-12-04T12:00:00',
  L='formula', bg='ink', op='−', k='Écart budgétaire', h='Le calcul se fait|à chaque écriture.',
  s='Le réalisé est lu dans la balance. Les filtres de période recalculent tout sur la période choisie.',
  parts=['Budget annuel', 'Réalisé comptable'], result='Écart restant ou dépassement',
  cap="Budget annuel moins réalisé comptable : l'écart est recalculé à chaque écriture.\n\nVREMAX lit le réalisé dans la balance de votre comptabilité SYSCOHADA. Pour un poste de charges, vous voyez ce qui reste ; pour les ventes, si l'objectif est atteint.\n\nUn graphique « Budget vs réalisé » compare tous vos postes d'un coup d'œil."),
 dict(mod='budget', file='VREMAX_Budget_05', date='2026-12-05T12:00:00',
  L='statement', bg='gold', k='Alertes', h='Prévenu à 85 %.|Pas après coup.',
  s='Sur le tableau de bord, « L\'essentiel en clair » signale un budget bientôt épuisé dès 85 % de consommation, et un budget dépassé.',
  pills=['85 % : bientôt épuisé', '100 % : dépassé', 'Tableau de bord', 'Budget vs réalisé'],
  cap="Un dépassement de budget se gère avant, pas après.\n\nSur le tableau de bord de VREMAX Comptabilité, la zone « L'essentiel en clair » vous prévient en français simple : un budget consommé à 85 % est signalé comme bientôt épuisé, un budget à 100 % comme dépassé, avec le montant réalisé et le montant prévu.\n\nVous décidez à temps."),
 dict(mod='budget', file='VREMAX_Budget_06', date='2026-12-06T12:00:00',
  L='photo', bg='ink', photo='fb3', ppos='35% center', k='Projets et chantiers', h='La marge|de chaque projet.',
  s='À la saisie, indiquez l\'axe analytique : projet, chantier, centre de coût. VREMAX calcule produits, charges et marge par axe.',
  cap="Votre entreprise gère plusieurs projets ou chantiers ? Suivez-les séparément.\n\nÀ la saisie d'une écriture, vous renseignez l'axe analytique : projet, chantier ou centre de coût. La rubrique Analytique de VREMAX Comptabilité calcule ensuite les produits, les charges, la marge et le taux de marge de chaque axe, avec un graphique.\n\nVous savez quel projet rapporte et lequel coûte."),
 dict(mod='budget', file='VREMAX_Budget_07', date='2026-12-07T12:00:00',
  L='steps', bg='paper', k='Comment démarrer', h='Votre suivi budgétaire|en 5 étapes.',
  steps=['Démonstration avec vos propres cas', 'Chargement du plan SYSCOHADA', 'Saisie du budget annuel par poste', 'Saisie courante ou intégration Caisse', 'Suivi sur le tableau de bord et les alertes'],
  cap="Comment démarrer le suivi budgétaire avec VREMAX :\n\n1. Démonstration avec vos propres cas\n2. Chargement du plan SYSCOHADA\n3. Saisie du budget annuel par poste\n4. Saisie courante, ou intégration des ventes de la Caisse\n5. Suivi sur le tableau de bord et les alertes\n\nTarif sur devis, adapté à la taille de votre structure."),
]
