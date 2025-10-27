# Common Project Organization Patterns

This reference provides common folder organization patterns for different project types.

## Course Materials

### Weekly Organization
```
CourseFolder/
├── Week1/
│   ├── Explorations/
│   ├── Lectures/
│   ├── Assignments/
│   └── Resources/
├── Week2/
│   └── ...
└── Materials/
    ├── Syllabus.pdf
    └── References/
```

### Module Organization
```
CourseFolder/
├── Module1/
│   ├── P-Readings/
│   ├── P-Explorations/
│   ├── P-Lectures/
│   └── P-Mse/  (Module Summary Exercises)
│       ├── P-Mse-Question.txt
│       └── P-Mse-Answers.txt
└── Module2/
    └── ...
```

### Best Practices
- Separate content types (readings, videos, assignments) into subdirectories
- Use consistent naming conventions across all modules/weeks
- Pair transcripts with video/audio files in dedicated subdirectories
- Keep assignment files in dedicated folders

## Software Projects

### Basic Project Structure
```
ProjectFolder/
├── src/           # Source code
├── tests/         # Test files
├── docs/          # Documentation
├── assets/        # Static resources
├── config/        # Configuration files
├── scripts/       # Build/utility scripts
└── README.md
```

### Monorepo Structure
```
Monorepo/
├── packages/
│   ├── package-a/
│   ├── package-b/
│   └── package-c/
├── apps/
│   ├── web/
│   └── mobile/
└── tools/
```

## Documentation Projects

### Standard Docs Structure
```
DocsFolder/
├── guides/
│   ├── getting-started/
│   ├── tutorials/
│   └── how-to/
├── reference/
│   ├── api/
│   └── cli/
├── assets/
│   └── images/
└── README.md
```

## Naming Conventions

### File Naming Best Practices
- Use hyphens or underscores, not spaces: `my-file.md` or `my_file.md`
- Be descriptive but concise: `user-authentication.md` not `stuff.md`
- Use consistent casing: either `PascalCase`, `camelCase`, or `kebab-case`
- Include metadata in filename when helpful: `2024-10-report.md`

### Directory Naming
- Keep directory names short and lowercase
- Use plurals for collections: `docs/`, `tests/`, `assets/`
- Use clear hierarchies: `src/components/` not `src/comp/`

## Organization Red Flags

Signs of poor organization:
- All files at root level (no subdirectories for large projects)
- Inconsistent naming (mix of spaces, cases, conventions)
- Duplicate files with similar names (`file.txt`, `file-copy.txt`, `file-final.txt`)
- Deep nesting (>5 levels) without good reason
- Generic names (`stuff/`, `misc/`, `temp/`)
- Mixed concerns (source code mixed with documentation mixed with assets)

## Completeness Checks

### Course Materials Completeness
Each week/module should typically contain:
- [ ] Exploration materials
- [ ] Lecture notes or transcripts
- [ ] Assignments or activities
- [ ] Resources or references
- [ ] README or overview file

### Software Project Completeness
Each project should typically contain:
- [ ] README.md with project description
- [ ] Source code in organized directories
- [ ] Configuration files (package.json, requirements.txt, etc.)
- [ ] License file
- [ ] .gitignore file
- [ ] Documentation (inline or separate docs/)

### Documentation Project Completeness
Each documentation project should contain:
- [ ] Index or README
- [ ] Clear navigation structure
- [ ] Consistent formatting
- [ ] Table of contents for long documents
- [ ] Examples and code samples (if applicable)
