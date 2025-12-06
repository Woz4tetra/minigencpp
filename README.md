# minigencpp

Mini ROS C++ Message Generator - A lightweight tool for generating miniroscpp-compatible C++ headers from ROS message files.

## Overview

`minigencpp` is a Python library and command-line tool that parses ROS `.msg` and `.srv` files and generates corresponding C++ header files compatible with the miniroscpp library. It handles:

- Message field parsing and type conversion
- MD5 hash generation for message definitions
- Service request/response message generation
- Dependency resolution between messages
- Template-based C++ code generation with proper allocator support

## Installation

### From PyPI (once published)

```bash
pip install minigencpp
```

### From source

```bash
git clone https://github.com/Woz4tetra/minigencpp.git
cd minigencpp
pip install -e .
```

Or install directly:

```bash
pip install .
```

## Usage

### Command Line

After installation, you can use the `minigencpp` command:

```bash
minigencpp <root_directory> <output_include_directory>
```

**Arguments:**
- `root_directory`: Directory containing `.msg` and `.srv` files (searched recursively)
- `output_include_directory`: Directory where generated C++ headers will be saved

**Example:**

```bash
minigencpp ./ros_messages ./generated_headers
```

This will:
1. Recursively find all `.msg` and `.srv` files in `./ros_messages`
2. Generate C++ header files in `./generated_headers` organized by package name
3. Create proper include directories (e.g., `./generated_headers/std_msgs/Header.hxx`)

### As a Python Library

You can also use `minigencpp` as a library in your Python code:

```python
from minigencpp import parse_msg_file, generate_header, generate_messages

# Parse a single message file
from pathlib import Path
msg_spec = parse_msg_file(Path("path/to/message.msg"))

# Generate header content
header_content = generate_header(msg_spec)

# Generate all messages in a directory
generate_messages("./ros_messages", "./output")
```

### Running as a Module

You can also run it as a Python module:

```bash
python -m minigencpp <root_directory> <output_include_directory>
```

## Features

- **Type Mapping**: Automatic conversion of ROS types to C++ types
- **Array Support**: Handles both fixed-size and variable-length arrays
- **Constants**: Proper generation of message constants
- **MD5 Calculation**: Recursive MD5 hash generation following ROS specifications
- **Service Support**: Generates request, response, and service wrapper headers
- **Dependency Resolution**: Automatically handles message dependencies
- **Template Support**: Generates allocator-aware template code compatible with miniroscpp

## Supported ROS Types

Built-in types:
- `bool`, `byte`, `char`
- `int8`, `uint8`, `int16`, `uint16`, `int32`, `uint32`, `int64`, `uint64`
- `float32`, `float64`
- `string`, `time`, `duration`

Complex types:
- Custom message types (e.g., `geometry_msgs/Vector3`)
- Arrays (fixed and variable-length)
- Nested messages

## Example

Given a ROS message file `Twist.msg`:

```
geometry_msgs/Vector3 linear
geometry_msgs/Vector3 angular
```

Running `minigencpp` will generate a C++ header with:
- Proper template class definition
- Allocator-aware constructors
- Serialization support
- MD5 hash computation
- Type traits and message operations

## Development

To set up for development:

```bash
git clone https://github.com/yourusername/minigencpp.git
cd minigencpp
pip install -e .
```

## License

MIT License - See LICENSE file for details

## Requirements

- Python 3.7 or higher
- No external dependencies required

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
