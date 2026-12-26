<p align="center" dir="ltr">
  <a href="../../README.fa.md">فارسی</a> · <a href="../../README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português&nbsp;(Brasil)</a> · <strong>Français</strong> · <a href="README.de.md">Deutsch</a> · <a href="README.tr.md">Türkçe</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="../../assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>Apprenez ce qui vous intéresse avec votre propre agent IA</strong></p>

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="../../assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="../../assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="../../assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="../../assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="../../assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="../../assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

**[Télécharger le kit de démarrage](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.7.1/academy-starter.zip)** · [▶ Vidéo en anglais · 58 s](https://matinsenpai.github.io/senpai-academy/?v=0.7.1#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.7.1#film)

Décompressez le fichier ZIP. Les fichiers Markdown et votre agent suffisent pour commencer. Python est facultatif.

Ouvrez le dossier du projet dans un assistant capable de lire des fichiers Markdown. Demandez-lui de lire [AGENTS.md](../../AGENTS.md) et précisez votre objectif. Vous pouvez choisir séparément la langue des explications, des sources et des notes. Pour voir toutes les options, demandez le menu ou saisissez `/academy`.

Vous utilisez une simple messagerie IA ? Collez les consignes de [CHAT.md](../../adapters/CHAT.md) et décrivez votre objectif sans demander à l’agent d’ouvrir un fichier.

<details>
<summary>Cloner les exemples et les outils facultatifs sans tout l’historique</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

</details>

## Essayez un exercice

Pour débuter, demandez « Montre-moi un exemple simple, puis laisse-moi essayer une étape. » Pour passer directement à la pratique, utilisez ce message.

```text
Lis AGENTS.md. Je veux apprendre à exprimer un désaccord en réunion. Joue le rôle d’un collègue qui propose un délai irréaliste et attends ma réponse. Ne sauvegarde rien.
```

Vous pouvez poser une question ou commencer directement par un exercice. En cas de difficulté, demandez « Donne-moi un seul indice et laisse-moi réessayer. »

Vous pouvez aussi corriger une boucle Python, interpréter un graphique en physique ou répéter un entretien en anglais.

## Préparez un parcours

Le mentor vous aide à préciser votre but et vous soumet une courte proposition. Une fois celle-ci approuvée, vous pouvez accepter ou passer l’évaluation de départ. Le mentor vous présente ensuite le parcours complet et détaille le premier chapitre.

## Reprenez votre travail

Vous pouvez rester dans la conversation. Pour conserver vos progrès, autorisez l’enregistrement dans un dossier privé hors du projet ou un sous-dossier de votre [coffre Obsidian](../../OBSIDIAN.md). Demandez au mentor de noter votre tentative et les indices reçus. Au retour, précisez le nom du cours. Sans fichiers, demandez un résumé à copier dans la prochaine conversation. Les révisions après la fin du cours sont facultatives.

Après un indice, essayez un autre exercice sans aide. Vous pouvez terminer le parcours sans passer le défi final. Pour valider la maîtrise du sujet, il faut le réussir.

<p align="center"><a href="#start">Commencer</a> · <a href="#uses">Usages</a> · <a href="#lesson">Leçon</a> · <a href="#course">Parcours</a> · <a href="#notebook">Reprendre</a> · <a href="#faq">FAQ</a></p>

<a id="start"></a>

## Commencez ici

1. Téléchargez et décompressez le kit de démarrage, ou utilisez les instructions de chat.
2. Ouvrez dans votre agent le dossier qui contient `AGENTS.md`.
3. Décrivez votre objectif et ce que vous voulez savoir faire seul.

Python et Obsidian ne sont pas nécessaires pour commencer. Votre agent doit avoir son propre accès à un modèle.

<a id="uses"></a>

## Que pouvez-vous apprendre ?

| Objectif | Exemple |
| --- | --- |
| Programmation | Apprendre Python ou Rust avec un petit projet et écrire vous-même la première étape. |
| Langues | Pratiquer le français ou l’anglais dans une situation réelle, puis recevoir une correction. |
| École et université | Étudier la physique, les mathématiques ou un résumé de recherche en séparant les preuves des hypothèses. |
| Examens | Résoudre de nouvelles questions proches de l’examen sans voir les réponses. |
| Réseaux et informatique | Suivre une requête HTTP ou un paquet réseau étape par étape. |
| Compétences relationnelles | Répéter un entretien ou une conversation difficile avec un retour concret. |

<a id="course"></a>

## Le fonctionnement d’un parcours long

Pour un objectif sérieux, le mentor affiche d’abord un Blueprint et attend votre approbation. Il demande ensuite **séparément** l’autorisation de créer le dossier de cours Academy, en montrant le chemin, les fichiers et l’option chat uniquement. Après cette autorisation, il demande si vous voulez des notes liées ou un carnet de suivi. Puis il demande si Obsidian est déjà disponible ou si vous souhaitez une proposition d’installation. Aucun fichier de notes et aucun logiciel ne sont créés sans accord explicite. Markdown suffit toujours.

Le projet de programmation reste dans un dossier distinct des données du cours. La création de fichiers, l’exécution et l’installation ont chacune leur propre autorisation. Une question courte ou un exercice ne déclenche pas l’inscription complète à un cours.

<a id="notebook"></a>

## Mettre en pause et reprendre

Choisissez un résumé à copier ou autorisez un dossier privé hors du projet. Sans autorisation, le chat et Markdown restent disponibles. Les tentatives et les indices ne sont enregistrés qu’après votre accord. Ne partagez pas vos fichiers ni votre historique sans le décider.

<a id="faq"></a>

## Questions fréquentes

<details><summary>L’agent se souvient-il automatiquement de moi ?</summary>

Non. Les agents ne se synchronisent pas automatiquement. Le dossier du cours, les notes et Obsidian sont des choix séparés qui demandent votre accord. Vérifiez les fichiers avant de les partager.
</details>

<details><summary>Puis-je utiliser un autre agent ?</summary>

Oui. Choisissez un agent qui peut lire le dossier du projet ou `CHAT.md`. Demandez-lui de lire `AGENTS.md` et de signaler clairement tout accès impossible.
</details>

<details><summary>Le défi final est-il obligatoire ?</summary>

Vous pouvez terminer le parcours sans le faire. Pour confirmer la maîtrise, il faut réussir un défi final indépendant.
</details>

<a id="lesson"></a>

## Une courte leçon

Un prix de 100 augmente de 20 %, puis baisse de 20 % du nouveau prix. Le résultat est-il supérieur à 100, inférieur ou égal à 100 ? Faites une prédiction avant d’ouvrir la réponse.

<details><summary>Vérifier la réponse</summary>

Le nouveau prix est 120. La remise vaut 20 % de 120, soit 24. Le résultat est **96**. Les pourcentages sont identiques, mais le montant de départ a changé.
</details>

## Guide et liens utiles

[Compétences pédagogiques](../../skills/README.md) · [Guide Obsidian](../../OBSIDIAN.md) · [Autorisations et confidentialité](../../docs/PERMISSIONS.md) · [Mises à jour et récupération](../../UPDATES.md) · [Tests](../../tests/acceptance.md)

## Contribuer

MatinSenPai assure la maintenance du projet. Signalez les erreurs et idées dans un Issue. N’envoyez pas de Pull Request.


## Licence

SenPai Academy est un projet indépendant sous [Apache License 2.0](../../LICENSE).

[Signaler un problème ou proposer une amélioration](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) · [AGENTS.md](../../AGENTS.md) · [Privacy](../../PRIVACY.md) · [Apache 2.0](../../LICENSE)
<a id="guide"></a>

## Guide du projet

Consultez le protocole, les permissions et la confidentialité dans les fichiers liés. [Protocol](../../SPEC.md) · [Permissions](../../docs/PERMISSIONS.md) · [Privacy](../../PRIVACY.md) · [Teaching skills](../../skills/README.md)

<a id="contributing"></a>

## Contribuer

MatinSenPai maintient ce projet. Ouvrez une Issue pour les erreurs ou suggestions, pas de Pull Request.

<a id="license"></a>

## Licence

SenPai Academy utilise la licence Apache-2.0. [LICENSE](../../LICENSE)
