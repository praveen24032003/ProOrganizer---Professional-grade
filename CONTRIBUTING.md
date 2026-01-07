# Contributing to File Organizer

First off, thank you for considering contributing to File Organizer! 🎉

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include your OS, Python version, and any relevant details**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and explain which behavior you expected to see instead**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Follow the Python style guide (PEP 8)
* Include comments in your code where necessary
* Update the README.md with details of changes if applicable
* Ensure all tests pass (if tests are present)
* Update documentation for any changed functionality

## Code Style Guidelines

### Python Style Guide

* Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
* Use 4 spaces for indentation
* Use descriptive variable names
* Add docstrings to all functions
* Keep functions focused and single-purpose
* Include type hints where beneficial

### Example Function
```python
def organize_files(directory_path: Path, dry_run: bool = False) -> dict:
    """
    Organize files in the specified directory.
    
    Args:
        directory_path (Path): Path to the directory to organize
        dry_run (bool): If True, only preview changes without moving files
    
    Returns:
        dict: Statistics of files moved per category
    """
    # Implementation here
    pass
```

### Commit Messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* Limit the first line to 72 characters or less
* Reference issues and pull requests liberally after the first line

### Examples:
```
Add support for organizing PDF files
Fix duplicate file handling bug
Update README with new examples
```

## Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/file-organizer.git
   ```
3. Create a branch for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. Make your changes and test thoroughly
5. Commit your changes:
   ```bash
   git commit -m "Add some feature"
   ```
6. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
7. Create a Pull Request

## Testing

Before submitting a pull request:

1. Test on multiple platforms if possible (Windows, macOS, Linux)
2. Test with various file types
3. Test edge cases (empty directories, duplicate files, permission errors)
4. Use the `--dry-run` flag to verify behavior

## Questions?

Feel free to open an issue with your question or reach out to the maintainers.

Thank you for contributing! 🙌
