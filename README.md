# File Integrity Checker (SHA-256)

## Overview

The File Integrity Checker is a Python-based cybersecurity tool that uses the SHA-256 hashing algorithm to detect unauthorized modifications to files. It allows users to register a file, store its hash value, and later verify whether the file has been changed.

## Features

- Generate SHA-256 hashes for files
- Store hashes in a JSON database
- Verify file integrity
- Detect file modifications or corruption
- Color-coded terminal output using Colorama
- Simple menu-driven interface

## Technologies Used

- Python 3
- hashlib
- json
- os
- colorama

## Project Structure

FileIntegrityChecker/
│
├── integrity_checker.py
├── hashes.json
├── test.txt
└── README.md

## Installation

1. Clone the repository
2. Install required package:

pip install colorama

3. Run the program:

python integrity_checker.py

## Usage

### Register a File

1. Select option 1
2. Enter the file path
3. The program generates and stores the SHA-256 hash

### Verify a File

1. Select option 2
2. Enter the file path
3. The program compares the current hash with the stored hash

## Example Output

✓ FILE INTEGRITY VERIFIED
File has NOT been modified.

OR

✗ WARNING!
File has been modified or corrupted.

## Applications

- Cybersecurity monitoring
- File integrity validation
- Detecting unauthorized file changes
- Educational security projects
