# Compatibility shim - imports from shared library
# This file allows existing code to continue using `import helper`
# New code should use `from shared import helper` or `import shared.helper as helper`

from shared import helper

# Re-export all public attributes
color_scheme = helper.color_scheme
generate_config = helper.generate_config

__all__ = ['color_scheme', 'generate_config']

