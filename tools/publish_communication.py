#!/usr/bin/env python3
"""GOV-004 v2: prepare or publish one sanitized communication on GitHub.

No external dependencies. No changes outside the governance repository. Each
publication creates ONE fast-forward commit containing the communication and
chronological index. Refuses to overwrite dirty or divergent repositories.
"""
import argparse
import datetime as dt
import hashlib
import pathlib
import re
import subprocess
import sys
import unicodedata

REPO_ID = 'edatgroup/edain-governance'
START = '<!-- EDAIN-COMMS-START -->'
END = '<!-- EDAIN-COMMS-END -->'
HEADING = '| ID | Fecha UTC | Emisor | Destinatarios | Tipo | Estado | Sustituye | Comunicado |\n|---|---|---|---|---|---|---|---|'
KIND = {'STATUS', 'HANDOFF', 'BLOCKER', 'ACK', 'DECISION'}
SENDER = {f'EDAIN {n:02d}' for n in range(6)}
GIT_TIMEOUT = 25


def die(msg):
    raise RuntimeError(msg)


def git(cwd, *args):
    result = subprocess.run(['git', '-C', str(cwd), *args], capture_output=True,
                            text=True, timeout=GIT_TIMEOUT)
    if result.returncode:
        die(f'git {" ".join(args)} failed: {result.stderr.strip() or result.stdout.strip()}')
    return result.stdout.strip()


def validate_git(repo, require_clean=True):
    root = pathlib.Path(git(repo, 'rev-parse', '--show-toplevel')).resolve()
    if root != repo.resolve():
        die('La ruta debe ser la raíz exacta del repositorio de gobernanza')
    if git(repo, 'branch', '--show-current') != 'main':
        die('Solo se publica desde la rama main')
    remote = git(repo, 'remote', 'get-url', 'origin')
    if not re.fullmatch(r'(https://github\.com/edatgroup/edain-governance(?:\.git)?|git@github\.com:edatgroup/edain-governance(?:\.git)?)', remote):
        die(f'El remoto origin no corresponde a GitHub Governance (URL: {remote})')
    local = git(repo, 'rev-parse', 'HEAD')
    published = git(repo, 'ls-remote', 'origin', 'refs/heads/main').split('\t')[0]
    if not re.fullmatch('[0-9a-f]{40}', published) or local != published:
        die(f'HEAD local {local} != remoto {published}; sincronizar de manera revisada, sin forzar')
    if require_clean and git(repo, 'status', '--porcelain=v1', '--untracked-files=all'):
        die('Gobernanza no está limpia: revisar archivos locales antes de publicar')
    return local


def parse_draft(path):
    raw = path.read_text(encoding='utf-8')
    if len(raw.encode('utf-8')) > 28_000:
        die('Comunicado demasiado largo para el buzón (máximo 28 KB)')
    if '\x00' in raw or '\r' in raw:
        die('El comunicado debe ser UTF-8 normalizado con saltos LF')
    lines = raw.splitlines()
    if not lines or not re.fullmatch(r'# [^\n|<>]{5,120}', lines[0]):
        die('El comunicado debe comenzar con un título H1 de 5–120 caracteres, sin pipes')
    title = lines[0][2:].strip()
    fields = {}
    for line in lines[1:]:
        m = re.fullmatch(r'\*\*(Emisor|Destinatarios|Tipo|Sustituye):\*\*\s*(.+?)\s*', line)
        if m:
            if m.group(1) in fields:
                die(f'Campo duplicado: {m.group(1)}')
            fields[m.group(1)] = m.group(2)
    if set(fields) != {'Emisor', 'Destinatarios', 'Tipo', 'Sustituye'}:
        die('Faltan metadatos del template: Emisor, Destinatarios, Tipo, Sustituye')
    emisor = fields['Emisor']
    kind = fields['Tipo']
    if emisor not in SENDER or kind not in KIND:
        die('Emisor o tipo desconocido')
    if kind == 'DECISION' and emisor != 'EDAIN 00':
        die('Solo EDAIN 00 puede publicar DECISION')
    addrs = [x.strip() for x in fields['Destinatarios'].split(',')]
    if not addrs or (addrs != ['TODOS'] and (any(x not in SENDER for x in addrs) or len(set(addrs)) != len(addrs))):
        die('Destinatarios inválidos; usar EDAIN 00, EDAIN 05 o TODOS')
    supersedes = fields['Sustituye']
    if supersedes != 'NONE' and not re.fullmatch(r'COM-[0-9]{6}', supersedes):
        die('Sustituye debe ser NONE o un ID COM-000001')
    # Strict basic screening, not a secret/PII detector; human public review required.
    block = [r'-----BEGIN [A-Z ]*(?:PRIVATE KEY|CERTIFICATE)',
             r'(?i)\b(?:password|passwd|token|bearer|api[_-]?key|client[_-]?secret)\s*[:=]\s*\S+',
             r'(?i)\b(?:wireguard|wg-quick)\s+(?:privatekey|presharedkey)',
             r'(?i)(?:/home/[^/\s]+/|~/projects/|/mnt/c/|C:\\Users\\)',
             r'(?i)\b(?:10\.(?:\d{1,3}\.){2}\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b']
    for pattern in block:
        if re.search(pattern, raw):
            die('Posible contenido privado o sensible; preparar resumen público revisado')
    if re.search(r'\|', title) or re.search(r'[\[\]<>]', title):
        die('Título incompatible con el índice')
    return raw, title, emisor, addrs, kind, supersedes


def safe_slug(title):
    norm = unicodedata.normalize('NFKD', title)
    norm = ''.join(c for c in norm if not unicodedata.combining(c))
    slug = re.sub(r'[^a-z0-9]+', '-', norm.lower()).strip('-')[:44].rstrip('-')
    return slug or 'comunicado'


def parse_index(text):
    if text.count(START) != 1 or text.count(END) != 1:
        die('Marcadores del índice inexistentes o duplicados')
    matches = re.findall(r'\*\*Último ID:\*\* COM-(\d{6})', text)
    if len(matches) != 1:
        die('Índice sin un único contador de secuencia')
    last = int(matches[0])
    before, tail = text.split(START, 1)
    between, after = tail.split(END, 1)
    if HEADING not in between:
        die('Encabezado de tabla no reconocido; no sobrescribir índice manualmente')
    rows = [x for x in between.splitlines() if x.startswith('| COM-')]
    if (rows and int(rows[0].split('|')[1].strip()[4:]) != last) or (not rows and last != 0):
        die('El contador y el primer registro del índice no coinciden')
    if len({x.split('|')[1].strip() for x in rows}) != len(rows):
        die('IDs duplicados en el índice')
    return last, rows, before, after


def build(index, draft, now):
    raw, title, emisor, dest, kind, supersedes = draft
    last, rows, before, after = parse_index(index)
    if last >= 999999:
        die('Secuencia agotada')
    id_ = f'COM-{last+1:06d}'
    if supersedes != 'NONE':
        matched = [i for i, row in enumerate(rows) if f'| {supersedes} |' in row]
        if len(matched) != 1:
            die('El ID Sustituye no existe en el buzón actual')
        cols = [x.strip() for x in rows[matched[0]].split('|')][1:-1]
        if cols[5] != 'ACTIVE':
            die('El comunicado indicado ya está sustituido')
        if emisor != 'EDAIN 00' and cols[2] != emisor:
            die('Solo el emisor original o EDAIN 00 pueden sustituir un comunicado')
        if emisor != 'EDAIN 00' and cols[4] == 'DECISION':
            die('No se puede sustituir una decisión de Control Central')
        rows[matched[0]] = rows[matched[0]].replace('| ACTIVE |', '| SUPERSEDED |', 1)
    stamp = now.strftime('%Y-%m-%dT%H%M%SZ')
    path = f'communications/{now:%Y/%m}/{id_}_{stamp}_{emisor.replace(" ", "")}_{safe_slug(title)}.md'
    if '|' in raw.splitlines()[0]:
        die('Título no apto para tabla')
    content = (f'<!-- GOV-004 v2 · ID y fecha asignados por publicador -->\n'
               f'**ID:** {id_}\n**Publicado UTC:** {now:%Y-%m-%dT%H:%M:%SZ}\n'
               f'**Estado al publicarse:** ACTIVE (consultar índice para estado actual)\n\n'+raw.rstrip()+'\n')
    row = f'| {id_} | {now:%Y-%m-%dT%H:%M:%SZ} | {emisor} | {", ".join(dest)} | {kind} | ACTIVE | {supersedes} | [{title}]({path}) |'
    rows.insert(0, row)
    replacement = f'{START}\n{HEADING}\n' + ('\n'.join(rows)+'\n' if rows else '') + END
    out = before.replace(f'**Último ID:** COM-{last:06d}', f'**Último ID:** {id_}')+replacement+after
    return id_, path, content, out


def main():
    p = argparse.ArgumentParser(description='GOV-004 v2 — publicar un comunicado (GitHub main)')
    p.add_argument('action', choices=['plan','publish','verify-final'])
    p.add_argument('--repo', type=pathlib.Path, default=pathlib.Path.cwd())
    p.add_argument('--draft', type=pathlib.Path, help='Markdown del emisor para plan o publish')
    p.add_argument('--confirm-publish', action='store_true')
    a = p.parse_args()
    repo = a.repo.resolve()
    if a.action == 'verify-final':
        head = validate_git(repo)
        subject = git(repo, 'log', '-1', '--format=%s')
        index = (repo/'COMMUNICATIONS_INDEX.md').read_text(encoding='utf-8')
        last, rows, _, _ = parse_index(index)
        if not subject.startswith(f'comms: COM-{last:06d} ') or not rows:
            die('Último commit no corresponde al último comunicado del índice')
        print(f'VERIFY_FINAL PASS · GitHub main = local HEAD = {head} · último comunicado COM-{last:06d}')
        return
    if not a.draft or not a.draft.is_file():
        die('--draft debe apuntar a un archivo Markdown existente')
    head = validate_git(repo)
    indexpath = repo/'COMMUNICATIONS_INDEX.md'
    index = indexpath.read_text(encoding='utf-8')
    draft = parse_draft(a.draft)
    now = dt.datetime.now(dt.timezone.utc)
    id_, filepath, content, newindex = build(index, draft, now)
    print(f'BASE HEAD: {head}\nID propuesto: {id_}\nArchivo: {filepath}')
    print(f'Destinatarios: {", ".join(draft[3])}; tipo: {draft[4]}; reemplaza: {draft[5]}')
    print(f'SHA-256 del draft: {hashlib.sha256(draft[0].encode()).hexdigest()}')
    print('REVISIÓN HUMANA OBLIGATORIA: contenido PUBLICO, libre de secretos y detalles privados.')
    if a.action == 'plan':
        print('PLAN PASS · sin escrituras, commits ni push')
        return
    if not a.confirm_publish:
        die('Falta --confirm-publish (primero ejecutar plan y revisar el Markdown)')
    output = repo/ filepath
    if output.exists() or output.is_symlink():
        die('El destino del comunicado ya existe')
    if any(x.is_symlink() for x in [repo/'communications', output.parent, indexpath]):
        die('Rutas simbólicas no autorizadas')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(content, encoding='utf-8')
    indexpath.write_text(newindex, encoding='utf-8')
    try:
        git(repo, 'add', '--', filepath, 'COMMUNICATIONS_INDEX.md')
        staged = set(git(repo, 'diff', '--cached', '--name-only').splitlines())
        if staged != {filepath, 'COMMUNICATIONS_INDEX.md'}:
            die(f'Cambios staged inesperados: {sorted(staged)}')
        git(repo, 'diff', '--cached', '--check')
        git(repo, 'commit', '-m', f'comms: {id_} {draft[2]} {draft[4]}')
        post = git(repo, 'rev-parse', 'HEAD')
        git(repo, 'push', 'origin', 'HEAD:refs/heads/main')
    except Exception:
        print('PUBLISH FAIL: revisar estado local; NO usar push --force, reset, clean o rebase automático', file=sys.stderr)
        raise
    print(f'PUBLISH PASS · ID={id_} · git={post} · archivo={filepath}')
    print('Ejecutar verify-final para comprobar SHA remoto y estado limpio.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, RuntimeError, subprocess.TimeoutExpired, UnicodeError) as exc:
        sys.exit(f'ERROR: {exc}')
