# Compatibility shim - imports from shared library
# This file allows existing code to continue using `import tests` or `from tests import ...`
# New code should use `from shared import tests` or `from shared.tests import ...`

from shared import tests

# Re-export all public functions
project_test = tests.project_test
generate_random_tickers = tests.generate_random_tickers
generate_random_dates = tests.generate_random_dates
assert_structure = tests.assert_structure
does_data_match = tests.does_data_match
assert_output = tests.assert_output

__all__ = [
    'project_test',
    'generate_random_tickers',
    'generate_random_dates',
    'assert_structure',
    'does_data_match',
    'assert_output',
]

