#!/usr/bin/env python3
"""
Zelita Translations _manifest.json 本地生成脚本

用途：
- 本地预览 _manifest.json 内容（CI 之前手动跑）
- 调试目录结构问题

使用：
    python3 tools/manifest-gen.py

输出：
    在仓库根目录生成 _manifest.json

CI 会自动跑这个脚本的等效逻辑（见 .github/workflows/manifest.yml）。
"""

import json
import hashlib
import os
import datetime
from pathlib import Path


LOCALE_SHORT_TO_MC = {
    'zh_cn': 'zh_cn',
    'zh_tw': 'zh_tw',
    'zh_hk': 'zh_hk',
}


def main():
    files_info = []
    versions = set()

    for root, _, files in os.walk('.'):
        if '.git' in root or '.github' in root:
            continue
        for f in files:
            if not f.endswith('.json') or f == '_manifest.json':
                continue
            path = Path(root) / f
            if path.name in ('README.md', 'CONTRIBUTING.md', 'DEPLOY.md'):
                continue
            parts = path.parts
            if len(parts) < 3 or parts[0] != '.':
                continue
            mc_version = parts[1]
            locale = parts[2]
            mod_id = path.stem
            if not mc_version[0].isdigit():
                continue
            if locale not in LOCALE_SHORT_TO_MC:
                continue

            file_path = str(path).replace('\\', '/').lstrip('./')
            try:
                with open(path, 'rb') as fp:
                    content = fp.read()
                sha256 = hashlib.sha256(content).hexdigest()
                data = json.loads(content.decode('utf-8-sig'))
                entries = data.get('entries', {})
                total = len(entries)
                filled = sum(1 for v in entries.values() if v)
                coverage = round(filled / total, 4) if total > 0 else 0.0
                mtime = datetime.datetime.fromtimestamp(
                    path.stat().st_mtime, tz=datetime.timezone.utc
                ).strftime('%Y-%m-%d')
                files_info.append({
                    'path': file_path,
                    'mc_version': mc_version,
                    'mod_id': mod_id,
                    'locale': locale,
                    'sha256': sha256,
                    'size': len(content),
                    'entries_count': total,
                    'coverage': coverage,
                    'updated_at': mtime,
                })
                versions.add(mc_version)
            except Exception as e:
                print(f"警告：跳过 {path} - {e}")

    files_info.sort(key=lambda x: (x['mc_version'], x['locale'], x['mod_id']))

    manifest = {
        'schema_version': 1,
        'generated_at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'versions': sorted(versions, reverse=True),
        'files': files_info,
    }

    with open('_manifest.json', 'w', encoding='utf-8') as fp:
        json.dump(manifest, fp, ensure_ascii=False, indent=2)

    print(f"✅ _manifest.json 生成完成：{len(files_info)} 个文件，{len(versions)} 个版本")
    print(f"   版本列表：{sorted(versions, reverse=True)}")


if __name__ == '__main__':
    main()
