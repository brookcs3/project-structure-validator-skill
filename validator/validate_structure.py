#!/usr/bin/env python3
"""
Project Structure Validator

Analyzes directory structures for:
- File organization and naming conventions
- Duplicate files (by content hash)
- Folder structure patterns
- File completeness
"""

import os
import hashlib
import json
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Set, Tuple


def calculate_file_hash(filepath: Path) -> str:
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        return f"ERROR: {str(e)}"


def find_duplicates(directory: Path) -> Dict[str, List[Path]]:
    """Find duplicate files by content hash."""
    hash_map = defaultdict(list)

    for filepath in directory.rglob('*'):
        if filepath.is_file():
            file_hash = calculate_file_hash(filepath)
            if not file_hash.startswith("ERROR"):
                hash_map[file_hash].append(filepath)

    # Return only hashes with duplicates
    return {h: files for h, files in hash_map.items() if len(files) > 1}


def analyze_folder_structure(directory: Path) -> Dict[str, any]:
    """Analyze folder organization and return statistics."""
    stats = {
        'total_files': 0,
        'total_dirs': 0,
        'file_types': defaultdict(int),
        'depth_distribution': defaultdict(int),
        'largest_files': [],
        'naming_issues': []
    }

    for item in directory.rglob('*'):
        rel_path = item.relative_to(directory)
        depth = len(rel_path.parts)

        if item.is_file():
            stats['total_files'] += 1
            suffix = item.suffix.lower() or 'no_extension'
            stats['file_types'][suffix] += 1
            stats['depth_distribution'][depth] += 1

            # Track large files
            size = item.stat().st_size
            stats['largest_files'].append((item, size))

            # Check for naming issues
            if ' ' in item.name and item.suffix in ['.txt', '.md']:
                stats['naming_issues'].append(str(rel_path))

        elif item.is_dir():
            stats['total_dirs'] += 1

    # Keep only top 10 largest files
    stats['largest_files'] = sorted(stats['largest_files'],
                                   key=lambda x: x[1],
                                   reverse=True)[:10]

    return stats


def detect_project_type(directory: Path) -> str:
    """Attempt to detect project type based on structure."""
    files = list(directory.rglob('*'))
    file_names = {f.name.lower() for f in files if f.is_file()}
    dir_names = {d.name.lower() for d in files if d.is_dir()}

    # Check for course materials
    course_indicators = ['week', 'module', 'exploration', 'activity', 'assignment']
    if any(indicator in ' '.join(dir_names).lower() for indicator in course_indicators):
        return 'Course Materials'

    # Check for software project
    if 'package.json' in file_names or 'requirements.txt' in file_names:
        return 'Software Project'

    # Check for documentation
    if len([f for f in file_names if f.endswith('.md')]) > 5:
        return 'Documentation Project'

    return 'Generic Directory Structure'


def generate_report(directory: Path, duplicates: Dict, stats: Dict,
                   project_type: str) -> str:
    """Generate a comprehensive validation report."""
    report = []
    report.append("# Project Structure Validation Report")
    report.append(f"\n**Directory:** `{directory}`")
    report.append(f"**Project Type:** {project_type}")
    report.append(f"**Generated:** {Path.cwd()}")
    report.append("\n---\n")

    # Summary
    report.append("## Summary")
    report.append(f"- **Total Files:** {stats['total_files']}")
    report.append(f"- **Total Directories:** {stats['total_dirs']}")
    report.append(f"- **Duplicate Files Found:** {len(duplicates)}")
    report.append(f"- **Naming Issues:** {len(stats['naming_issues'])}")
    report.append("")

    # File type distribution
    report.append("## File Type Distribution")
    for ftype, count in sorted(stats['file_types'].items(),
                               key=lambda x: x[1],
                               reverse=True):
        report.append(f"- `{ftype}`: {count} files")
    report.append("")

    # Duplicates
    if duplicates:
        report.append("## Duplicate Files")
        report.append(f"\nFound {len(duplicates)} sets of duplicate files:\n")
        for i, (hash_val, files) in enumerate(duplicates.items(), 1):
            report.append(f"### Duplicate Set {i}")
            report.append(f"**Hash:** `{hash_val[:16]}...`")
            for f in files:
                size = f.stat().st_size
                report.append(f"- `{f.relative_to(directory)}` ({size:,} bytes)")
            report.append("")
    else:
        report.append("## Duplicate Files")
        report.append("\n✓ No duplicate files detected\n")

    # Naming issues
    if stats['naming_issues']:
        report.append("## Naming Issues")
        report.append("\nFiles with spaces in names:\n")
        for issue in stats['naming_issues']:
            report.append(f"- `{issue}`")
        report.append("")

    # Largest files
    report.append("## Largest Files")
    for filepath, size in stats['largest_files']:
        size_mb = size / (1024 * 1024)
        report.append(f"- `{filepath.relative_to(directory)}` - {size_mb:.2f} MB")
    report.append("")

    # Depth distribution
    report.append("## Directory Depth Distribution")
    for depth, count in sorted(stats['depth_distribution'].items()):
        report.append(f"- Level {depth}: {count} files")
    report.append("")

    return "\n".join(report)


def main(target_dir: str = ".") -> Dict:
    """Main validation function."""
    directory = Path(target_dir).resolve()

    if not directory.exists():
        raise ValueError(f"Directory does not exist: {directory}")

    print(f"Validating: {directory}")
    print("Analyzing structure...")

    # Run validations
    duplicates = find_duplicates(directory)
    stats = analyze_folder_structure(directory)
    project_type = detect_project_type(directory)

    # Generate report
    report = generate_report(directory, duplicates, stats, project_type)

    # Save report
    report_path = directory / f"validation-report-{directory.name}.md"
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(report)

    print(f"\n✓ Validation complete!")
    print(f"Report saved to: {report_path}")

    return {
        'duplicates': len(duplicates),
        'total_files': stats['total_files'],
        'naming_issues': len(stats['naming_issues']),
        'report_path': str(report_path)
    }


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    main(target)
