"""Accessible, reflowable views of the guide's illustrations and tables."""
import re


def relationship(match):
    alt, source, transcript = match.groups()
    rows = []
    for line in transcript.strip().splitlines():
        terms = line.strip().split("→")
        nodes = '<span class="edge">→</span>'.join(f'<span>{term.strip()}</span>' for term in terms)
        rows.append(f'<li>{nodes}</li>')
    return (f'<figure class="map"><figcaption>{alt}</figcaption>'
            f'<ul>{"".join(rows)}</ul><a href="{source}">Original vector diagram ↗</a></figure>')


def label_cells(match):
    table = match.group()
    headings = re.findall(r'<th>(.*?)</th>', table)
    if len(headings) <= 2:
        return table
    labels = iter(headings)

    def label(match):
        if match[0] == '<tr>':
            nonlocal labels
            labels = iter(headings)
            return match[0]
        return f'<td data-label="{next(labels)}">'

    kind = "matrix" if headings[:4] == ["E", "A", "D", "R"] else "stack"
    return re.sub(r'<tr>|<td>', label, table.replace('<table>', f'<table class="{kind}">'))


def reflow(body):
    body = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)"></p>\s*'
                  r'<pre><code class="language-text">(.*?)</code></pre>', relationship, body, flags=re.S)
    body = re.sub(r'(<pre><code[^>]*>)(.*?)(</code></pre>)', wrap_lines, body, flags=re.S)
    return re.sub(r'<table>.*?</table>', label_cells, body, flags=re.S)

def wrap_lines(match):
    start, source, end = match.groups()
    lines = [f'<span>{line}</span>' if line else '' for line in source.split("\n")]
    return start + "\n".join(lines) + end
