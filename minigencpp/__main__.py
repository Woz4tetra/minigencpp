#!/usr/bin/env python3
"""
Command-line interface for minigencpp.
"""

import sys
import os
from .generator import generate_messages, generate_services


def main():
    """Main CLI entry point."""
    if len(sys.argv) != 3:
        print("Usage: minigencpp <root_directory> <output_include_directory>")
        print()
        print("Generates miniroscpp-compatible C++ headers from ROS message files.")
        print()
        print("Arguments:")
        print("  root_directory           Directory containing .msg and .srv files")
        print("  output_include_directory Directory where generated headers will be saved")
        sys.exit(1)

    root_directory = sys.argv[1]
    output_directory = sys.argv[2]

    if not os.path.exists(root_directory):
        print(f"Error: Root directory '{root_directory}' does not exist")
        sys.exit(1)

    generate_messages(root_directory, output_directory)
    generate_services(root_directory, output_directory)


if __name__ == "__main__":
    main()
