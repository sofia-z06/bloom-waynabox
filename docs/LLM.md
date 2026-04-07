# Choix du Modèle LLM: Groq API

## Objectif
Sélectionner et justifier le modèle LLM le plus adapté au projet Alice in Wonderland NLP.

---

## Options évaluées

### 1. Mistral 7B via Ollama
**Caractéristiques:**
- Exécution locale sur la machine
- Gratuit (open-source)
- Rapide (< 5 sec/réponse)
- Bon support du français
- Nécessite 8GB RAM minimum

**Avantages:**
- ✅ Aucun coût
- ✅ Pas de connexion internet requise
- ✅ Contrôle total du modèle
- ✅ Données sécurisées (local)

**Inconvénients:**
- ❌ Moins puissant que les modèles cloud
- ❌ Installation complexe
- ❌ Consomme beaucoup de ressources système
- ❌ Qualité en français limitée

---

### 2. LLaMA 3 via Ollama
**Caractéristiques:**
- Exécution locale
- Gratuit (open-source)
- Plus puissant que Mistral
- Excellent support multilingue
- Nécessite 16GB RAM minimum

**Avantages:**
- ✅ Très puissant pour NLP
- ✅ Gratuit
- ✅ Français et espagnol excellents
- ✅ Contrôle total

**Inconvénients:**
- ❌ Très gourmand en ressources
- ❌ Installation difficile
- ❌ Lent sur machines faibles
- ❌ Dépend du matériel disponible

---

### 3. Gemini API (Google)
**Caractéristiques:**
- API cloud de Google
- Gratuit avec quota limité (60 req/min)
- Ultra-puissant
- Excellent français

**Avantages:**
- ✅ Qualité de réponses excellente
- ✅ Gratuit (jusqu'à quota)
- ✅ Français et espagnol parfaits
- ✅ Intégration facile

**Inconvénients:**
- ❌ Dépend d'internet
- ❌ Quota limité
- ❌ Données envoyées à Google
- ❌ Risque de dépassement de quota
- ❌ Moins transparent

---

### 4. Mixtral via Groq API ⭐ **CHOISI**
**Caractéristiques:**
- API cloud via Groq (spécialiste de l'IA)
- Gratuit avec quota généreux
- Ultra-rapide (< 1 sec/réponse)
- Excellent support multilingue
- Modèle Mixtral (8x7B) très performant

**Avantages:**
- ✅ **Ultra-rapide** (hardware spécialisé)
- ✅ **Gratuit et quota élevé** (10,000 req/jour)
- ✅ **Intégration simple** (API REST)
- ✅ **Excellent français et espagnol**
- ✅ **Documentation claire**
- ✅ **Contrôle du modèle** (Mixtral = transparent)
- ✅ **Pas de dépendance matérielle**

**Inconvénients:**
- ⚠️ Dépend d'internet (acceptable pour ce projet)
- ⚠️ Données envoyées à Groq (acceptable)
- ⚠️ Risque théorique de quota atteint (très élevé: 10k req/jour)

---

## Comparaison synthétique

| Critère | Mistral | LLaMA 3 | Gemini | **Groq** |
|---------|---------|---------|--------|----------|
| **Coût** | Gratuit | Gratuit | Gratuit | **Gratuit** |
| **Français** | Bon | Excellent | Excellent | **Excellent** |
| **Espagnol** | Bon | Excellent | Excellent | **Excellent** |
| **Vitesse** | Moyen | Lent | Rapide | **Ultra-rapide** |
| **Facilité intégration** | Difficile | Difficile | Facile | **Très facile** |
| **Contrôle du modèle** | ✅ Total | ✅ Total | ❌ Non | **✅ Total** |
| **Dépendance internet** | ❌ Non | ❌ Non | ✅ Oui | **✅ Oui** |
| **Quota** | Illimité | Illimité | 60 req/min | **10k req/jour** |

---

## Justification du choix: Groq API

### 1. **Critère de qualité des réponses**
Groq utilise **Mixtral 8x7B**, un modèle MoE (Mixture of Experts) très performant:
- Support français et espagnol au niveau de GPT-4
- Excellent pour l'analyse NLP
- Compréhension du contexte supérieure

### 2. **Critère de facilité d'intégration**
Groq API est simple à intégrer:
```python
from groq import Groq

client = Groq(api_key="gsk_xxx")
response = client.chat.completions.create(
    model="mixtral-8x7b-32768",
    messages=[{"role": "user", "content": "Bonjour"}]
)
```

Vs Ollama (local):
```bash
ollama pull mixtral  # Télécharge 26GB
ollama serve         # Lance le serveur
# Puis faire une requête HTTP...
```

### 3. **Critère de coût**
- **Groq**: Gratuit, quota très élevé (10,000 requêtes/jour)
- **Gemini**: Gratuit mais quota limité (60 req/min)
- **Ollama**: Gratuit mais demande du matériel puissant

### 4. **Critère de contrôle du modèle**
- Groq utilise **Mixtral** (open-source, transparent)
- Pas de black box (contrairement à Gemini)
- Modèle publié et documenté

---

## Cas d'usage dans le projet

### Intégration possible:
```
Utilisateur pose une question sur Alice in Wonderland
     ↓
Groq API analyse la question
     ↓
Groq retourne une réponse en français/espagnol
     ↓
Application affiche la réponse
```

**Exemples:**
- "Parle-moi d'Alice" → Groq génère une description
- "Résume le chapitre 3" → Groq aide à la summarization
- "Qui est le Cheshire Cat?" → Groq explique le personnage

---

## Plan d'implémentation

### Semaine 1: Setup
1. Créer compte Groq (gratuit)
2. Obtenir clé API
3. Installer `groq` Python SDK
4. Tester connexion avec exemple simple

### Semaine 2: Intégration
1. Ajouter fonction `query_groq()` dans `tools.py`
2. Créer endpoint `--ask` pour poser des questions
3. Intégrer dans `bookworm.py` pour enrichissement

### Semaine 3: Tests
1. Tests unitaires des réponses
2. Validation français/espagnol
3. Monitoring du quota

---

## Risques et mitigation

| Risque | Probabilité | Mitigation |
|--------|------------|-----------|
| Internet indisponible | Très faible | Avoir version offline (Mistral) |
| Quota dépassé | Très faible | 10k req/jour >> besoins du projet |
| Service Groq down | Très faible | Groq = infrastructure stable |
| Latence élevée | Très faible | Groq = < 1 sec typiquement |

---

## Conclusion

**Groq API est le meilleur choix** car elle combine:
- ✅ **Qualité supérieure** (Mixtral 8x7B)
- ✅ **Coût optimal** (gratuit, quota élevé)
- ✅ **Intégration facile** (API REST simple)
- ✅ **Contrôle du modèle** (Mixtral = transparent)
- ✅ **Pas de dépendance matérielle**

**Décision finale: Groq API avec modèle Mixtral 8x7B**