import datetime


def format_timestamp(ts):
    if ts:
        return ts.strftime('%Y-%m-%d %H:%M')
    return 'unknown date'


def generate_html(entries, title=None):
    if title is None:
        title = 'Multi-Agent System Timeline'
    total = len(entries)
    with_date = sum(1 for e in entries if e[chr(34)+chr(116)+chr(105)+chr(109)+chr(101)+chr(115)+chr(116)+chr(97)+chr(109)+chr(112)+chr(34)])
    agent_set = set()
    for e in entries:
        agent_set.update(e.get('agent_refs',[]))
    stats = f"<p><strong>{total}</strong> entries, <strong>{with_date}</strong> dated</p>"
    items = []
    for e in entries:
        ts = format_timestamp(e.get('timestamp'))
        title_text = e.get('title', 'untitled')
        preview = (e.get('preview') or '')[:200]
        agents = ', '.join(e.get('agent_refs',[]))
        item = f'<div><h2>{title_text}</h2><p><em>{ts}</em></p><p>{preview}</p><p>Agents: {agents}</p></div>'
        items.append(item)
    body = chr(10).join(items)
    return f"<html><body><h1>{title}</h1>{stats}{body}</body></html>"


def generate_markdown(entries):
    lines = ["# Timeline Report", ""]
    for e in entries:
        ts = format_timestamp(e.get('timestamp'))
        title_text = e.get('title', 'untitled')
        agents = ', '.join(e.get('agent_refs',[]))
        lines.append(f'## {title_text}')
        lines.append(f'- Date: {ts}')
        lines.append(f'- Agents: {agents}')
        preview = e.get('preview', '')
        if preview:
            lines.append(f"- {preview[:200]}")
        lines.append("")
    return chr(10).join(lines)
