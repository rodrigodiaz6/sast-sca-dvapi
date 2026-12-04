#!/usr/bin/env python3
"""Uso: python contar_incidencias.py sonarqube_issues.csv sonarqube_issuesSec.csv sonarqube_issuesA2.csv"""
import csv, sys, collections as C
TERCEROS = ('moment.js', 'theme.css', 'Cert-Generator')
for f in sys.argv[1:]:
    rows = list(csv.DictReader(open(f, encoding='utf-8-sig')))
    propio = [r for r in rows if not any(t in r['component'] for t in TERCEROS)]
    print(f, '->', len(rows), 'incidencias')
    print('  tipo      :', dict(C.Counter(r['type'] for r in rows)))
    print('  severidad :', dict(C.Counter(r['severity'] for r in rows)))
    print('  codigo propio:', len(propio), '| terceros:', len(rows) - len(propio))
    print('  reglas (top):', C.Counter(r['rule'] for r in rows).most_common(6))
