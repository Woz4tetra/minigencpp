"""
minigencpp - Mini ROS C++ Message Generator

Generates miniroscpp-compatible C++ headers from ROS message files.
"""

__version__ = "0.1.0"

from .generator import (
    MessageField,
    MessageSpec,
    ServiceSpec,
    parse_msg_file,
    parse_srv_file,
    generate_header,
    generate_service_header,
    generate_messages,
    generate_services,
    generate_md5_hash,
)

__all__ = [
    "MessageField",
    "MessageSpec",
    "ServiceSpec",
    "parse_msg_file",
    "parse_srv_file",
    "generate_header",
    "generate_service_header",
    "generate_messages",
    "generate_services",
    "generate_md5_hash",
]
