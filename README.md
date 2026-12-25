<a id="top"></a>

# Awesome Claude Skills

**English** · [Türkçe](README.tr.md)

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Skills](https://img.shields.io/badge/skills-41-d97757) [![Stars](https://img.shields.io/github/stars/sedatonat/awesome-claude-skills?style=social)](https://github.com/sedatonat/awesome-claude-skills/stargazers)

**41 Claude skills, plugins and tools in 10 categories, each with a link to its original repo, a plain explanation and the install command.**

Good Claude skills are scattered across GitHub and social media, and copies are easy to mistake for the originals. This list always links to the **original source**, tells you what each skill does and when to use it, and points out licence limits, API keys and other surprises before you install.

⭐ **Star this repo** to keep it handy and see new skills as they are added.

## Find a skill

| Category | Skills |
|---|---|
| 🧊 **[3D](#3d)** | [Blender Skills](#blender-skills) |
| 🤖 **[Claude Productivity & Agents](#productivity)** | [Superpowers](#superpowers) · [ECC](#ecc) · [Ruflo](#ruflo) · [Graphify](#graphify) · [RTK](#rtk) · [Agent Reach](#agent-reach) |
| 🎨 **[Design & UI](#design)** | [UI UX Pro Max](#ui-ux-pro-max) · [Taste](#taste) · [Impeccable](#impeccable) · [Hallmark](#hallmark) · [Emil Kowalski Skills](#emil-kowalski-skills) · [Unslop](#unslop) · [Modern Web Guidance](#modern-web-guidance) · [21st MCP (Magic MCP)](#21st-mcp-magic-mcp) · [Hairline](#hairline) |
| 📄 **[Documents & Content](#documents)** | [MarkItDown](#markitdown) · [Craft Anything](#craft-anything) · [Astryx](#astryx) |
| 🌐 **[Domains & Branding](#domains)** | [ChatDomain Researcher](#chatdomain-researcher) · [Domain Name Brainstormer](#domain-name-brainstormer) |
| 💻 **[Programming & Code](#programming)** | [Rattle](#rattle) |
| 🔎 **[SEO](#seo)** | [SEO Audit](#seo-audit) · [Technical SEO](#technical-seo) · [SEO AEO GEO Ultimate](#seo-aeo-geo-ultimate) · [Search Console](#search-console) |
| 📚 **[Skill Collections](#collections)** | [Awesome Claude Skills (Composio)](#awesome-claude-skills-composio) |
| 🎬 **[Video, Audio & Animation](#video)** | [HyperFrames](#hyperframes) · [OpenMontage](#openmontage) · [Lemo Opuscar](#lemo-opuscar) · [OneTake](#onetake) · [Reanimate](#reanimate) · [Claude Animation Base](#claude-animation-base) · [Collage B-Roll](#collage-b-roll) · [Earshot](#earshot) · [Sfxwright](#sfxwright) · [Open Generative AI](#open-generative-ai) · [Wan 2.2](#wan-2-2) |
| 🖥️ **[Website & Cloning](#websites)** | [AI Website Cloner](#ai-website-cloner) · [Replica](#replica) · [Pagination Independence](#pagination-independence) |

## How to install a skill

- **Plugin:** type the `/plugin ...` lines inside Claude Code, or run the `claude plugin ...` lines in your terminal.
- **`npx skills add ...`:** run it in your terminal and pick Claude Code when asked. Needs Node.js.
- **`git clone` or `cp`:** puts the skill folder in `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).
- **Claude app:** zip the folder that contains `SKILL.md` and upload it in the skills settings.

> [!IMPORTANT]
> A skill can run code on your computer. Read its `SKILL.md` and scripts before you install it. A listing here is a pointer, not a security review.

<a id="3d"></a>

## 🧊 3D

Model, texture, rig and export from a prompt.

<a id="blender-skills"></a>

### [Blender Skills](https://github.com/arjun988/blender-skills)

![Stars](https://img.shields.io/github/stars/arjun988/blender-skills?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** MIT

95 specialist skills that turn your agent into a technical art team for Blender. They cover the whole pipeline, from blockout to game-engine export, with ready workflows for hero props, characters, environments and modular kits. The work runs directly in Blender through Blender MCP.

- **Use it when:** You want to build 3D assets by describing them.
- **Good to know:** Needs Blender with the [BlenderMCP addon](https://github.com/ahujasid/blender-mcp).
- **Source:** [arjun988/blender-skills](https://github.com/arjun988/blender-skills)

**Install**

```bash
git clone https://github.com/arjun988/blender-skills.git
cp -r blender-skills/.claude/skills /path/to/your/project/.claude/skills/
```

[↑ Back to top](#top)

<a id="productivity"></a>

## 🤖 Claude Productivity & Agents

Give Claude Code better habits, more reach and lower token bills.

<a id="superpowers"></a>

### [Superpowers](https://github.com/obra/superpowers)

![Stars](https://img.shields.io/github/stars/obra/superpowers?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

A complete software development method packaged as composable skills. Your agent brainstorms the intent, writes a plan, works test-first, debugs by root cause, asks for code review and verifies the result before calling it done.

- **Use it when:** You want one disciplined workflow for real coding projects.
- **Source:** [obra/superpowers](https://github.com/obra/superpowers)

**Install**

```bash
/plugin install superpowers@claude-plugins-official
```

<a id="ecc"></a>

### [ECC](https://github.com/affaan-m/ECC)

![Stars](https://img.shields.io/github/stars/affaan-m/ECC?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

A large engineering toolbox for agents: 72 agents and 328 skills for planning, review, testing, security, docs and data, plus hooks, rules, persistent memory and AgentShield security scanning.

- **Use it when:** You want a broad, ready-made setup instead of assembling your own.
- **Good to know:** The author warns about copies: install only from the official repo, npm package or `ecc@ecc` plugin.
- **Source:** [affaan-m/ECC](https://github.com/affaan-m/ECC)

**Install**

```bash
npx ecc-universal setup
```

<a id="ruflo"></a>

### [Ruflo](https://github.com/ruvnet/ruflo)

![Stars](https://img.shields.io/github/stars/ruvnet/ruflo?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

An agent harness for Claude Code and Codex, formerly claude-flow. It coordinates swarms of agents on one task and adds memory, hooks and an MCP server to your project.

- **Use it when:** A task is big enough to split between several agents.
- **Good to know:** `npx ruflo@latest init` installs the full version and writes files into your project; the plugin route does not.
- **Source:** [ruvnet/ruflo](https://github.com/ruvnet/ruflo)

**Install**

```bash
/plugin marketplace add ruvnet/ruflo
/plugin install ruflo-core@ruflo
```

<a id="graphify"></a>

### [Graphify](https://github.com/Graphify-Labs/graphify)

![Stars](https://img.shields.io/github/stars/Graphify-Labs/graphify?style=flat&label=%E2%98%85&color=d97757) **Type:** skill + CLI · **Licence:** Apache-2.0

Maps a whole project (code, docs, PDFs, images, video) into a knowledge graph that your agent can query instead of grepping through files. Code is parsed locally.

- **Use it when:** You are working in a large or unfamiliar codebase.
- **Good to know:** The Python package really is spelled `graphifyy`, with two y's.
- **Source:** [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)

**Install**

```bash
uv tool install graphifyy
graphify install
# then, in Claude Code:
/graphify .
```

<a id="rtk"></a>

### [RTK](https://github.com/rtk-ai/rtk)

![Stars](https://img.shields.io/github/stars/rtk-ai/rtk?style=flat&label=%E2%98%85&color=d97757) **Type:** CLI tool · **Licence:** Apache-2.0

Compresses the output of tests, diffs, logs and builds before your agent reads it. It supports 100+ commands, and the project reports up to 90% less command output. `rtk gain` shows what you saved.

- **Use it when:** Long command output is eating your context window.
- **Good to know:** Another project on crates.io is also called rtk. If `rtk gain` works, you have the right one.
- **Source:** [rtk-ai/rtk](https://github.com/rtk-ai/rtk)

**Install**

```bash
brew install rtk
rtk init -g
```

<a id="agent-reach"></a>

### [Agent Reach](https://github.com/Panniantong/Agent-Reach)

![Stars](https://img.shields.io/github/stars/Panniantong/Agent-Reach?style=flat&label=%E2%98%85&color=d97757) **Type:** skill + CLI · **Licence:** MIT

Lets your agent read places it normally cannot: YouTube and Bilibili subtitles, Reddit, X, LinkedIn, Xiaohongshu, V2EX and GitHub, all through one command line.

- **Use it when:** Your research depends on social media or video content.
- **Good to know:** For sites that need a login it copies that site's session from your Chrome. The author suggests using a secondary account. The docs are mainly in Chinese.
- **Source:** [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)

**Install**

```bash
# Paste this to your agent:
Install Agent Reach: https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md
```

[↑ Back to top](#top)

<a id="design"></a>

## 🎨 Design & UI

Stop shipping interfaces that look AI-generated.

<a id="ui-ux-pro-max"></a>

### [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

![Stars](https://img.shields.io/github/stars/nextlevelbuilder/ui-ux-pro-max-skill?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

A searchable design library with 80 UI styles, plus a generator that reads your brief and produces a complete design system: page pattern, style, colours, type and things to avoid.

- **Use it when:** You start from a blank page and need a design direction.
- **Source:** [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

**Install**

```bash
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

<a id="taste"></a>

### [Taste](https://github.com/Leonxlnx/taste-skill)

![Stars](https://img.shields.io/github/stars/Leonxlnx/taste-skill?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

Pushes your agent to build polished company websites instead of a generic landing page. It enforces plain copy, one design system, consistent edges and real photographs, then checks the result in a browser.

- **Use it when:** You are building a marketing or company site.
- **Good to know:** Needs Node 22+ and Chrome, Edge or Chromium.
- **Source:** [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)

**Install**

```bash
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

<a id="impeccable"></a>

### [Impeccable](https://github.com/pbakaus/impeccable)

![Stars](https://img.shields.io/github/stars/pbakaus/impeccable?style=flat&label=%E2%98%85&color=d97757) **Type:** skill + CLI · **Licence:** Apache-2.0

A design vocabulary of 24 commands such as `polish`, `bolder`, `critique` and `audit`, plus a detector with 62 fixed rules that finds typical AI design tells without calling a model.

- **Use it when:** You already have an interface and want to improve it step by step.
- **Source:** [pbakaus/impeccable](https://github.com/pbakaus/impeccable)

**Install**

```bash
npx impeccable install
# then, in Claude Code:
/impeccable init
```

<a id="hallmark"></a>

### [Hallmark](https://github.com/Nutlope/hallmark)

![Stars](https://img.shields.io/github/stars/Nutlope/hallmark?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** MIT

Builds each page around what the visitor came to do, offers three themes drawn from a catalogue of fifty materials, and checks the result in a real browser for machine-made tells.

- **Use it when:** You want distinct theme options rather than one default look.
- **Source:** [Nutlope/hallmark](https://github.com/Nutlope/hallmark)

**Install**

```bash
npx skills add nutlope/hallmark -g
```

<a id="emil-kowalski-skills"></a>

### [Emil Kowalski Skills](https://github.com/emilkowalski/skills)

![Stars](https://img.shields.io/github/stars/emilkowalski/skills?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

Animation and interface judgement from a designer-engineer who worked at Vercel and Linear. Separate skills build, review, improve or remove animations, handle gestures and fix layout shift.

- **Use it when:** Motion in your UI feels slow, heavy or slightly off.
- **Source:** [emilkowalski/skills](https://github.com/emilkowalski/skills)

**Install**

```bash
/plugin marketplace add emilkowalski/skills
/plugin install emil@emilkowalski
```

<a id="unslop"></a>

### [Unslop](https://github.com/heydamir/unslop)

![Stars](https://img.shields.io/github/stars/heydamir/unslop?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** CC-BY-4.0

Finds the giveaways of a vibe-coded screen (purple gradients, glows, emoji labels, shouty copy, uneven spacing), sets a direction based on your product and fixes the screen pass by pass.

- **Use it when:** You have a finished screen that looks AI-made.
- **Source:** [heydamir/unslop](https://github.com/heydamir/unslop)

**Install**

```bash
claude plugin install unslop --marketplace heydamir/unslop
```

<a id="modern-web-guidance"></a>

### [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance)

![Stars](https://img.shields.io/github/stars/GoogleChrome/modern-web-guidance?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** Apache-2.0

Keeps your agent current on web platform features. It is stewarded by the Chrome, Edge, Firefox and MDN teams, and the agent can search it, retrieve a guide or scan a project for legacy patterns.

- **Use it when:** Your agent keeps writing outdated CSS or JavaScript.
- **Source:** [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance)

**Install**

```bash
/plugin marketplace add GoogleChrome/modern-web-guidance
/plugin install modern-web-guidance@googlechrome
```

<a id="21st-mcp-magic-mcp"></a>

### [21st MCP (Magic MCP)](https://github.com/21st-dev/magic-mcp)

![Stars](https://img.shields.io/github/stars/21st-dev/magic-mcp?style=flat&label=%E2%98%85&color=d97757) **Type:** MCP server · **Licence:** ISC

Connects your editor to the 21st.dev component library, so the agent can find real UI components with their code, show you options and check the interface it wrote.

- **Use it when:** You want ready-made React components inside your workflow.
- **Good to know:** Magic MCP is now called 21st MCP. The old package still works as a compatibility proxy.
- **Source:** [21st-dev/magic-mcp](https://github.com/21st-dev/magic-mcp)

**Install**

```bash
npx @21st-dev/cli@latest init --client claude
```

<a id="hairline"></a>

### [Hairline](https://github.com/lucasmarkes/hairline)

![Stars](https://img.shields.io/github/stars/lucasmarkes/hairline?style=flat&label=%E2%98%85&color=d97757) **Type:** library + skill · **Licence:** MIT

Thirty-three isometric line illustrations that react to the pointer. They work with React or plain DOM, have no dependencies, and come with an agent skill.

- **Use it when:** An empty state, feature grid or hero needs a light illustration.
- **Source:** [lucasmarkes/hairline](https://github.com/lucasmarkes/hairline)

**Install**

```bash
npx skills add lucasmarkes/hairline
npm i @lucasmarkes/hairline
```

[↑ Back to top](#top)

<a id="documents"></a>

## 📄 Documents & Content

Convert, structure and rebuild content.

<a id="markitdown"></a>

### [MarkItDown](https://github.com/microsoft/markitdown)

![Stars](https://img.shields.io/github/stars/microsoft/markitdown?style=flat&label=%E2%98%85&color=d97757) **Type:** CLI tool · **Licence:** MIT

Microsoft's converter from PDF, Word, PowerPoint, Excel and other formats to clean Markdown that a model can read.

- **Use it when:** You need to feed office documents to Claude.
- **Good to know:** This is a tool rather than a skill. It can open anything your user account can, so be careful with untrusted input.
- **Source:** [microsoft/markitdown](https://github.com/microsoft/markitdown)

**Install**

```bash
pip install 'markitdown[all]'
```

<a id="craft-anything"></a>

### [Craft Anything](https://github.com/storytold/craft-anything)

![Stars](https://img.shields.io/github/stars/storytold/craft-anything?style=flat&label=%E2%98%85&color=d97757) **Type:** app + MCP · **Licence:** Apache-2.0

Point it at a website, app, game or file and it studies how the original is built, has a coding agent build a new project, then compares the two and refines. It comes with 320 inspection tools, available from the CLI and over MCP.

- **Use it when:** You want to learn from existing software by rebuilding it.
- **Good to know:** Needs a recent Rust toolchain (1.97+).
- **Source:** [storytold/craft-anything](https://github.com/storytold/craft-anything)

**Install**

```bash
git clone https://github.com/storytold/craft-anything && cd craft-anything
cargo install --path apps/craft-anything-cli
craft-anything-cli doctor
```

<a id="astryx"></a>

### [Astryx](https://github.com/meta/astryx)

![Stars](https://img.shields.io/github/stars/meta/astryx?style=flat&label=%E2%98%85&color=d97757) **Type:** design system · **Licence:** MIT

Meta's open source React design system: 150+ accessible components, theming, dark mode, templates and a CLI, with docs written for both people and agents.

- **Use it when:** You want a full component system that agents already know how to use.
- **Good to know:** In beta. Needs React 19+.
- **Source:** [meta/astryx](https://github.com/meta/astryx)

**Install**

```bash
npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
npm install -D @astryxdesign/cli
npx @astryxdesign/cli init
```

[↑ Back to top](#top)

<a id="domains"></a>

## 🌐 Domains & Branding

Find a name that is still available.

<a id="chatdomain-researcher"></a>

### [ChatDomain Researcher](https://github.com/madarco/chatdomain-researcher)

![Stars](https://img.shields.io/github/stars/madarco/chatdomain-researcher?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** MIT

Studies your competitors, generates naming ideas, checks availability across many TLDs in parallel and ranks the best options. The availability API is free, and registrar prices are included.

- **Use it when:** You need a product name and a free domain together.
- **Source:** [madarco/chatdomain-researcher](https://github.com/madarco/chatdomain-researcher)

**Install**

```bash
npx skills add https://github.com/madarco/chatdomain-researcher --skill domain-researcher
```

<a id="domain-name-brainstormer"></a>

### [Domain Name Brainstormer](https://github.com/ComposioHQ/awesome-claude-skills/tree/HEAD/domain-name-brainstormer)

![Stars](https://img.shields.io/github/stars/ComposioHQ/awesome-claude-skills?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** See repo

A lightweight skill that suggests creative domain names for a project, checks .com, .io, .dev, .ai and others, and offers alternatives when your first choice is taken.

- **Use it when:** You want a quick brainstorm without extra tools.
- **Source:** [ComposioHQ/awesome-claude-skills/domain-name-brainstormer](https://github.com/ComposioHQ/awesome-claude-skills/tree/HEAD/domain-name-brainstormer)

**Install**

```bash
git clone https://github.com/ComposioHQ/awesome-claude-skills.git
cp -r awesome-claude-skills/domain-name-brainstormer ~/.claude/skills/
```

[↑ Back to top](#top)

<a id="programming"></a>

## 💻 Programming & Code

Languages and tools for writing correct code.

<a id="rattle"></a>

### [Rattle](https://github.com/anthropics/rattle)

![Stars](https://img.shields.io/github/stars/anthropics/rattle?style=flat&label=%E2%98%85&color=d97757) **Type:** language + skills · **Licence:** Apache-2.0

Anthropic's research preview of a Rust-like language whose programs can be proved correct down to the bytes that run. The repo includes two agent skills, one for Rattle and one for its proof assistant, AnTT.

- **Use it when:** You are curious about formally verified code written with AI.
- **Good to know:** Not maintained, not security audited and not for production, according to its own README. Use only the `anthropics` repo; lookalikes exist.
- **Source:** [anthropics/rattle](https://github.com/anthropics/rattle)

**Install**

```bash
git clone https://github.com/anthropics/rattle.git
cp -r rattle/skills/* ~/.claude/skills/
```

[↑ Back to top](#top)

<a id="seo"></a>

## 🔎 SEO

Audit, measure and grow search visibility, including AI search.

<a id="seo-audit"></a>

### [SEO Audit](https://github.com/JeffLi1993/seo-audit-skill)

![Stars](https://img.shields.io/github/stars/JeffLi1993/seo-audit-skill?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** MIT

Give it a URL and get an HTML report. Python scripts handle the exact checks (status, sitemap, headings, schema) and the model judges intent and content quality. It has a basic and a full version.

- **Use it when:** You want a quick check of a single page.
- **Good to know:** The full audit needs a Google PageSpeed Insights API key.
- **Source:** [JeffLi1993/seo-audit-skill](https://github.com/JeffLi1993/seo-audit-skill)

**Install**

```bash
npx skills add JeffLi1993/seo-audit-skill
```

<a id="technical-seo"></a>

### [Technical SEO](https://github.com/AndacGuven/technical-seo-skill)

![Stars](https://img.shields.io/github/stars/AndacGuven/technical-seo-skill?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** BSD-3-Clause + attribution

Crawls a large site with resumable checkpoints and exports an Excel workbook of issues: broken links, duplicates, canonicals, hreflang, structured data, images and robots or llms.txt problems, each with a suggested fix.

- **Use it when:** You need a full-site technical audit to hand to a team.
- **Good to know:** Its custom licence requires visible credit for public or commercial use.
- **Source:** [AndacGuven/technical-seo-skill](https://github.com/AndacGuven/technical-seo-skill)

**Install**

```bash
git clone https://github.com/AndacGuven/technical-seo-skill ~/.claude/skills/technical-seo
```

<a id="seo-aeo-geo-ultimate"></a>

### [SEO AEO GEO Ultimate](https://github.com/oegeyilmaz9/seo-aeo-geo-ultimate)

![Stars](https://img.shields.io/github/stars/oegeyilmaz9/seo-aeo-geo-ultimate?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** Apache-2.0

One router over 27 focused skills for classic SEO, answer engines and generative search. You describe the goal in plain words, and it picks the specialists and tracks the evidence.

- **Use it when:** You want to appear in AI answers as well as in Google.
- **Good to know:** Includes a [Turkish guide](https://github.com/oegeyilmaz9/seo-aeo-geo-ultimate/blob/HEAD/docs/REHBER-TR.md).
- **Source:** [oegeyilmaz9/seo-aeo-geo-ultimate](https://github.com/oegeyilmaz9/seo-aeo-geo-ultimate)

**Install**

```bash
/plugin marketplace add oegeyilmaz9/seo-aeo-geo-ultimate
/plugin install seo-aeo-geo-ultimate@oegeyilmaz9-skills
```

<a id="search-console"></a>

### [Search Console](https://github.com/yevworks/claude-skill-search-console)

![Stars](https://img.shields.io/github/stars/yevworks/claude-skill-search-console?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** MIT

Reads Google Search Console directly: index coverage for every sitemap URL, sitemap status and search analytics, plus an hreflang and canonical audit that needs no login. Read-only, with no third-party server.

- **Use it when:** You want your own search data inside Claude, safely.
- **Source:** [yevworks/claude-skill-search-console](https://github.com/yevworks/claude-skill-search-console)

**Install**

```bash
git clone https://github.com/yevworks/claude-skill-search-console
mkdir -p ~/.claude/skills/search-console
cp -r claude-skill-search-console/{SKILL.md,scripts} ~/.claude/skills/search-console/
```

[↑ Back to top](#top)

<a id="collections"></a>

## 📚 Skill Collections

Big lists to explore when you need something specific.

<a id="awesome-claude-skills-composio"></a>

### [Awesome Claude Skills (Composio)](https://github.com/ComposioHQ/awesome-claude-skills)

![Stars](https://img.shields.io/github/stars/ComposioHQ/awesome-claude-skills?style=flat&label=%E2%98%85&color=d97757) **Type:** collection · **Licence:** See repo

One of the most starred skill lists on GitHub, describing 1000+ skills and plugins. It also ships ready folders such as MCP builder, webapp testing, file organizer, invoice organizer and changelog generator.

- **Use it when:** You did not find what you need on this page.
- **Source:** [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)

**Install**

```bash
git clone https://github.com/ComposioHQ/awesome-claude-skills.git
cp -r awesome-claude-skills/skill-name ~/.claude/skills/
```

[↑ Back to top](#top)

<a id="video"></a>

## 🎬 Video, Audio & Animation

Produce films, sound and motion from your coding agent.

<a id="hyperframes"></a>

### [HyperFrames](https://github.com/heygen-com/hyperframes)

![Stars](https://img.shields.io/github/stars/heygen-com/hyperframes?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** Apache-2.0

HeyGen's open source framework that turns HTML, CSS and JavaScript into MP4 video. The agent can edit your footage, remake a clip you like, and change single details such as a title or a cut.

- **Use it when:** You need product demos, explainers or captioned social clips.
- **Good to know:** Needs Node.js 22.19+ and FFmpeg.
- **Source:** [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

**Install**

```bash
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```

<a id="openmontage"></a>

### [OpenMontage](https://github.com/calesthio/OpenMontage)

![Stars](https://img.shields.io/github/stars/calesthio/OpenMontage?style=flat&label=%E2%98%85&color=d97757) **Type:** agent project · **Licence:** AGPL-3.0

Turns your coding assistant into a video studio that handles research, script, assets, narration, music, subtitles and the final render. It can also edit real footage from free and open archives.

- **Use it when:** You want a full video from a single sentence.
- **Good to know:** Needs Python 3.10+, Node.js and FFmpeg. Some video and voice providers are paid.
- **Source:** [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage)

**Install**

```bash
git clone https://github.com/calesthio/OpenMontage.git
cd OpenMontage
make setup
```

<a id="lemo-opuscar"></a>

### [Lemo Opuscar](https://github.com/lemomo-ai/lemo-opuscar)

![Stars](https://img.shields.io/github/stars/lemomo-ai/lemo-opuscar?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** Mixed, partly CC BY-NC 4.0

99 film styles made entirely in code, each with a style prompt and a demo film. Pick a style, bring your story, and the agent makes the film without a video model.

- **Use it when:** You want a strong visual style without paying for generation.
- **Good to know:** You may use the films you make commercially, but the style library itself is non-commercial. Read its licence.
- **Source:** [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar)

**Install**

```bash
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

<a id="onetake"></a>

### [OneTake](https://github.com/feitangyuan/onetake)

![Stars](https://img.shields.io/github/stars/feitangyuan/onetake?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** PolyForm Noncommercial 1.0.0

Makes product launch films and teasers as one continuous camera move, where every beat grows out of the previous one instead of cutting between slides.

- **Use it when:** You want a launch film that does not feel like a slideshow.
- **Good to know:** Free for non-commercial use only; client and company work needs the paid licence.
- **Source:** [feitangyuan/onetake](https://github.com/feitangyuan/onetake)

**Install**

```bash
git clone https://github.com/feitangyuan/onetake.git ~/.claude/skills/onetake
```

<a id="reanimate"></a>

### [Reanimate](https://github.com/NiazMorshed2007/reanimate)

![Stars](https://img.shields.io/github/stars/NiazMorshed2007/reanimate?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** MIT

Records an animation from a site, video or GIF, rebuilds it in your code, records the copy the same way and keeps correcting until the measurements match.

- **Use it when:** You saw a motion effect you want to study and recreate.
- **Good to know:** Needs Bun 1.1+ on macOS or Linux.
- **Source:** [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate)

**Install**

```bash
npx skills add NiazMorshed2007/reanimate -g
```

<a id="claude-animation-base"></a>

### [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase)

![Stars](https://img.shields.io/github/stars/JohnHeibel/ClaudeAnimationBase?style=flat&label=%E2%98%85&color=d97757) **Type:** starter kit · **Licence:** MIT

A starter kit for hand-painted cartoon animation with p5.js and p5.brush. It includes the Clawd character with 31 acted emotions and a guide that teaches the model to storyboard and check its own work.

- **Use it when:** You want to make a short character animation.
- **Good to know:** Needs Node.js, Chrome and FFmpeg. Rendering is slow without a GPU.
- **Source:** [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase)

**Install**

```bash
git clone https://github.com/JohnHeibel/ClaudeAnimationBase.git
cd ClaudeAnimationBase
npm install
```

<a id="collage-b-roll"></a>

### [Collage B-Roll](https://github.com/pyang5166/gbro-collage-broll)

![Stars](https://img.shields.io/github/stars/pyang5166/gbro-collage-broll?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** MIT

Turns a five-second voiceover line into a halftone paper-collage clip. You approve the visual metaphor, then the still, and only then does it spend money on video generation.

- **Use it when:** You need stylish B-roll under a talking-head video.
- **Good to know:** Needs a paid Gemini API key, and the still-image step relies on Codex's built-in image tool. The docs are mainly in Chinese.
- **Source:** [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll)

**Install**

```bash
git clone https://github.com/pyang5166/gbro-collage-broll.git ~/.claude/skills/gbro-collage-broll
```

<a id="earshot"></a>

### [Earshot](https://github.com/Leonxlnx/earshot)

![Stars](https://img.shields.io/github/stars/Leonxlnx/earshot?style=flat&label=%E2%98%85&color=d97757) **Type:** skill + CLI · **Licence:** MIT

Sound effects for agents that cannot hear. Ask in words and it renders a new take from a catalogue of 922 designs, or builds a new sound. It runs on your CPU with no audio model.

- **Use it when:** Your app, game or video needs sound effects.
- **Source:** [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot)

**Install**

```bash
npx skills add Leonxlnx/earshot
pip install "earshot @ git+https://github.com/Leonxlnx/earshot"
```

<a id="sfxwright"></a>

### [Sfxwright](https://github.com/m4bwav/sfxwright)

![Stars](https://img.shields.io/github/stars/m4bwav/sfxwright?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

Plans, makes and measures sound effects, and stores the source and licence next to every file, so you know later what you may ship. It has procedural recipes and optional ComfyUI support.

- **Use it when:** Licence tracking for audio matters to you.
- **Source:** [m4bwav/sfxwright](https://github.com/m4bwav/sfxwright)

**Install**

```bash
claude plugin marketplace add m4bwav/sfxwright
claude plugin install sfxwright@sfxwright
```

<a id="open-generative-ai"></a>

### [Open Generative AI](https://github.com/Anil-matcha/Open-Generative-AI)

![Stars](https://img.shields.io/github/stars/Anil-matcha/Open-Generative-AI?style=flat&label=%E2%98%85&color=d97757) **Type:** app · **Licence:** MIT

A self-hosted studio for image, video, audio and lip-sync generation that puts hundreds of models behind one interface.

- **Use it when:** You want to compare many generation models in one place.
- **Good to know:** This is an app rather than a skill, and it runs without content filters. Models are served through Muapi, so check the costs and use it responsibly.
- **Source:** [Anil-matcha/Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI)

**Install**

```bash
git clone --recurse-submodules https://github.com/Anil-matcha/Open-Generative-AI.git
```

<a id="wan-2-2"></a>

### [Wan 2.2](https://github.com/Wan-Video/Wan2.2)

![Stars](https://img.shields.io/github/stars/Wan-Video/Wan2.2?style=flat&label=%E2%98%85&color=d97757) **Type:** video model · **Licence:** Apache-2.0

An open video generation model for text-to-video and image-to-video. The 5B version produces 720p at 24 fps and can run on a consumer card such as an RTX 4090.

- **Use it when:** You want to generate video on your own hardware.
- **Good to know:** This is a model rather than a skill, and it needs a strong GPU.
- **Source:** [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2)

**Install**

```bash
git clone https://github.com/Wan-Video/Wan2.2.git
cd Wan2.2
pip install -r requirements.txt
```

[↑ Back to top](#top)

<a id="websites"></a>

## 🖥️ Website & Cloning

Rebuild, study and structure websites.

<a id="ai-website-cloner"></a>

### [AI Website Cloner](https://github.com/JCodesMore/ai-website-cloner-template)

![Stars](https://img.shields.io/github/stars/JCodesMore/ai-website-cloner-template?style=flat&label=%E2%98%85&color=d97757) **Type:** template + skill · **Licence:** MIT

A project template with a `/clone-website` command. Give it a URL and your agent studies the page in a browser and rebuilds it as a clean Next.js app.

- **Use it when:** You are moving your own site to modern code.
- **Good to know:** Your agent needs browser access.
- **Source:** [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)

**Install**

```bash
git clone https://github.com/JCodesMore/ai-website-cloner-template.git
cd ai-website-cloner-template
npm install
# then, in Claude Code:
/clone-website https://example.com
```

<a id="replica"></a>

### [Replica](https://github.com/Jakeschincariol/replica-skill)

![Stars](https://img.shields.io/github/stars/Jakeschincariol/replica-skill?style=flat&label=%E2%98%85&color=d97757) **Type:** plugin · **Licence:** MIT

Eleven skills that take an app from research to launch: reverse-engineer the features, plan the stack, rebuild, test, score it against the original, then brand and deploy your own version.

- **Use it when:** You want to build your own take on an existing kind of app.
- **Good to know:** It rebuilds what an app does and avoids copying its code, logo or content.
- **Source:** [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill)

**Install**

```bash
/plugin marketplace add Jakeschincariol/replica-skill
/plugin install replica-skill@replica-skill
```

<a id="pagination-independence"></a>

### [Pagination Independence](https://github.com/rebelytics/pagination-independence-architecture)

![Stars](https://img.shields.io/github/stars/rebelytics/pagination-independence-architecture?style=flat&label=%E2%98%85&color=d97757) **Type:** skill · **Licence:** CC-BY-4.0

Advanced SEO architecture for shops and listing sites. It plans subcategories backed by real demand, so products stay discoverable without relying on page 2, 3 and beyond.

- **Use it when:** You run a large catalogue and wonder what to do with paginated pages.
- **Source:** [rebelytics/pagination-independence-architecture](https://github.com/rebelytics/pagination-independence-architecture)

**Install**

```bash
git clone https://github.com/rebelytics/pagination-independence-architecture.git ~/.claude/skills/pagination-independence-architecture
```

[↑ Back to top](#top)

## Contributing

Know a skill that belongs here? [Open an issue](https://github.com/sedatonat/awesome-claude-skills/issues/new) with its original repo link, or read [CONTRIBUTING.md](CONTRIBUTING.md) to send a pull request.

## Credits and licence

Collected by [Sedat Onat](https://github.com/sedatonat). Every skill belongs to its author and keeps its own licence; this repo only links to them. The text of this list is shared under [CC BY 4.0](LICENSE). Not affiliated with Anthropic.
