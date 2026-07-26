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
    root_dir = Path('.').resolve()

    files_info = []
    versions = set()

    for root, dirs, files in os.walk('.'):
        # 跳过 .git 和 .github 目录
        dirs[:] = [d for d in dirs if d not in ('.git', '.github')]
        for f in files:
            if not f.endswith('.json') or f == '_manifest.json':
                continue
            abs_path = Path(root) / f
            # 用 os.path.relpath 计算相对路径，跨平台兼容
            # （Windows 下 Path.relative_to 要求双方都是绝对或都是相对）
            rel_path_str = os.path.relpath(str(abs_path), str(root_dir))
            rel_path = Path(rel_path_str)
            parts = rel_path.parts
            # 期望路径：{mc_version}/{locale}/{mod_id}.json
            if len(parts) < 3:
                continue
            mc_version = parts[0]
            locale = parts[1]
            mod_id = rel_path.stem
            # MC 版本目录必须以数字开头
            if not mc_version[0].isdigit():
                continue
            if locale not in LOCALE_SHORT_TO_MC:
                continue

            file_path = str(rel_path).replace('\\', '/')
            try:
                with open(abs_path, 'rb') as fp:
                    content = fp.read()
                sha256 = hashlib.sha256(content).hexdigest()
                data = json.loads(content.decode('utf-8-sig'))
                entries = data.get('entries', {})
                total = len(entries)
                filled = sum(1 for v in entries.values() if v)
                coverage = round(filled / total, 4) if total > 0 else 0.0
                mtime = datetime.datetime.fromtimestamp(
                    abs_path.stat().st_mtime, tz=datetime.timezone.utc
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
                print(f"警告：跳过 {rel_path} - {e}")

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
