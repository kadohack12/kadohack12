<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:000000,55:003b1f,100:00ff9c&height=120&section=header&animation=fadeIn" alt="Bandeau animé KadoHack" />

```text
    __ __ ___    ____  ____  __  _____   ________ ________
   / //_//   |  / __ \/ __ \/ / / /   | / ____/ //_<  /__ \
  / ,<  / /| | / / / / / / / /_/ / /| |/ /   / ,<  / /__/ /
 / /| |/ ___ |/ /_/ / /_/ / __  / ___ / /___/ /| |/ // __/
/_/ |_/_/  |_/_____/\____/_/ /_/_/  |_\____/_/ |_/_//____/
```

<a href="https://kadohack12.pages.dev">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3000&pause=1100&color=00FF9C&background=00000000&center=true&vCenter=true&width=780&height=50&lines=Purple+Team+%C2%B7+Reverse+%C2%B7+Forensics;Local+AI+%E2%80%94+rien+ne+quitte+la+machine;Des+writeups+qui+expliquent+le+raisonnement;while+True%3A+evolve_in_silence()" alt="Bandeau défilant : Purple Team, Reverse, Forensics, IA locale, writeups" />
</a>

<br/>

[![Portfolio](https://img.shields.io/badge/Portfolio-kadohack12.pages.dev-00ff9c?style=for-the-badge&logo=cloudflare&logoColor=black&labelColor=000000)](https://kadohack12.pages.dev)
[![Blog](https://img.shields.io/badge/Blog-KadoHackLabs-ff5722?style=for-the-badge&logo=blogger&logoColor=white&labelColor=000000)](https://kadohacklabs.blogspot.com)
[![Writeups](https://img.shields.io/badge/Writeups-CTF%20en%20fran%C3%A7ais-00ff9c?style=for-the-badge&logo=markdown&logoColor=black&labelColor=000000)](https://kadohack12.github.io/everything-for-hacking/)
[![Email](https://img.shields.io/badge/Email-tresorsorkad%40gmail.com-d98d4c?style=for-the-badge&logo=gmail&logoColor=white&labelColor=000000)](mailto:tresorsorkad@gmail.com)

</div>

> **FR** — Writeups CTF et cours de cybersécurité en français, outillage offensif et défensif, IA locale : rien ne quitte la machine.
> **EN** — French CTF writeups and courses, offensive and defensive tooling, local-first AI: nothing leaves the machine. *[Summary in English ↓](#english)*

---

## `./whoami`

<!-- CONSOLE:START -->
```console
kadohack12@porto-novo:~$ whoami
kadohack12 — cybersécurité · IA locale · automatisation

kadohack12@porto-novo:~$ cat /etc/principles
[+] Souveraineté      -> les outils tournent en local, zéro télémétrie
[+] Human-in-the-loop -> aucune action sensible sans validation explicite
[!] Sécurité          -> une illusion. Vérifie tout. Ne crois rien.

kadohack12@porto-novo:~$ ls ~/focus
purple-team/  reverse/  forensics/  local-llm/  automatisation/

kadohack12@porto-novo:~$ ./stats --summary
writeups publiés ....... 619
contributeurs .......... 13
cours .................. 5 modules · 36 fiches
plateformes ............ CyLab/picoCTF 521 · autres CTF 83 · Hackropole 12 · TryHackMe 3
dépôts publics ......... 25

kadohack12@porto-novo:~$ _
```
<!-- CONSOLE:END -->

## `./chiffres` · En chiffres

<!-- STATS:START -->
| Writeups publiés | Contributeurs | Cours | Dépôts publics |
| :---: | :---: | :---: | :---: |
| **619** | **13** | **5 modules**<br/>**36 fiches** | **25** |

<sub>Dernière vérification : 2026-12-01 · régénéré chaque lundi par [`scripts/refresh_stats.py`](scripts/refresh_stats.py).</sub>
<!-- STATS:END -->

---

## `./start_here` · Commencer ici

Trois portes d'entrée, selon ce que tu cherches :

| Porte d'entrée | Quoi | Pourquoi commencer là |
| --- | --- | --- |
| **[everything-for-hacking](https://kadohack12.github.io/everything-for-hacking/)** | Writeups CTF et 5 cours de cybersécurité, en français | Recherche intégrée, tout en Markdown, lisible sans compte |
| **[guide-wireshark](https://github.com/kadohack12/guide-wireshark)** | Guide réseau et analyse de trames, du modèle OSI aux labs | Le point d'entrée pour débuter en réseau |
| **[binscope](https://github.com/kadohack12/binscope)** | Triage de binaires ELF et PE | Une commande, un rapport : statique + dynamique |

## `./projets` · Projets phares

| Projet | Ce que ça fait | Stack |
| --- | --- | --- |
| **[everything-for-hacking](https://github.com/kadohack12/everything-for-hacking)** | Writeups CTF (TryHackMe, Hackropole/FCSC, KoTH, VulnHub, PortSwigger, picoCTF) et cours de cybersécurité. Index auto, CI vérifiée, site statique, contributions ouvertes. | `Markdown` `Python` |
| **[aisec](https://github.com/kadohack12/aisec)** | Transforme une intention en langage naturel en commandes de sécurité sûres et encadrées. Routage par expert, local-first, jamais de shell brut. | `Python` |
| **[AdversarySim-AI](https://github.com/kadohack12/AdversarySim-AI)** | Assistant IA pour le purple teaming et l'émulation d'adversaire (Sliver C2 + LLM local via Ollama). Zéro télémétrie. | `Python` |
| **[dogbolt-mcp](https://github.com/kadohack12/dogbolt-mcp)** | Serveur MCP qui expose la flotte de décompilateurs dogbolt.org (Ghidra, Hex-Rays, Binary Ninja, angr…) aux clients LLM. | `Python` `MCP` |
| **[binscope](https://github.com/kadohack12/binscope)** | Triage rapide d'ELF et de PE : analyse statique, stimulation multi-passes `strace`/`ltrace`, émulation Speakeasy. Sortie JSON ou Markdown. | `Python` |
| **[Lockstate](https://github.com/kadohack12/Lockstate)** | Audit de sécurité local et hors-ligne : un seul binaire Go, zéro dépendance. Aucune donnée ne sort de la machine. | `Go` |

## `./labs` · Outils & laboratoires

| Projet | Ce que ça fait | Stack |
| --- | --- | --- |
| **[guide-wireshark](https://github.com/kadohack12/guide-wireshark)** | Guide français complet du réseau et de l'analyse de trames, avec labs progressifs. | `Markdown` |
| **[system-hardening-hub](https://github.com/kadohack12/system-hardening-hub)** | Scripts, politiques et configurations de durcissement Windows et Linux : Ansible, PowerShell, Bash, GPO. | `Shell` `Ansible` `PowerShell` |
| **[NeuroChef](https://github.com/kadohack12/NeuroChef)** | Moteur de décodage de flux d'octets : transformations imbriquées, détection de formats binaires, classement ONNX. | `Python` |
| **[CheckSafe](https://check-safe-beryl.vercel.app)** | Détecteur d'arnaques accessible à tous : colle un message, obtiens un verdict clair et les techniques de manipulation utilisées. | `Next.js` |
| **[ai-machine-advisor](https://kadohack12.github.io/ai-machine-advisor/)** | Recommande le meilleur modèle d'IA (Ollama ou API) selon la RAM, la VRAM et le GPU. 100 % côté navigateur. | `JavaScript` |
| **[ParrotOS-Steam-Native](https://github.com/kadohack12/ParrotOS-Steam-Native)** | Steam et ses ~350 dépendances 32 bits sur un hôte Debian/Parrot 64 bits pur, sans `i386`. | `Shell` |
| **[LootZero Engine](https://github.com/kadohack12/lootzero-engine)** | Suivi autonome des jeux payants offerts définitivement, avec diffusion Discord, Telegram et Facebook. | `Python` |
| **[Certificate Personalization](https://github.com/kadohack12/Certificate-personalization)** | Générateur de certificats et attestations : aperçu en direct, registre d'authenticité, export PDF haute résolution. | `React` `Vite` |

---

## `./methode` · Comment c'est écrit

La plupart des writeups s'arrêtent au flag. Ici, l'objectif est de montrer **le raisonnement** :

- **Reproductible** — commandes complètes, versions, sorties réelles, pas de « il suffit de ».
- **Honnête** — les impasses et les échecs sont écrits aussi ; c'est souvent là qu'on apprend.
- **Accessible** — tout en Markdown, lisible sur GitHub comme sur le site, sans compte ni paywall.

Chaque writeup porte un frontmatter (`platform`, `category`, `difficulty`, `author`, `status`) à partir
duquel l'index et le site sont générés. Les contributions sont **attribuées** : chaque writeup est
signé par son auteur, et les imports externes (CyLab Academy / picoCTF) conservent leur auteur
d'origine et leur source.

## `./actuellement` · En ce moment

- **everything-for-hacking** — section Hack The Box ouverte : [méthode complète](https://kadohack12.github.io/everything-for-hacking/writeups/hackthebox/METHODE/) et parcours de 56 machines retirées, en attente des premiers writeups.
- **binscope** — triage PE : émulation Speakeasy, catégorisation exacte des API, strings notables.
- **cours** — module 04 « Reverse Engineering CLI » complet (8 fiches) ; module 03 « OWASP Top 10 » planifié.

## `./arsenal` · Stack

<div align="center">

<a href="https://skillicons.dev">
  <img src="https://skillicons.dev/icons?i=py,ts,js,go,bash,linux,docker,react,nextjs,vite,git,powershell&perline=12&theme=dark" alt="Python, TypeScript, JavaScript, Go, Bash, Linux, Docker, React, Next.js, Vite, Git, PowerShell" />
</a>

<br/><br/>

`nmap` · `Wireshark` / `tshark` · `Burp Suite` · `gdb` · `radare2` · `strace` / `ltrace` · `binwalk` · `Ollama` · `Ansible` · `GitHub Actions`

</div>

## `./stats` · Activité

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=kadohack12&show_icons=true&hide_border=true&bg_color=000000&title_color=00ff9c&icon_color=00ff9c&text_color=c9d1d9&ring_color=00ff9c&count_private=true&rank_icon=github" />
  <img height="170" alt="Statistiques GitHub de kadohack12" src="https://github-readme-stats.vercel.app/api?username=kadohack12&show_icons=true&hide_border=true&bg_color=ffffff&title_color=0b7a4b&icon_color=0b7a4b&text_color=1f2328&ring_color=0b7a4b&count_private=true&rank_icon=github" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=kadohack12&layout=compact&hide_border=true&bg_color=000000&title_color=00ff9c&text_color=c9d1d9&langs_count=6" />
  <img height="170" alt="Langages les plus utilisés par kadohack12" src="https://github-readme-stats.vercel.app/api/top-langs/?username=kadohack12&layout=compact&hide_border=true&bg_color=ffffff&title_color=0b7a4b&text_color=1f2328&langs_count=6" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=kadohack12&theme=dark&hide_border=true&background=000000&ring=00ff9c&fire=00ff9c&currStreakLabel=00ff9c&currStreakNum=ffffff&sideNums=ffffff&sideLabels=c9d1d9&dates=8b949e" />
  <img alt="Série de contributions de kadohack12" src="https://streak-stats.demolab.com?user=kadohack12&theme=default&hide_border=true&background=ffffff&ring=0b7a4b&fire=d98d4c&currStreakLabel=0b7a4b&currStreakNum=1f2328&sideNums=1f2328&sideLabels=57606a&dates=8b949e" />
</picture>

<img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=kadohack12&bg_color=00000000&color=00ff9c&line=00ff9c&point=ffffff&area=true&area_color=00ff9c&hide_border=true&radius=8" alt="Graphe d'activité de kadohack12" />

</div>

## `./blog` · Le blog

Je publie des guides de cybersécurité défensive et d'IA locale en français sur **[KadoHackLabs](https://kadohacklabs.blogspot.com)** : tutoriels pratiques, exercices OWASP, durcissement et une roadmap complète pour débuter.

I publish defensive-security and local-AI guides in French on **[KadoHackLabs](https://kadohacklabs.blogspot.com)**.

---

## English

I build security tooling around three axes: **offensive/defensive security**, **local AI** (nothing
leaves the machine) and **automation**.

- **[everything-for-hacking](https://kadohack12.github.io/everything-for-hacking/)** — French CTF writeups
  and 5 cybersecurity courses. Auto-generated index, CI-checked, static site. Contributions welcome.
- **[binscope](https://github.com/kadohack12/binscope)** — fast ELF/PE triage: static analysis, multi-pass
  `strace`/`ltrace` stimulation, Speakeasy emulation, JSON/Markdown reports.
- **[aisec](https://github.com/kadohack12/aisec)** — turns natural-language intent into safe,
  guard-railed security commands. Expert routing, local-first.
- **[AdversarySim-AI](https://github.com/kadohack12/AdversarySim-AI)** — purple-team assistant with
  Sliver C2 and local LLMs (Ollama). Human-in-the-loop, zero telemetry.
- **[dogbolt-mcp](https://github.com/kadohack12/dogbolt-mcp)** — MCP server exposing the dogbolt.org
  decompiler fleet to LLM clients.
- **[Lockstate](https://github.com/kadohack12/Lockstate)** — offline security audit in a single Go binary.

Principles: data sovereignty (no telemetry), human-in-the-loop (no sensitive action without explicit
validation), reproducible and honest writeups.

---

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=16&duration=3500&pause=1500&color=8B949E&background=00000000&center=true&vCenter=true&width=520&height=30&lines=Built+in+silence.+Optimized+without+compromise." alt="Built in silence. Optimized without compromise." />

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:00ff9c,55:003b1f,100:000000&height=140&section=footer&reversal=true&text=la%20s%C3%A9curit%C3%A9%20est%20une%20illusion&fontSize=22&fontColor=000000&fontAlignY=68&animation=twinkling" alt="La sécurité est une illusion" />

</div>

