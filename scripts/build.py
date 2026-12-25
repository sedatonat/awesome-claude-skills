#!/usr/bin/env python3
"""Build README.md and README.tr.md from data/skills.json.

Usage: python3 scripts/build.py          write both files
       python3 scripts/build.py --check  fail if they are out of date
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "sedatonat/awesome-claude-skills"

TEXT = {
    "en": {
        "file": "README.md",
        "suffix": "",
        "switch": "**English** · [Türkçe](README.tr.md)",
        "tagline": "{n} Claude skills, plugins and tools in {c} categories, each with a link to its original repo, a plain explanation and the install command.",
        "intro": "Good Claude skills are scattered across GitHub and social media, and copies are easy to mistake for the originals. This list always links to the **original source**, tells you what each skill does and when to use it, and points out licence limits, API keys and other surprises before you install.",
        "star": "⭐ **Star this repo** to keep it handy and see new skills as they are added.",
        "find": "Find a skill",
        "col": ("Category", "Skills"),
        "most": "Most starred",
        "most_text": "New here? Start with these. The order is a snapshot, the badges are live.",
        "most_col": ("#", "Skill", "Stars", "What it does"),
        "how": "How to install a skill",
        "howto": [
            "**Plugin:** type the `/plugin ...` lines inside Claude Code, or run the `claude plugin ...` lines in your terminal.",
            "**`npx skills add ...`:** run it in your terminal and pick Claude Code when asked. Needs Node.js.",
            "**`git clone` or `cp`:** puts the skill folder in `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).",
            "**Claude app:** zip the folder that contains `SKILL.md` and upload it in the skills settings.",
        ],
        "safety": "> [!IMPORTANT]\n> A skill can run code on your computer. Read its `SKILL.md` and scripts before you install it. A listing here is a pointer, not a security review.",
        "use": "Use it when", "install": "Install", "note": "Good to know", "source": "Source",
        "type": "Type", "licence": "Licence", "top": "↑ Back to top",
        "contrib": "Contributing",
        "contrib_text": "Know a skill that belongs here? [Open an issue](https://github.com/%s/issues/new) with its original repo link, or read [CONTRIBUTING.md](CONTRIBUTING.md) to send a pull request." % REPO,
        "credit": "Credits and licence",
        "credit_text": "Collected by [Sedat Onat](https://github.com/sedatonat). Every skill belongs to its author and keeps its own licence; this repo only links to them. The text of this list is shared under [CC BY 4.0](LICENSE). Not affiliated with Anthropic.",
    },
    "tr": {
        "file": "README.tr.md",
        "suffix": "_tr",
        "switch": "[English](README.md) · **Türkçe**",
        "tagline": "{c} kategoride {n} Claude skill'i, eklentisi ve aracı. Her birinin orijinal repo bağlantısı, sade açıklaması ve kurulum komutu burada.",
        "intro": "İyi Claude skill'leri GitHub'a ve sosyal medyaya dağılmış durumda, kopyaları da aslıyla karıştırmak kolay. Bu liste her zaman **orijinal kaynağa** bağlantı verir, skill'in ne yaptığını ve ne zaman işe yaradığını anlatır; lisans kısıtı, API anahtarı gibi sürprizleri kurmadan önce söyler.",
        "star": "⭐ Elinin altında olsun ve yeni eklenenleri gör diye **bu repoya yıldız ver**.",
        "find": "Skill bul",
        "col": ("Kategori", "Skill'ler"),
        "most": "En çok yıldız alanlar",
        "most_text": "Yeni mi başlıyorsun? Buradan başla. Sıralama eklenme anındaki duruma göre, rozetler canlıdır.",
        "most_col": ("#", "Skill", "Yıldız", "Ne yapar"),
        "how": "Skill nasıl kurulur?",
        "howto": [
            "**Eklenti:** `/plugin ...` satırlarını Claude Code içinde yaz, `claude plugin ...` satırlarını terminalde çalıştır.",
            "**`npx skills add ...`:** terminalde çalıştır ve sorulduğunda Claude Code'u seç. Node.js gerekir.",
            "**`git clone` ya da `cp`:** skill klasörünü `~/.claude/skills/` (tüm projeler) veya `.claude/skills/` (tek proje) içine koyar.",
            "**Claude uygulaması:** içinde `SKILL.md` olan klasörü zip'le ve skill ayarlarından yükle.",
        ],
        "safety": "> [!IMPORTANT]\n> Skill'ler bilgisayarında kod çalıştırabilir. Kurmadan önce `SKILL.md` dosyasını ve betiklerini oku. Burada listelenmesi güvenlik incelemesinden geçtiği anlamına gelmez.",
        "use": "Ne zaman kullanılır", "install": "Kurulum", "note": "Bilmekte fayda var", "source": "Kaynak",
        "type": "Tür", "licence": "Lisans", "top": "↑ Başa dön",
        "contrib": "Katkı",
        "contrib_text": "Buraya yakışan bir skill mi biliyorsun? Orijinal repo bağlantısıyla [issue aç](https://github.com/%s/issues/new) ya da pull request için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bak." % REPO,
        "credit": "Emeği geçenler ve lisans",
        "credit_text": "Derleyen: [Sedat Onat](https://github.com/sedatonat). Her skill kendi yazarına aittir ve kendi lisansını korur; bu repo yalnızca bağlantı verir. Listenin metni [CC BY 4.0](LICENSE) ile paylaşılır. Anthropic ile bağlantılı değildir.",
    },
}


def anchor(skill):
    return re.sub(r"[^a-z0-9]+", "-", skill["name"].lower()).strip("-")


def url(skill):
    base = f"https://github.com/{skill['repo']}"
    return f"{base}/tree/HEAD/{skill['path']}" if skill.get("path") else base


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat&label=%E2%98%85&color=d97757)"


def first_sentence(text):
    return re.split(r"(?<=[.!?])\s+(?=[^a-zçğıöşü])", text, maxsplit=1)[0]


def build(data, lang):
    t, sfx = TEXT[lang], TEXT[lang]["suffix"]
    cats = data["categories"]
    total = sum(len(c["skills"]) for c in cats)
    out = [
        '<a id="top"></a>', "", "# Awesome Claude Skills", "",
        t["switch"], "",
        f"[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Skills](https://img.shields.io/badge/skills-{total}-d97757) [![Stars](https://img.shields.io/github/stars/{REPO}?style=social)](https://github.com/{REPO}/stargazers)",
        "", f"**{t['tagline'].format(n=total, c=len(cats))}**", "", t["intro"], "", t["star"], "",
        f"## {t['find']}", "", f"| {t['col'][0]} | {t['col'][1]} |", "|---|---|",
    ]
    for c in cats:
        links = " · ".join(f"[{s['name']}](#{anchor(s)})" for s in c["skills"])
        out.append(f"| {c['emoji']} **[{c['name' + sfx]}](#{c['id']})** | {links} |")
    by_repo = {}
    for c in cats:
        for s in c["skills"]:
            by_repo.setdefault(s["repo"], s)
    out += ["", f"## {t['most']}", "", t["most_text"], "", "| " + " | ".join(t["most_col"]) + " |", "|---|---|---|---|"]
    for i, repo in enumerate(data["most_starred"], 1):
        s = by_repo[repo]
        out.append(f"| {i} | [{s['name']}](#{anchor(s)}) | {star_badge(repo)} | {first_sentence(s['description' + sfx])} |")
    out += ["", f"## {t['how']}", ""] + [f"- {x}" for x in t["howto"]] + ["", t["safety"], ""]
    for c in cats:
        out += [f'<a id="{c["id"]}"></a>', "", f"## {c['emoji']} {c['name' + sfx]}", "", c["intro" + sfx], ""]
        for s in c["skills"]:
            out += [
                f'<a id="{anchor(s)}"></a>', "", f"### [{s['name']}]({url(s)})", "",
                f"{star_badge(s['repo'])} **{t['type']}:** {s['type']} · **{t['licence']}:** {s['license']}", "",
                s["description" + sfx], "", f"- **{t['use']}:** {s['use_when' + sfx]}",
            ]
            if s.get("note"):
                out.append(f"- **{t['note']}:** {s['note' + sfx]}")
            label = s["repo"] + (f"/{s['path']}" if s.get("path") else "")
            out += [f"- **{t['source']}:** [{label}]({url(s)})", "", f"**{t['install']}**", "", "```bash", s["install"], "```", ""]
        out += [f"[{t['top']}](#top)", ""]
    out += [f"## {t['contrib']}", "", t["contrib_text"], "", f"## {t['credit']}", "", t["credit_text"], ""]
    return "\n".join(out)


def main():
    data = json.loads((ROOT / "data" / "skills.json").read_text(encoding="utf-8"))
    stale = []
    for lang, t in TEXT.items():
        path, text = ROOT / t["file"], build(data, lang)
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(t["file"])
        else:
            path.write_text(text, encoding="utf-8")
    if stale:
        sys.exit("Out of date, run python3 scripts/build.py: " + ", ".join(stale))


if __name__ == "__main__":
    main()
