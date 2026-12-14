from ._classes import PublicClass


def func(a: PublicClass) -> bool:
    """A function that refers to the class by where it is defined.

    See also :meth:`reexport._classes.PublicClass.method`.
    """
    return True
