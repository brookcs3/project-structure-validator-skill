#!/usr/bin/env python3
"""
Markdown Link Validator

Validates internal links in markdown files to ensure:
- Referenced files exist
- Anchor links point to valid headings
- No broken cross-references
"""

import re
from pathlib import Path
from typing import List, Dict, Tuple


def extract_markdown_links(content: str) -> List[Tuple[str, str]]:
    """Extract all markdown links from content.

    Returns list of (link_text, link_url) tuples.
    """
    # Match [text](url) format
    link_pattern = r'\[([^\]]+)\]\(([^\)]+)\)'
    return re.findall(link_pattern, content)


def extract_headings(content: str) -> List[str]:
    """Extract all headings from markdown content."""
    heading_pattern = r'^#+\s+(.+)$'
    return re.findall(heading_pattern, content, re.MULTILINE)


def heading_to_anchor(heading: str) -> str:
    """Convert heading text to anchor link format."""
    # GitHub-style anchor: lowercase, spaces to hyphens, remove special chars
    anchor = heading.lower()
    anchor = re.sub(r'[^\w\s-]', '', anchor)
    anchor = re.sub(r'\s+', '-', anchor)
    return anchor


def validate_markdown_links(directory: Path) -> Dict[str, List[str]]:
    """Validate all markdown links in directory.

    Returns dict of {file: [broken_links]}.
    """
    md_files = list(directory.rglob('*.md'))
    broken_links = {}

    for md_file in md_files:
        try:
            content = md_file.read_text(encoding='utf-8')
            links = extract_markdown_links(content)
            headings = extract_headings(content)
            file_broken = []

            for link_text, link_url in links:
                # Skip external links (http/https)
                if link_url.startswith(('http://', 'https://', 'mailto:')):
                    continue

                # Handle anchor links (#heading)
                if link_url.startswith('#'):
                    anchor = link_url[1:]  # Remove #
                    # Check if anchor exists in current file
                    valid_anchors = [heading_to_anchor(h) for h in headings]
                    if anchor not in valid_anchors:
                        file_broken.append(f"{link_url} - anchor not found")

                # Handle relative file links
                else:
                    # Split URL from anchor if present
                    if '#' in link_url:
                        file_part, anchor_part = link_url.split('#', 1)
                    else:
                        file_part = link_url
                        anchor_part = None

                    # Resolve relative path
                    target_path = (md_file.parent / file_part).resolve()

                    # Check if file exists
                    if not target_path.exists():
                        file_broken.append(f"{link_url} - file not found")
                    elif anchor_part:
                        # Validate anchor in target file
                        try:
                            target_content = target_path.read_text(encoding='utf-8')
                            target_headings = extract_headings(target_content)
                            valid_anchors = [heading_to_anchor(h)
                                           for h in target_headings]
                            if anchor_part not in valid_anchors:
                                file_broken.append(
                                    f"{link_url} - anchor not found in target"
                                )
                        except Exception as e:
                            file_broken.append(f"{link_url} - error reading target: {e}")

            if file_broken:
                broken_links[str(md_file.relative_to(directory))] = file_broken

        except Exception as e:
            broken_links[str(md_file.relative_to(directory))] = [f"Error: {e}"]

    return broken_links


def generate_link_report(broken_links: Dict[str, List[str]]) -> str:
    """Generate report of broken links."""
    if not broken_links:
        return "✓ All markdown links are valid!"

    report = ["# Broken Markdown Links Report\n"]
    report.append(f"Found broken links in {len(broken_links)} file(s):\n")

    for filepath, links in broken_links.items():
        report.append(f"## {filepath}")
        for link in links:
            report.append(f"- {link}")
        report.append("")

    return "\n".join(report)


def main(target_dir: str = ".") -> Dict:
    """Main link validation function."""
    directory = Path(target_dir).resolve()

    if not directory.exists():
        raise ValueError(f"Directory does not exist: {directory}")

    print(f"Checking markdown links in: {directory}")

    broken_links = validate_markdown_links(directory)
    report = generate_link_report(broken_links)

    print(report)

    return {
        'files_with_broken_links': len(broken_links),
        'total_broken_links': sum(len(links) for links in broken_links.values())
    }


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    main(target)
