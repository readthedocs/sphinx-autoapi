from typing import ClassVar

import attrs as attributes
from attrs import define, field


class A:
    def test(self, a: int) -> bool:
        """Test.

        Args:
            a: Argument
        """
        return False


@define
class GeneratedAttrs:
    """Example using attrs-generated initialization.

    Args:
        value: The value to store.
        label: The label to use.
    """

    value: float = field()
    _label: str = field(kw_only=True, default="default")
    constant: ClassVar[str] = "class variable"
    calculated: int = field(init=False, default=0)


@define
class ExplicitAttrs:
    """Example using an explicit initializer.

    Args:
        raw: The input passed to the hand-written initializer.
    """

    field_value: float = field()

    def __init__(self, raw: str):
        self.field_value = float(raw)


@define(init=False)
class InitDisabledAttrs:
    """Example without an attrs initializer."""

    ignored: float = field()


@attributes.define(kw_only=True, frozen=True)
class KeywordOnlyAttrs:
    """Example using class-wide keyword-only attrs fields.

    Args:
        renamed: The public field alias.
    """

    value: int = attributes.field(alias="renamed")


@attributes.define
class ConverterAttrs:
    """Example whose converter may change the constructor type."""

    value: int = attributes.field(converter=int)
