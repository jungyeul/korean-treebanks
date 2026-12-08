#!/usr/bin/env python3
"""Build the bilingual GitHub Pages site from the repository READMEs."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://jungyeul.github.io/korean-treebanks/'
REPO = 'https://github.com/jungyeul/korean-treebanks'
GUIDES = [('https://jungyeul.github.io/k-constituency-harmonisation/',
           '한국어 통합 구구조 지침', 'Korean constituency guidelines'),
          ('https://jungyeul.github.io/k-ud-deprel/',
           '한국어 UD 의존관계 안내', 'Korean UD dependency relations')]
SECTIONS = [
    ('treebanks', '대상 트리뱅크', 'Treebanks in scope'),
    ('constituency', '구구조 통합', 'Harmonized constituency structure'),
    ('dependency', '의존구조와 deprel 재정의', 'Revised dependency structure and relations'),
    ('argument-structure', '사전 기반 논항구조 판정', 'Dictionary-grounded argument structure'),
    ('review', '검토와 문서화', 'Review and documentation'),
    ('resources', '관련 자료', 'Related resources'),
]
TOKENS = re.compile(r'(`[^`]+`|\*\*.+?\*\*|\[[^\]]+\]\([^\s)]+\))')


def inline(value):
    result = []
    for part in TOKENS.split(value):
        if part.startswith('`') and part.endswith('`'):
            result.append('<code>' + escape(part[1:-1]) + '</code>')
        elif part.startswith('**') and part.endswith('**'):
            result.append('<strong>' + inline(part[2:-2]) + '</strong>')
        elif part.startswith('[') and (link := re.fullmatch(r'\[([^\]]+)\]\(([^\s)]+)\)', part)):
            text, url = link.groups()
            url = {'README.md': 'index.en.html', 'README.ko.md': 'index.html'}.get(url, url)
            result.append('<a href="' + escape(url, quote=True) + '">' + inline(text) + '</a>')
        else:
            result.append(escape(part))
    return ''.join(result)


def paragraph(lines):
    return '<p>' + inline(' '.join(line.strip() for line in lines)) + '</p>'


def render_blocks(lines, language):
    result = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append([cell.strip() for cell in lines[i].strip().strip('|').split('|')])
                i += 1
            assert len(rows) >= 2 and all(re.fullmatch(r':?-+:?', cell) for cell in rows[1])
            result.append('<div class="table-frame" tabindex="0" role="region" aria-label="' +
                          ('대상 트리뱅크' if language == 'ko' else 'Treebanks in scope') + '">')
            result.append('<table><thead><tr>' + ''.join('<th scope="col">' + inline(c) + '</th>' for c in rows[0]) + '</tr></thead><tbody>')
            for row in rows[2:]:
                assert len(row) == len(rows[0]), 'Unequal table columns'
                result.append('<tr><th scope="row">' + inline(row[0]) + '</th>' + ''.join('<td>' + inline(c) + '</td>' for c in row[1:]) + '</tr>')
            result.append('</tbody></table></div>')
        elif line.startswith('- '):
            result.append('<ul>')
            while i < len(lines) and lines[i].strip().startswith('- '):
                result.append('<li>' + inline(lines[i].strip()[2:]) + '</li>')
                i += 1
            result.append('</ul>')
        else:
            text = []
            while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(('|', '- ')):
                text.append(lines[i])
                i += 1
            result.append(paragraph(text))
    return '\n'.join(result)


def build(language):
    filename = 'README.ko.md' if language == 'ko' else 'README.md'
    text = (ROOT / filename).read_text(encoding='utf-8').split('<!-- website-maintenance -->', 1)[0]
    lines = text.splitlines()
    assert lines[0] == '# Rebooting Korean Treebanks'
    content = []
    for line in lines[1:]:
        if ('README.ko.md' in line or 'README.md' in line) and 'English' in line:
            continue
        if SITE in line:
            continue
        content.append(line)
    starts = [i for i, line in enumerate(content) if line.startswith('## ')]
    intro = render_blocks(content[:starts[0]], language)
    sections = []
    index = 1 if language == 'ko' else 2
    for number, start in enumerate(starts):
        title = content[start][3:].strip()
        match = next((section for section in SECTIONS if section[index] == title), None)
        assert match, 'Unrecognised README section: ' + title
        end = starts[number + 1] if number + 1 < len(starts) else len(content)
        sections.append('<section class="section" id="' + match[0] + '" aria-labelledby="heading-' + match[0] + '">\n<h2 id="heading-' + match[0] + '">' + escape(title) + '</h2>\n' + render_blocks(content[start + 1:end], language) + '\n</section>')
    ko = language == 'ko'
    current = 'index.html' if ko else 'index.en.html'
    alternate = 'index.en.html' if ko else 'index.html'
    title = '한국어 트리뱅크 통합' if ko else 'Rebooting Korean Treebanks'
    description = ('한국어 구구조·의존구조 트리뱅크의 통합 주석 체계와 사전 기반 판정.' if ko else
                   'A shared annotation framework for Korean constituency and dependency treebanks, grounded in predicate argument structure.')
    nav = [('treebanks', '트리뱅크', 'Treebanks'), ('constituency', '구구조', 'Constituency'),
           ('dependency', '의존구조', 'Dependency'), ('argument-structure', '사전·논항구조', 'Argument structure')]
    navigation = ''.join('<a href="#' + ident + '">' + (kor if ko else eng) + '</a>' for ident, kor, eng in nav)
    language_links = ('<span lang="ko" aria-current="page">한국어</span><a href="index.en.html" lang="en" hreflang="en">English</a>' if ko else
                      '<a href="index.html" lang="ko" hreflang="ko">한국어</a><span lang="en" aria-current="page">English</span>')
    guide_links = ''.join('<a href="' + url + '">' + (kor if ko else eng) + '</a>' for url, kor, eng in GUIDES)
    if not ko:
        guide_links += '<span class="language-note">Both guidelines are written in Korean.</span>'
    output = f'''<!doctype html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{SITE}{'' if ko else current}">
<link rel="alternate" hreflang="ko" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}index.en.html">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">{'본문으로 건너뛰기' if ko else 'Skip to content'}</a>
<header class="mast"><nav class="shell" aria-label="{'주 메뉴' if ko else 'Main navigation'}">
<a class="brand" href="{current}">Rebooting Korean Treebanks</a>
<div class="nav-links">{navigation}</div>
<div class="language-switch" aria-label="{'언어' if ko else 'Language'}">{language_links}</div>
</nav></header>
<main class="shell" id="main">
<div class="hero">
<p class="eyebrow">{'Rebooting Korean Treebanks' if ko else 'Korean constituency and dependency resources'}</p>
<h1>{escape(title)}</h1>
{intro}
<div class="guide-links">{guide_links}</div>
</div>
{chr(10).join(sections)}
</main>
<footer><div class="shell footer-inner"><span>{'한국어 구구조·의존구조 주석 체계' if ko else 'Korean constituency and dependency annotation'}</span><div><a href="{REPO}">GitHub</a><a href="{REPO}/blob/main/{filename}">{'프로젝트 문서' if ko else 'Project documentation'}</a></div></div></footer>
</body>
</html>
'''
    (ROOT / current).write_text(output, encoding='utf-8')
    print('Built', current)


if __name__ == '__main__':
    build('ko')
    build('en')
