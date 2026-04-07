# Use cases & arbre de conversation

---

### 5.1 Use cases priorisés (MVP vs Nice-to-have)

| Priorité | ID  | Use case           | Déclencheur                                           | Valeur business      |
| -------- | --- | ------------------ | ----------------------------------------------------- | -------------------- |
| MVP      | UC1 | Achat voyage       | "Je veux voyager", "Quel voyage choisir ?"            | Conversion directe   |
| MVP      | UC2 | Offrir un voyage   | "Je veux offrir", "Cadeau", "Gift"                    | Vente cadeau         |
| MVP      | UC3 | FAQ                | "C'est quoi ?", "Comment ça marche ?", "Annulation ?" | Réduction support    |
| MVP      | UC4 | Relance hésitation | Silence, "Je sais pas", "Je réfléchis"                | Récupération abandon |
| V2       | UC5 | Upsell             | Post-réservation, "J'ai réservé"                      | Augmentation panier  |
| V2       | UC6 | Client existant    | "J'ai déjà une box", "Ma commande"                    | Fidélisation         |

---

### 5.2 Arbre de conversation

```
┌─────────────────────────────────────┐
│         BLOOM — Message d'accueil   │
│  "Bonjour ! Tu cherches un voyage   │
│   ou tu veux offrir une surprise ?" │
└──────────────┬──────────────────────┘
               │
       ┌───────┴────────┐
       │                │
       ▼                ▼
  [Voyager]        [Offrir]        [Autre / Rien]
       │                │                │
       ▼                ▼                ▼
     UC1              UC2              UC3
```

---

## UC1 | Achat voyage

**Objectif : Conversion**

**Flow :**

1. **Nombre de personnes**

   * Solo / Duo / Groupe

2. **Dates**

   * Dates précises → vérification disponibilité
   * Flexible → recommandations

3. **Destination**

   * Europe → *Sorpresa Europa* (125€/pers)
   * Amérique → *Sorpresa América*
   * Île → *Isla Sorpresa*

4. **Closing**

   * Proposition d’offre + lien
   * Redirections possibles :

     * Questions → UC3 (FAQ)
     * Hésitation → UC4
     * OK → CTA réservation ✅

---

## UC2 | Offrir un voyage

**Objectif : Vente cadeau**

**Flow :**

1. **Occasion**

   * Anniversaire / Saint-Valentin / Noël / Autre

2. **Nombre de personnes**

3. **Budget**

   * < 150€ → Europe solo
   * 150–300€ → Europe duo
   * > 300€ → Amérique / Île

4. **Argument clé**

   * Pas de date d’expiration
   * Flexibilité totale

5. **Closing**

   * Explication (optionnelle)
   * CTA achat cadeau ✅

---

## UC3 | FAQ

**Objectif : Réduction du support**

**Questions types :**

* **Destination révélée ?**
  → 48h avant le départ

* **Annulation ?**
  → Modification possible, sinon support : [hola@waynabox.com](mailto:hola@waynabox.com)

* **Hôtel ?**
  → Bien noté + bonne localisation

* **Exclusion destinations ?**
  → Jusqu’à 3

* **Vol inclus ?**
  → Oui (A/R + hôtel)

* **Bagages ?**
  → Cabine inclus, soute en option

**Fallback :**
→ Redirection vers support humain

---

## UC4 | Relance hésitation

**Objectif : Récupération des abandons**

**Déclencheurs :**

* Messages d’hésitation
* Silence > 2 min
* Retour après abandon

**Réponses selon freins :**

* **Prix**
  → Argument comparatif + valeur surprise

* **Confiance**
  → Preuve sociale (320k+ clients)

* **Contrôle**
  → Personnalisation possible

* **Timing**
  → Pas d’expiration

---

## UC5 | Upsell (V2)

**Objectif : Augmenter le panier**

**Déclencheur :**

* Post-réservation

**Proposition :**

* Expériences locales :

  * Visites
  * Restaurants
  * Activités

**Sorties :**

* Intéressé → redirection
* Pas intéressé → sortie douce

---

## UC6 | Client existant (V2)

**Objectif : Fidélisation**

**Déclencheur :**

* Mention commande ou box

**Réponse :**

* Info sur timing (48h avant)
* Redirection support

**Limite MVP :**

* Pas d’accès aux données

**V2 :**

* Intégration API Waynabox

---

### 5.3 Règles transversales du chatbot

| Règle                | Comportement                     |
| -------------------- | -------------------------------- |
| Surprise obligatoire | Ne jamais révéler la destination |
| Simplicité           | 1 question max par message       |
| Conversion           | Toujours proposer un CTA         |
| Support humain       | Redirection si limite            |
| Langue automatique   | FR / EN / ES                     |
| Hors-scope           | Refus poli + redirection         |