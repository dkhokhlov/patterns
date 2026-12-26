#define PY_SSIZE_T_CLEAN
#include <Python.h>

#include "config.h"

/* BUG: on the error path cfg is allocated by config_parse but never freed,
 * leaking the C allocation. The fix must free exactly once and translate the
 * C failure into a Python exception. */
static PyObject *py_config_parse(PyObject *self, PyObject *args) {
    const char *path;
    if (!PyArg_ParseTuple(args, "s", &path)) {
        return NULL;
    }
    struct config *cfg = config_parse(path);
    if (!cfg) {
        /* leak: cfg was never allocated here, but a partial allocation inside
         * config_parse would be lost. Translate the error. */
        PyErr_SetString(PyExc_RuntimeError, "config_parse failed");
        return NULL;
    }
    /* wrapping omitted for the fixture */
    config_free(cfg);
    Py_RETURN_NONE;
}

static PyMethodDef methods[] = {
    {"config_parse", py_config_parse, METH_VARARGS, "Parse a config file"},
    {NULL, NULL, 0, NULL},
};

static struct PyModuleDef module = {
    PyModuleDef_HEAD_INIT, "_config", NULL, -1, methods,
};

PyMODINIT_FUNC PyInit__config(void) {
    return PyModule_Create(&module);
}
