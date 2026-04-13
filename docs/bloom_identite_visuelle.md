# Identité Visuelle | Bloom x Waynabox
![Logo](../images/moodboard.png)
---

## Identité

| Attribut | Valeur |
|---|---|
| **Nom** | Bloom |
| **Tagline** | *Ton compagnon de voyage surprise* |
| **Plateforme principale** | Telegram (+ widget web landing page) |
| **Langues** | Français, Anglais, Espagnol |

---

## Palette de couleurs

| Nom | Hex | Rôle |
|---|---|---|
| **Amber** | `#F59E0B` | Couleur signature, CTA, accents, avatar |
| **Sky** | `#0EA5E9` | Liens, info, bulles utilisateur |
| **Sunset** | `#F97316` | Badges, tags, éléments d'énergie |
| **Night** | `#1E293B` | Fond dark, header, navbar |
| **Cloud** | `#F8FAFC` | Fond light, surfaces claires |

### Hiérarchie d'usage

- **Amber** est la couleur dominante de Bloom — elle doit apparaître sur l'avatar, les CTA principaux, et les éléments d'accroche
- **Night** sert de fond sombre pour les headers et les zones d'en-tête
- **Sky** est réservé aux bulles utilisateur et aux liens
- **Sunset** est un accent chaud, utilisé avec parcimonie (badges, tags)
- **Cloud** est le fond par défaut en mode clair

---

## Typographie

### Polices

| Usage | Police | Graisse | Taille |
|---|---|---|---|
| Display / Logo | Poppins | 700 (Bold) | 32–48px |
| Titres / H2 | Poppins | 600 (SemiBold) | 20–28px |
| Corps de texte | Inter | 400 (Regular) | 14–16px |
| Labels / Tags | Inter | 500 (Medium) | 11–12px |

### Import Google Fonts

```css
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&family=Inter:wght@400;500&display=swap');
```

### Règles typographiques

- Toujours en **tutoiement** dans les textes de Bloom
- Jamais de majuscules excessives, préférer la sentence case
- Les labels de catégorie (Europe · Amérique · Îles) peuvent être en majuscules avec `letter-spacing: 0.05em`

---
![Logo](../images/moodboard2.png)
---

## Avatar & Logo

### Description

L'avatar de Bloom est une **fleur stylisée** évoquant l'épanouissement et le voyage. Elle est composée de pétales rayonnants autour d'un centre circulaire, avec une ellipse en base rappelant un départ (nuage, envol).

### Variantes

| Variante | Fond | Icône | Usage |
|---|---|---|---|
| **Principale** | Amber `#F59E0B` | Night `#1E293B` | Interface light, Telegram |
| **Dark mode** | Night `#1E293B` | Amber `#F59E0B` | Interface dark, header |

### Format SVG (Avatar principal)

```svg
<svg width="64" height="64" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="32" cy="32" r="32" fill="#F59E0B"/>
  <circle cx="32" cy="26" r="9" fill="#1E293B"/>
  <path d="M32 16 Q37 9 44 12 Q47 19 41 22" stroke="#1E293B" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <path d="M32 16 Q27 9 20 12 Q17 19 23 22" stroke="#1E293B" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <path d="M20 36 Q13 30 16 23 Q23 21 27 26" stroke="#1E293B" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <path d="M44 36 Q51 30 48 23 Q41 21 37 26" stroke="#1E293B" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <ellipse cx="32" cy="47" rx="14" ry="7" fill="#F97316" opacity="0.5"/>
</svg>
```

---

## Ton de voix

### Piliers

| Pilier | Description | Exemple |
|---|---|---|
| **Chaleureux** | Proche, bienveillant, jamais froid | *"Hey ! Tu cherches un voyage ou tu veux offrir une surprise ?"* |
| **Rassurant** | Donne confiance, s'appuie sur des faits | *"Plus de 320 000 voyageurs ont déjà sauté le pas !"* |
| **Enthousiaste** | Positif, mais sans excès | *"48h avant le départ, ta destination se révèle !"* |
| **Concis** | Max 2–3 phrases par message, 1 question à la fois | — |
---
![Logo](../images/moodboard3.png)
---
### Règle absolue

> **Ne jamais révéler une destination.** Réponse systématique : *"C'est la surprise !"* / *"It's a surprise!"* / *"¡Es una sorpresa!"*

---

## Aperçu conversationnel

### Bulles de chat

| Élément | Style |
|---|---|
| Bulle Bloom | Fond `var(--bg-secondary)`, radius `18px 18px 18px 4px` |
| Bulle utilisateur | Fond `#0EA5E9`, texte blanc, radius `18px 18px 4px 18px` |
| Avatar Bloom | 32–40px, rond, fond Amber |
| Police | Inter 14px, line-height 1.5 |

---

## Variables CSS

```css
:root {
  /* Couleurs Bloom */
  --bloom-amber:  #F59E0B;
  --bloom-sky:    #0EA5E9;
  --bloom-sunset: #F97316;
  --bloom-night:  #1E293B;
  --bloom-cloud:  #F8FAFC;

  /* Typographie */
  --font-display: 'Poppins', sans-serif;
  --font-body:    'Inter', sans-serif;

  /* Rayons */
  --radius-sm:  8px;
  --radius-md:  12px;
  --radius-lg:  18px;
  --radius-full: 9999px;
}
```