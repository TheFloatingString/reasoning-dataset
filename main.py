import json
import os
from pathlib import Path


def create_single_line_of_jsonl(file_contents, category, repository):
    dict_ = {
        "system_prompt": "You are a GitHub code assistant that reviews pull requests. Given the following added file, generate a unit test for every possible function and flow condition such that you cover every if/else block. Subsequently make your best guess at what the output of each unit test will be. Do not modify or alter the code, just determine what the output of each unit test is.",
        "user_message": file_contents,
        "category": category,
        "repository": repository
    }
    return dict_


def main():
    output_file = "dataset.jsonl"
    folders = ["indentation", "undefined_variables"]

    with open(output_file, "w", encoding="utf-8") as f:
        for folder in folders:
            folder_path = Path(folder)
            if not folder_path.exists():
                print(f"Warning: {folder} does not exist, skipping...")
                continue

            # Recursively find all .py files
            for file_path in folder_path.rglob("*.py"):
                # Extract category and repository from path
                # e.g., indentation/django/0.py -> category=indentation, repository=django
                parts = file_path.parts
                category = parts[0]
                repository = parts[1] if len(parts) > 1 else None

                # Read file contents
                with open(file_path, "r", encoding="utf-8") as code_file:
                    file_contents = code_file.read()

                # Create JSONL entry
                entry = create_single_line_of_jsonl(file_contents, category, repository)

                # Write to JSONL file
                f.write(json.dumps(entry) + "\n")
                print(f"Processed: {file_path}")

    print(f"\nDataset exported to {output_file}")


if __name__ == "__main__":
    main()
