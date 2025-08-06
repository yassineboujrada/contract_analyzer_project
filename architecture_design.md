# Conception de l'architecture du système multi-agents pour les demandes légales

## 1. Introduction

Ce document décrit l'architecture proposée pour le système multi-agents IA destiné à l'analyse des demandes légales, tel que présenté dans la démonstration. Le système sera développé en Python et utilisera AgentOps pour le monitoring et la traçabilité. Une interface utilisateur sera implémentée avec Streamlit.

## 2. Objectifs du système

L'objectif principal est d'analyser un contrat (par exemple, un fichier PDF) et d'identifier les problèmes potentiels, en fournissant des informations structurées à une équipe interne. Le système doit être traçable et permettre une compréhension claire des décisions prises par chaque agent.

## 3. Composants du système

Le système sera composé de quatre agents principaux et d'une interface utilisateur:

### 3.1. Agents Spécialisés

Chaque agent spécialisé sera responsable d'une tâche spécifique et fournira des sorties structurées au gestionnaire.

#### 3.1.1. Agent de Structure de Contrat

*   **Rôle:** Analyser la structure du contrat, identifier les sections clés (parties, clauses, annexes, etc.), et extraire les informations fondamentales (noms des parties, dates, objet du contrat, etc.).
*   **Entrée:** Contenu textuel du contrat.
*   **Sortie:** Représentation structurée du contrat (par exemple, JSON ou dictionnaire Python) avec les informations extraites.

#### 3.1.2. Agent de Cadre Légal

*   **Rôle:** Évaluer le contrat par rapport aux cadres légaux pertinents (lois, réglementations, jurisprudence) et identifier les conformités ou non-conformités, les risques juridiques potentiels.
*   **Entrée:** Contenu textuel du contrat et/ou la sortie structurée de l'Agent de Structure de Contrat.
*   **Sortie:** Rapport des risques légaux identifiés, avec des références aux articles de loi ou aux principes juridiques pertinents.

#### 3.1.3. Agent de Négociation

*   **Rôle:** Analyser les clauses du contrat du point de vue de la négociation, identifier les points faibles ou les opportunités d'amélioration pour la partie représentée, et suggérer des contre-propositions ou des ajustements.
*   **Entrée:** Contenu textuel du contrat et/ou les sorties des agents de Structure de Contrat et de Cadre Légal.
*   **Sortie:** Recommandations de négociation, avec des justifications et des propositions de reformulation des clauses.

### 3.2. Agent Gestionnaire (Manager Agent)

*   **Rôle:** Orchestrer l'exécution des agents spécialisés, consolider leurs entrées et sorties de manière traçable, et synthétiser les résultats finaux pour l'utilisateur.
*   **Entrée:** Sorties des trois agents spécialisés.
*   **Sortie:** Rapport consolidé et synthétisé des problèmes identifiés dans le contrat, avec des recommandations claires pour l'équipe interne. Ce rapport doit être traçable, permettant de remonter à la source de chaque information.

### 3.3. Interface Utilisateur (Streamlit)

*   **Rôle:** Fournir une interface conviviale pour l'upload des contrats, l'affichage des résultats et la visualisation de la traçabilité.
*   **Fonctionnalités:**
    *   Upload de fichiers PDF.
    *   Affichage du rapport final.
    *   Visualisation des contributions de chaque agent.

## 4. Flux de travail (Workflow)

1.  **Upload du contrat:** L'utilisateur télécharge un fichier PDF via l'interface Streamlit.
2.  **Extraction du texte:** Le texte est extrait du PDF.
3.  **Orchestration par l'Agent Gestionnaire:**
    *   L'Agent Gestionnaire reçoit le texte du contrat.
    *   Il invoque l'Agent de Structure de Contrat.
    *   Une fois la sortie de l'Agent de Structure de Contrat reçue, il invoque l'Agent de Cadre Légal et l'Agent de Négociation (potentiellement en parallèle ou séquentiellement selon les dépendances).
    *   Il collecte les sorties de tous les agents spécialisés.
    *   Il consolide et synthétise les informations dans un rapport final traçable.
4.  **Affichage des résultats:** Le rapport final est affiché dans l'interface Streamlit.

## 5. Technologies utilisées

*   **Langage de programmation:** Python
*   **Orchestration et monitoring:** AgentOps
*   **Interface utilisateur:** Streamlit
*   **Modèles de langage:** LLM (via une clé API)
*   **Traitement PDF:** `pypdf` ou `pdfminer.six` pour l'extraction de texte.

## 6. Traçabilité avec AgentOps

AgentOps sera utilisé pour:
*   Enregistrer les entrées et sorties de chaque agent.
*   Suivre le flux d'exécution entre les agents.
*   Monitorer les performances et les coûts des appels LLM.
*   Permettre une analyse post-exécution pour comprendre comment les décisions ont été prises.

## 7. Prochaines étapes

1.  Mettre en place l'environnement de développement.
2.  Développer les agents spécialisés.
3.  Implémenter l'agent gestionnaire et l'orchestration.
4.  Développer l'interface Streamlit.
5.  Tester et affiner le système.

