# ELIZA | Bloom x Waynabox

[![Website](https://img.shields.io/badge/Website-Live-brightgreen)](https://bloom-waynabox.netlify.app/)

Chatbot intelligent pour Waynabox, une plateforme de voyages surprises. **Bloom** guide les utilisateurs vers leur voyage idéal, répond aux questions et encourage l'achat; tout en préservant le secret de la destination.

---

## Table des matières

- [Description rapide](#-description-rapide)
- [Prérequis](#-prérequis)
- [Installation](#-installation)
- [Lancement du projet](#-lancement-du-projet)
- [Architecture technique](#-architecture-technique)

---

## Description rapide

1. **Bloom** : Chatbot IA multilingue (FR/EN/ES)
2. **Landing page** : Site vitrine accessible ici : [https://bloom-waynabox.netlify.app/](https://bloom-waynabox.netlify.app/)
3. **Chat interface** : Widget de chat web intégré
4. **Rapport stratégique** : Document business complet

**Plateforme principale :** Discord (+ site vitrine Waynabox)

**Cas d'usage MVP :**
- Guide d'achat : recommande la bonne offre selon budget/dates/préférences
- FAQ intelligente : répond aux questions 24h/7j sans support humain
- Relance abandon panier : récupère les utilisateurs hésitants
- Parcours cadeau : explique la mécanique cadeau Waynabox

---

## Prérequis

| Outil | Version | Lien |
|---|---|---|
| **Node.js** | 18+ | [nodejs.org](https://nodejs.org/) |
| **pnpm** | 9+ | `npm install -g pnpm` |
| **Python** | 3.10+ | [python.org](https://www.python.org/) |
| **Git** | Dernière | [git-scm.com](https://git-scm.com/) |

---

## Installation

### Cloner le repository

```bash
git clone https://github.com/EpitechBachelorPromo2028/B-AIA-210-NCE-2-1-eliza-5.git
cd B-AIA-210-NCE-2-1-eliza-5.git
```

### Installer pnpm

```bash
npm install -g pnpm
```

### Frontend - Installation des dépendances

```bash
cd frontend
pnpm install
```

**Dépendances principales :**
- React 18
- TypeScript
- Tailwind CSS (design)
- Vite (bundler rapide)
- PostCSS

### Backend - Installation des dépendances Python

```bash
cd backend
pip install -r requirements.txt
```

### Variables d'environnement

Crée un fichier `.env` :

```bash
touch .env
```

Remplis-le avec tes clés API :

```env
# DISCORD_TOKEN=your_discord_token_here
# GROQ_API_KEY=your_groq_api_key_here
# WEATHER_API_KEY=your_weather_api_key_here
# FASTFOREX_API_KEY=your_fastforex_api_key_here

# Port API
API_PORT=8000

# Landing page URL
LANDING_PAGE_URL=http://localhost:5173
```
---

## Lancement du projet

Le projet nécessite **3 terminaux** simultanés pour tester l'ensemble :

### Terminal 1 : Backend API

```bash
cd backend
uvicorn main:app --reload --port 8000
```

### Terminal 2 : Bot Discord

```bash
cd backend
python3 discord_bot.py
```

### Terminal 3 : Frontend (landing page + widget chat)

```bash
cd frontend
pnpm dev
```
---

## 🏗️ Architecture technique

### Structure du projet

```
eliza/
├── backend/
│   ├── services/
│   │   ├── __init__.py
│   │   ├── conversation_service.py   # Logique dialogue Bloom
│   │   ├── groq_services.py          # Intégration LLM
│   │   ├── language_service.py       # Détection langue FR/EN/ES
│   │   └── config.py
│   ├── prompts/
│   │   └── system_prompt.md          # Système prompt Bloom (trilingue)
│   ├── models.py                     # Modèles de données
│   ├── main.py                       # Serveur API FastAPI
│   ├── discord_bot.py                # Bot Discord
│   ├── requirements.txt
│   └── .env                          # Variables d'env (local, non-commité)
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── components/
│   │   │   │   ├── BloomChat.tsx     # Widget chat Bloom
│   │   │   │   ├── FeatureGrid.tsx   # Grille offres
│   │   │   │   ├── Hero.tsx          # Hero section
│   │   │   │   ├── Navigation.tsx    # Nav header
│   │   │   │   ├── Footer.tsx        # Pied de page
│   │   │   │   └── ui/               # Composants réutilisables
│   │   │   ├── styles/
│   │   │   │   ├── fonts.css         # Poppins / Inter
│   │   │   │   ├── index.css
│   │   │   │   ├── tailwind.css
│   │   │   │   └── theme.css         # Couleurs Waynabox
│   │   │   ├── App.tsx               # Composant root
│   │   │   └── main.tsx
│   │   ├── index.html
│   │   └── vite-env.d.ts
│   ├── package.json
│   ├── pnpm-lock.yaml
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── vite.config.ts
│   └── tsconfig.json
│
├── docs/
│   ├── rapport_strategique.md        # Document business complet
│   ├── guide_utilisateur.md          # Guide non-technique
│   └── README.md                     # Ce fichier
│
└── .gitignore
```
---

### Contributeurs principaux

- Sarra Boukadida
- Sofia Zguiri