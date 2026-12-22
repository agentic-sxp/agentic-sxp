"""Accessible, reflowable views of the guide's illustrations and tables."""
import re


def edges(line):
    """Turn one source path into labelled edges without implying temporal order."""
    parts = [term.strip() for term in line.split("→")]
    if len(parts) == 1:
        return [(parts[0], "requires", "the following sequence")]
    if len(parts) == 2:
        return [(parts[0], "action", parts[1])]
    if parts[0] == "approval-review":
        return [(parts[0], "requires", parts[1]), *edges("→".join(parts[1:]))]
    if parts[0] == "check-source":
        return [(parts[0], "then", parts[1]), (parts[1], "complete when", parts[2])]
    if len(parts) == 5 and parts[3] == "owns":
        return [tuple(parts[:3]), tuple(parts[2:])]
    if len(parts) == 5 and parts[1] in ("may decide", "may not decide"):
        return [(parts[0], parts[1], f"{parts[2]} on {parts[3]} within {parts[4]}")]
    if len(parts) != 3:
        raise ValueError(f"Unrecognized relationship: {line}")
    return [tuple(parts)]


def relationship(match):
    alt, source, transcript = match.groups()
    rows = []
    paths = transcript.strip().splitlines()
    if source.startswith("diagrams/relationship-"):
        # Blank lines separate paths. Short visual lines fit GitHub on phones.
        paths = [" ".join(path.split()) for path in transcript.strip().split("\n\n")]
    for line in paths:
        period, separator, remainder = line.partition(":")
        if separator:
            rows.append(f'<p>{period}</p>')
            line = remainder
        for subject, verb, target in edges(line):
            rows.append(f'<div><b>{subject}</b><span>{verb}</span><b>{target}</b></div>')
    return (f'<figure class="map"><figcaption>{alt}</figcaption>'
            f'{"".join(rows)}<a href="{source}">Original vector diagram ↗</a>'
            f'<details><summary>Plain text diagram</summary>'
            f'<pre><code>{transcript}</code></pre></details></figure>')


def label_cells(match):
    table = match.group()
    headings = re.findall(r'<th>(.*?)</th>', table)
    # Keep the authored eligibility source compact; expand it for the published view.
    if headings == ["EADR", "Eligibility and reason"]:
        rows = re.findall(r'<tr>\s*<td>([YN]{4})</td>\s*<td>(.*?)</td>\s*</tr>', table)
        expanded = ['<table class="matrix"><thead><tr><th>E</th><th>A</th><th>D</th><th>R</th><th>Eligibility</th><th>Failed conditions</th></tr></thead><tbody>']
        for bits, result in rows:
            eligibility, reason = result.split(' · ', 1)
            expanded.append('<tr>' + ''.join(f'<td data-label="{name}">{bit}</td>' for name, bit in zip(('E', 'A', 'D', 'R'), bits)) + f'<td data-label="Eligibility">{eligibility}</td><td data-label="Failed conditions">{reason}</td></tr>')
        return ''.join(expanded) + '</tbody></table>'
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
    if 'class="language-ebnf"' in start:
        # Keep each quoted keyword intact without changing the text copied by readers.
        source = re.sub(r'&quot;[a-z]+(?:-[a-z]+)+&quot;', r'<span class="literal">\g<0></span>', source)
    lines = [f'<span>{line}</span>' if line else '' for line in source.split("\n")]
    return start + "\n".join(lines) + end
