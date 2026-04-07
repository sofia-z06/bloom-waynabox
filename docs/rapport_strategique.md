# Rapport stratégique | Bloom x Waynabox

---

## 1. Concept du chatbot

### Nom et identité
**Nom :** Bloom

**Tagline :** *Ton compagnon de voyage surprise*

**Plateforme :** Discord

**Langues :** Français, Anglais, Espagnol (détection automatique)

### Positionnement
Bloom est un assistant conversationnel intégré à l'écosystème Waynabox. Son rôle est de transformer les visiteurs hésitants en acheteurs convaincus, en guidant chaque utilisateur vers le voyage surprise qui lui correspond, tout en respectant le secret de la destination, cœur du concept Waynabox.

### Personnalité
Bloom est chaleureux, rassurant et enthousiaste. Il ne force jamais l'achat, mais accompagne avec bienveillance. Il pose une question à la fois, utilise le tutoiement, et termine chaque échange par une invitation à agir.

### Points de friction identifiés sur waynabox.com
L'analyse du site révèle plusieurs obstacles au parcours d'achat :

1. **Manque de réassurance** : L'utilisateur ne sait pas exactement ce qu'il va obtenir (hôtel, quartier, activités) et hésite à payer sans garantie.
2. **Complexité des options** : Plusieurs types de voyages (Europe, Amérique, îles, cadeaux) sans guide clair pour choisir.
3. **Absence d'accompagnement** : Le site ne propose pas d'aide contextuelle en temps réel pour répondre aux doutes.
4. **Abandon panier** : Les utilisateurs ajoutent une box puis repartent sans finaliser, faute de réponse à leurs questions.
5. **Parcours cadeau sous-optimisé** : La mécanique de cadeau est peu mise en avant et peu expliquée.

### Cas d'usage principaux (MVP)

| # | Use case | Description | Impact business |
|---|---|---|---|
| UC1 | Guide d'achat | L'utilisateur indique son budget, ses dates et ses préférences → Bloom recommande la bonne offre | Augmentation du taux de conversion |
| UC2 | FAQ intelligente | Réponse instantanée aux questions sur annulation, bagages, hôtels, révélation destination | Réduction du coût support |
| UC3 | Relance abandon panier | Détecte l'hésitation et relance avec arguments de réassurance | Récupération de revenus perdus |
| UC4 | Parcours cadeau | Guide l'acheteur à travers la mécanique de cadeau Waynabox | Augmentation des ventes cadeau |
| UC5 | Upsell expériences | Suggère des upgrades hôtel ou expériences locales après la réservation | Augmentation du panier moyen |

### Validation business
Bloom génère des revenus mesurables sur trois axes :
- **Conversion directe** : chaque visiteur guidé vers une réservation représente un CA de 125€ minimum
- **Réduction des coûts** : chaque question traitée par Bloom économise une interaction avec le support humain
- **Panier moyen** : les suggestions d'upsell augmentent le montant moyen par commande

---

## 2. Stratégie marketing

### 2.1 Cible principale : Persona

**Profil primaire : "L'Aventurier Spontané"**
- Âge : 25–40 ans
- Profil : actif, urbain, adepte des voyages en couple ou entre amis
- Comportement : navigue sur mobile, compare les offres, hésite longtemps avant d'acheter
- Motivation principale : vivre une expérience originale à prix maîtrisé
- Frein principal : peur de l'inconnu, manque de contrôle sur la destination

**Profil secondaire : "L'Acheteur Cadeau"**
- Âge : 25–55 ans
- Profil : cherche un cadeau original pour un proche (anniversaire, Saint-Valentin, Noël)
- Comportement : visite le site une fois, ne connaît pas bien le concept Waynabox
- Motivation principale : offrir une expérience mémorable
- Frein principal : ne comprend pas comment fonctionne la mécanique cadeau

### 2.2 Besoins utilisateurs

**Questions fréquentes identifiées :**
- "Est-ce que je peux choisir ma région de départ ?"
- "Qu'est-ce qui est inclus dans le prix ?"
- "Que se passe-t-il si je veux annuler ?"
- "Comment fonctionne la révélation de la destination ?"
- "L'hôtel est de quelle catégorie ?"
- "Je peux exclure des destinations ?"
- "Comment offrir un voyage à quelqu'un ?"

**Hésitations récurrentes :**
- Peur de tomber sur une destination qui ne leur plaît pas
- Incertitude sur la qualité de l'hébergement
- Manque de confiance pour une première commande
- Incompréhension de la mécanique "surprise"

**Freins à l'achat :**
- Absence de réponse immédiate à leurs questions = abandon
- Trop d'options sans guide = paralysie du choix
- Pas de réassurance visible = méfiance

### 2.3 Objectifs du chatbot

| Objectif | Type | Description |
|---|---|---|
| Conversion | Acquisition | Guider le visiteur jusqu'à l'achat en répondant à ses doutes en temps réel |
| Fidélisation | Rétention | Accompagner le client post-achat et le réengager pour un prochain voyage |
| Automatisation | Automation | Traiter 80% des questions support sans intervention humaine |
| Upsell | Revenue | Proposer des expériences et upgrades pertinents au bon moment |
| Activation cadeau | Communication | Expliquer et promouvoir la mécanique cadeau Waynabox |

### 2.4 Value chain : Comment Bloom crée de la valeur

```
Visiteur arrive sur Waynabox.com
        │
        ▼
[BLOOM] Message d'accueil proactif
"Tu cherches un voyage ou un cadeau ?"
        │
        ├─── Voyage personnel
        │         │
        │         ▼
        │    [BLOOM] Guide d'achat
        │    Budget ? Dates ? Solo/duo ?
        │         │
        │         ▼
        │    Recommandation offre ciblée
        │    + lien direct vers la réservation
        │         │
        │         ▼
        │    [BLOOM] Réassurance
        │    Répond aux dernières questions
        │         │
        │         ▼
        │    Conversion → VENTE (+125€ min)
        │
        ├─── Cadeau
        │         │
        │         ▼
        │    [BLOOM] Explication mécanique cadeau
        │    + recommandation selon budget
        │         │
        │         ▼
        │    Conversion → VENTE CADEAU
        │
        └─── Hésitation / abandon
                  │
                  ▼
             [BLOOM] Relance
             Arguments de réassurance
             + offre adaptée
                  │
                  ▼
             Récupération abandon → VENTE
```

**Valeur créée à chaque étape :**

| Étape | Sans Bloom | Avec Bloom | Gain |
|---|---|---|---|
| Accueil visiteur | Aucune interaction | Message proactif personnalisé | Engagement +30% estimé |
| Questions FAQ | Attente support humain (24–48h) | Réponse instantanée 24h/7j | Satisfaction +, coût - |
| Hésitation | Abandon définitif | Relance et réassurance | Récupération 10–15% abandons |
| Post-achat | Silence | Upsell expériences | Panier moyen +15% estimé |
| Cadeau | Parcours confus | Guidage dédié | Ventes cadeau +20% estimé |

---

## 3. KPIs & ROI

### 3.1 Hypothèses de base

Les estimations suivantes s'appuient sur les données publiques de Waynabox et les benchmarks sectoriels des chatbots e-commerce/tourisme.

| Indicateur de base | Valeur estimée | Source |
|---|---|---|
| Visiteurs mensuels waynabox.com | ~50 000 | SimilarWeb / estimation |
| Taux de conversion actuel (sans chatbot) | ~2% | Benchmark e-commerce voyage |
| Panier moyen actuel | 125€ | Prix affiché Waynabox |
| Taux d'abandon panier | ~70% | Benchmark e-commerce moyen |
| Volume tickets support mensuel | ~500 | Estimation 1% visiteurs |
| Coût moyen d'un ticket support humain | ~8€ | Benchmark SaaS support |

---

### 3.2 KPIs de performance

#### KPIs de conversion
| KPI | Définition | Objectif 6 mois | Objectif 12 mois |
|---|---|---|---|
| Taux d'engagement chatbot | % visiteurs ayant interagi avec Bloom | 15% | 25% |
| Taux de conversion assistée | % conversations Bloom → achat | 8% | 12% |
| Taux de récupération abandon | % paniers abandonnés relancés avec succès | 10% | 15% |
| Uplift conversion global | Hausse du taux de conversion site | +0,5 pt | +1 pt |

#### KPIs de satisfaction
| KPI | Définition | Objectif |
|---|---|---|
| CSAT Bloom | Note satisfaction conversation (1–5) | ≥ 4,2/5 |
| Taux de résolution FAQ | % questions résolues sans transfert humain | ≥ 80% |
| Temps moyen de réponse | Délai entre question et réponse Bloom | < 3 secondes |
| Taux de rebond post-chat | % utilisateurs quittant le site après Bloom | < 30% |

#### KPIs revenue
| KPI | Définition | Objectif 12 mois |
|---|---|---|
| CA généré par Bloom | Ventes directement attribuées à Bloom | +75 000€ |
| Panier moyen upsell | Panier moyen des clients ayant interagi avec Bloom | 145€ (+16%) |
| Économies support | Réduction du coût support humain | -2 400€/an |

---

### 3.3 Calcul du ROI

#### Revenus additionnels estimés (12 mois)

```
Visiteurs mensuels              : 50 000
× Taux d'engagement Bloom       : 25%       = 12 500 conversations/mois
× Taux de conversion assistée   : 12%       = 1 500 ventes assistées/mois
× Panier moyen                  : 125€      = 187 500€ CA assisté/mois

Dont ventes directement nouvelles (uplift +1pt) :
50 000 × 1% × 125€             = 62 500€/mois de CA additionnel

CA additionnel annuel           ≈ 75 000€
```

#### Économies sur le support

```
Tickets évités par Bloom        : 80% × 500 = 400 tickets/mois
× Coût unitaire support         : 8€
= Économie mensuelle            : 3 200€
= Économie annuelle             : 38 400€
```

#### Coûts estimés du projet

| Poste | Coût estimé |
|---|---|
| Développement (projet étudiant) | 0€ |
| Hébergement serveur (VPS basique) | ~10€/mois → 120€/an |
| API LLM (Groq / Mistral gratuit) | 0€ (quota gratuit) |
| Telegram Bot API | 0€ |
| **Total coût annuel** | **~120€** |

#### ROI calculé

```
Gains totaux annuels  = 75 000€ (CA additionnel) + 38 400€ (support) = 113 400€
Coûts annuels         = 120€
ROI                   = (113 400 - 120) / 120 × 100 = 94 400%

ROI simplifié (hors CA, économies support seules) :
(38 400 - 120) / 120 × 100 = 31 900%
```

> **Note de lecture :** Ces projections sont des estimations basées sur des benchmarks sectoriels. Le ROI réel dépendra du taux d'adoption de Bloom par les utilisateurs et de la qualité des réponses générées. Une période de 3 mois est nécessaire pour valider les hypothèses de conversion.

---

### 3.4 Benchmarks sectoriels de référence

| Source | Donnée |
|---|---|
| Tidio (2023) | Les chatbots augmentent le taux de conversion e-commerce de 10 à 15% en moyenne |
| Drift (2023) | 64% des utilisateurs préfèrent un chatbot pour les questions simples vs. attendre un humain |
| IBM (2023) | Les chatbots réduisent les coûts du support client de 30% en moyenne |
| Salesforce (2023) | 69% des consommateurs préfèrent les chatbots pour une réponse rapide |
| Juniper Research | Les chatbots e-commerce économiseront 11 milliards $ en 2023 dans le monde |

## 4. Ethical assessment

## 1. Principaux risques éthiques
Bloom présente un risque faible, mais 4 domaines nécessitent une attention particulière :

1. **Vie privée & données**
2. **Transparence (identifier clairement le bot)**
3. **Biais algorithmiques**
4. **Équité entre utilisateurs**

---

## 2. Vie Privée 
Bloom collecte uniquement les données nécessaires : budget, dates, préférences et langue.

**Garde-fous :**
- Conservation limitée à **30 jours**
- Données **anonymisées** (ID session aléatoire)
- Consentement pour l’email (relance panier)
- Bouton *“Supprimer mes données”*
- Chiffrement en transit et au repos
- Aucune collecte : GPS, réseaux sociaux, données sensibles ou de paiement

---

## 3. Transparence
L’utilisateur doit toujours savoir qu’il parle à un bot.

**Mesures :**
- Message d’accueil explicite : *“Je suis Bloom, chatbot IA”*
- Avatar avec badge **🤖 Bot**
- Communication claire sur les limites
- Transfert humain simple et visible

---

## 4. Biais Algorithmiques
Objectif : garantir des recommandations impartiales.

**Solutions :**
- Au moins **3 recommandations différentes**
- Critères visibles : budget + dates uniquement
- Aucun favoritisme selon marge commerciale
- Audit mensuel des écarts (langue, budget, pays)

---


## 5. Équité
Traitement identique pour tous, sans discrimination.

**Mécanismes :**
- Même logique de recommandation pour tous budgets
- Pas de biais linguistique ou géographique
- Tableau de bord “Équité” pour suivi continu

