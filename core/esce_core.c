
#include <Python.h>

static PyObject* xor_bytes(PyObject* self, PyObject* args) {
    Py_buffer input;
    int key;

    if (!PyArg_ParseTuple(args, "y*i", &input, &key)) {
        return NULL;
    }

    PyObject* result = PyBytes_FromStringAndSize(NULL, input.len);
    char* out_buf = PyBytes_AsString(result);

    for (Py_ssize_t i = 0; i < input.len; i++) {
        out_buf[i] = ((char*)input.buf)[i] ^ key;
    }

    PyBuffer_Release(&input);
    return result;
}

static PyMethodDef Methods[] = {
    {"xor_bytes", xor_bytes, METH_VARARGS, "XOR byte data"},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef module = {
    PyModuleDef_HEAD_INIT,
    "_core",
    NULL,
    -1,
    Methods
};

PyMODINIT_FUNC PyInit__core(void) {
    return PyModule_Create(&module);
}
