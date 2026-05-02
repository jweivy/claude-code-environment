# NotebookLM CLI Quick Reference

Commands verified against nlm v0.5.16. If commands fail, run `nlm <command> --help` to check current syntax.

**Windows note:** All `nlm` commands must be prefixed with `PYTHONIOENCODING=utf-8` on Windows to avoid Unicode crashes (cp1252 can't render rich console checkmarks).

## Auth
nlm login                                    # Re-authenticate (browser cookie extraction)
nlm doctor                                   # Diagnose issues

## Notebooks
nlm notebook list                            # List all notebooks
nlm notebook create "<title>"                # Create new notebook

## Sources
nlm source list --notebook-id <ID>           # List sources in notebook
nlm source add --notebook-id <ID> --url "<url>"    # Add URL
nlm source add --notebook-id <ID> --file "<path>"  # Add local file

## Research
nlm research start "<query>" --mode deep --notebook-id <ID>   # Deep research (~5min, ~40 sources)
nlm research start "<query>" --mode fast --notebook-id <ID>   # Fast research (~30s, ~10 sources)
nlm research status <notebook-id>             # Check research progress (notebook ID required)
nlm research import <notebook-id> <task-id>  # Import discovered sources (positional args, not flags)

## Audio
nlm audio create <notebook-id> --format deep_dive --length long    # 20-30 min deep dive
nlm audio create <notebook-id> --format deep_dive --length long --focus "<topic>"  # Focused
# Formats: deep_dive, brief, critique, debate
# Lengths: short, default, long

## Quiz & Flashcards
nlm quiz create <notebook-id> --count 10 --difficulty 3 --confirm
nlm flashcards create <notebook-id> --difficulty medium --confirm
# Difficulty (quiz): 1-5
# Difficulty (flashcards): easy, medium, hard

## Downloads
nlm download audio <notebook-id> "<output-path>"
nlm download video <notebook-id> "<output-path>"
nlm download quiz <notebook-id> "<output-path>"
nlm download flashcards <notebook-id> "<output-path>"
nlm download mind-map <notebook-id> "<output-path>"
nlm download infographic <notebook-id> "<output-path>"
nlm download report <notebook-id> "<output-path>"
