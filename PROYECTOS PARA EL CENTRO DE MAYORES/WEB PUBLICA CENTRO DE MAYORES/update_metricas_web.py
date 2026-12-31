# -*- coding: utf-8 -*-
import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXTS = ('.html', '.gs', '.json', '.js', '.css')
SKIP_NAMES = {'metricas_web.json'}

def main():
    total_lines = 0
    files_info = []
    for root, dirs, files in os.walk(BASE_DIR):
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        for fn in sorted(files):
            if fn in SKIP_NAMES or not fn.lower().endswith(EXTS):
                continue
            path = os.path.join(root, fn)
            rel = os.path.relpath(path, BASE_DIR).replace('\\', '/')
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    n = sum(1 for _ in f)
            except Exception:
                continue
            total_lines += n
            files_info.append({'archivo': rel, 'lineas': n})

    out_dir = os.path.join(BASE_DIR, 'datos')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'metricas_web.json')
    payload = {
        'updatedAt': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'totalLineas': total_lines,
        'totalArchivos': len(files_info),
        'archivos': sorted(files_info, key=lambda x: -x['lineas'])
    }
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"OK metricas_web.json: {total_lines} lineas en {len(files_info)} archivos")

if __name__ == '__main__':
    main()
