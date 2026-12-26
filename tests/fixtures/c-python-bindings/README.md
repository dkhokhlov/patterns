# c-python-bindings fixture

A polyglot fixture for the `polyglot-c-python-bindings` case: a C library
with a Python binding via the CPython C API. Not executed by the offline
tests.

The review focus is the FFI ownership boundary: `config_parse` allocates a
`struct config`, `config_free` releases it, and the Python binding in
`bindings.c` must free the C allocation exactly once and translate C errors
to Python exceptions. The current binding leaks on the error path.
