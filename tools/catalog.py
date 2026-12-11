"""Rebuild the two frozen datasets offline and publish deterministic discovery files."""
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from urllib.parse import quote
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
REPO = 'https://github.com/Daothecreator/Deep-Black'
RAW = 'https://raw.githubusercontent.com/Daothecreator/Deep-Black/main/'
OUT = Path('catalog')
OUTPUTS = {'files.json', 'dataset.jsonld', 'checks.json', 'README.md'}
PENT = 'Pentagon_FY2026_Full_Spectrum_Forensic_Audit_Package.zip'
DOW = 'dow_fy2026_audit_complete.zip'


def require(ok, label):
    if not ok:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(folder, script):
    shutil.copyfile(script, folder / script)
    subprocess.run([sys.executable, '-I', script], cwd=folder, check=True,
                   env={k: v for k, v in os.environ.items() if k != 'DOW_AUDIT_PG_DSN'})


def check_db(path):
    with sqlite3.connect(path.resolve().as_uri() + '?immutable=1', uri=True) as db:
        require(db.execute('pragma integrity_check').fetchall() == [('ok',)], path)
    db.close()


def replay(tmp):
    pent = tmp / 'pentagon'
    pent.mkdir()
    warnings = []
    with ZipFile(PENT) as z:
        require(z.testzip() is None, PENT)
        for line in z.read('SHA256SUMS.txt').decode().splitlines():
            digest, name = line.split('  ', 1)
            if name not in z.namelist() or sha(z.read(name)) != digest:
                require(name in {'pentagon_fy2026_forensic_worm.db' + x
                                 for x in ('', '-wal', '-shm')}, name)
                warnings.append([name, 'absent' if name not in z.namelist() else 'digest mismatch'])
        for name in z.namelist():
            require(Path(name).name == name, name)
            if name.endswith(('.csv', '.md')):
                (pent / name).write_bytes(z.read(name))
        run(pent, 'run_cross_audit_and_verify.py')
        tables = sorted(pent.glob('*.csv'))
        require(len(tables) == 11, 'Pentagon table count')
        for p in tables:
            require(p.read_bytes() == z.read(p.name), p)
        check_db(pent / 'pentagon_fy2026_forensic_worm.db')

    dow = tmp / 'dow'
    raw = dow / 'dow_fy2026_raw_sources'
    raw.mkdir(parents=True)
    for p in Path('.').glob('usaspending_097_*.json'):
        shutil.copy(p, raw)
    require(len(list(raw.iterdir())) == 4, 'USAspending snapshots')
    shutil.copy('dow_fy2026_audit_sqlite_schema.sql', dow)
    run(dow, 'build_11_tables_from_primary_sources.py')
    with ZipFile(DOW) as z:
        require(z.testzip() is None, DOW)
        files = sorted((dow / 'data').glob('*.csv'))
        require(len(files) == 11, 'DoW table count')
        for p in files:
            require(p.read_bytes() == Path(p.name).read_bytes() ==
                    z.read('dow_fy2026_audit/data/' + p.name), p)
    run(dow, 'load_and_audit_11_tables.py')
    out = dow / 'reconciled_output'
    report = json.loads((out / 'reconciliation_summary.json').read_bytes())
    baseline = json.loads(Path('reconciliation_summary.json').read_bytes())
    for key in ('status', 'table_row_counts', 'exact_decimal_reconciliation', 'component_opinion_distribution'):
        require(report[key] == baseline[key], key)
    view = 'vw_09_master_cross_table_reconciliation.csv'
    require((out / view).read_bytes() == Path(view).read_bytes(), view)
    return dict(pentagon_manifest_exceptions=warnings, pentagon_csv_matches=11,
                dow_csv_matches=11, dow_rows=report['table_row_counts'],
                dow_edges=report['dag_verification']['edge_count'],
                dow_nodes=report['dag_verification']['topological_node_count'],
                dow_reconciliation_matches=True)


def dump(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf8')


def main():
    paths = subprocess.check_output(['git', 'ls-files', '-z']).decode().split('\0')[:-1]
    records = {}
    for name in paths:
        p = Path(name)
        if p.parent == OUT and p.name in OUTPUTS:
            continue
        require(p.is_file() and not p.is_symlink(), name)
        data = p.read_bytes()
        row = dict(path=name, bytes=len(data), sha256=sha(data), url=RAW + quote(name))
        if p.suffix in ('.json', '.jsonld'):
            json.loads(data)
        elif p.suffix == '.jsonl':
            row['records'] = sum(1 for line in data.splitlines() if json.loads(line) is not None)
        elif p.suffix == '.csv':
            with p.open(encoding='utf-8-sig', newline='') as f:
                reader = csv.reader(f, strict=True)
                row['columns'] = next(reader)
                row['records'] = sum(1 for _ in reader)
        elif p.suffix in ('.sqlite', '.db'):
            check_db(p)
        records[name] = row
    index = json.loads(Path('INDEX.json').read_bytes())
    lines = ['# Deep Black source concordance', '',
             'Each number links the historical record to the current checkout. Item 20 documents an extraction gap.',
             '', 'ID | Research domain | Source | Analysis | Text', '---|---|---|---|---']
    for item in index['files']:
        n = item['index']
        name = item['filename']
        dossier, mirror = [Path(item[k]).name for k in ('dossier_path', 'full_text_mirror_path')]
        for key in (dossier, mirror):
            records[key]['corpus_id'] = n
        if n != 20:
            require(records[name]['sha256'] == item['sha256'], name)
            records[name]['corpus_id'] = n
            require(hashlib.sha3_256(Path(name).read_bytes()).hexdigest() == item['sha3_256'], name)
        src = 'Historical gap' if n == 20 else f'[Original](../{quote(name)})'
        lines.append(f"{n:02} | {item['decision_domain']} | {src} | [Dossier](../{dossier}) | [Mirror](../{mirror})")
    with tempfile.TemporaryDirectory() as folder:
        checks = replay(Path(folder))
    OUT.mkdir(exist_ok=True)
    dump('files.json', list(records.values()))
    dump('checks.json', checks)
    (OUT / 'README.md').write_text('\n'.join(lines) + '\n', encoding='utf8')
    dump('dataset.jsonld', {
        '@context': 'https://schema.org', '@type': 'Dataset', 'name': 'Deep Black',
        'url': REPO, 'identifier': 'https://github.com/Daothecreator/Deep-Black',
        'description': 'Governance, financial infrastructure and oversight dossiers with page-level references, structured relationships and two reproducible FY2026 Agency 097 audit datasets.',
        'creator': {'@type': 'Person', 'name': 'Davyd Kochuhur', 'alternateName': 'Zero Azimuth',
                    '@id': 'https://orcid.org/0009-0001-2102-3821'},
        'license': REPO + '/blob/main/LICENSE', 'inLanguage': ['en', 'ru'],
        'keywords': ['public finance', 'oversight', 'clearing', 'corporate governance', 'biosecurity governance', 'audit reconciliation'],
        'distribution': [{'@type': 'DataDownload', 'name': path, 'contentUrl': RAW + quote(path),
                          'encodingFormat': mime} for path, mime in [
                              ('catalog/files.json', 'application/json'), ('catalog/checks.json', 'application/json'),
                              ('corpus_triplets.jsonl', 'application/x-ndjson'), ('followthemoney_entities.jsonl', 'application/x-ndjson'),
                              (DOW, 'application/zip'), (PENT, 'application/zip')]]})
    print(len(records), 'tracked inputs checked')


if __name__ == '__main__':
    main()
