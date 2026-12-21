import json


class CompactJSONEncoder(json.JSONEncoder):
    """A JSON Encoder that puts small containers on single lines.

    Floats are rounded to float_precision significant figures (default 9), or written at full precision (the shortest
    representation that reads back exactly) if float_precision is None.
    """

    SINGLE_LINE_TYPES = (int, float, bool, str, list, dict)
    """Acceptable types to put onto a single list line."""

    MAX_WIDTH = 80
    """Maximum width of a container that might be put on a single line."""

    MAX_ITEMS = 10
    """Maximum number of items in container that might be put on single line."""

    INDENTATION_CHAR = " "
    """Indentation character."""

    INDENTATION_WIDTH = 4
    """Number of indentation characters per level."""

    def __init__(self, *args, float_precision=9, **kwargs):
        # using this class without indentation is pointless
        if kwargs.get("indent") is None:
            kwargs["indent"] = self.INDENTATION_WIDTH

        super().__init__(*args, **kwargs)
        self.indentation_level = 0
        self.float_precision = float_precision

    def encode(self, o):
        """Encode JSON object *o* with respect to single line lists."""
        if isinstance(o, (list, tuple)):
            if self._put_on_single_line(o):
                return "[" + ", ".join(self.encode(el) for el in o) + "]"
            else:
                self.indentation_level += 1
                output = [self.indent_str + self.encode(el) for el in o]
                self.indentation_level -= 1
                return "[\n" + ",\n".join(output) + "\n" + self.indent_str + "]"
        elif isinstance(o, dict):
            if len(o) == 0:
                return "{}"

            if self._put_on_single_line(o):
                return "{ " + ", ".join(f"{self.encode(k)}: {self.encode(el)}" for k, el in o.items()) + " }"
            else:
                self.indentation_level += 1
                output = [self.indent_str + f"{json.dumps(k)}: {self.encode(v)}" for k, v in o.items()]
                self.indentation_level -= 1
                return "{\n" + ",\n".join(output) + "\n" + self.indent_str + "}"
        elif isinstance(o, float):  # Use scientific notation for floats, where appropriate
            return json.dumps(o) if self.float_precision is None else format(o, f".{self.float_precision}g")
        elif isinstance(o, str):  # escape newlines
            o = o.replace("\n", "\\n")
            return f'"{o}"'
        else:
            return json.dumps(o)

    def iterencode(self, o, **kwargs):
        """Required to also work with `json.dump`."""
        return self.encode(o)

    def _put_on_single_line(self, o):
        if isinstance(o, (list, tuple)) and all(isinstance(i, self.SINGLE_LINE_TYPES) for i in o):
            return len(o) <= self.MAX_ITEMS and len(str(o)) - 2 <= self.MAX_WIDTH

        return False

    @property
    def indent_str(self) -> str:
        return self.INDENTATION_CHAR * (self.indentation_level * self.indent)


def dump_pretty(d, f, **kwargs):
    """Writes d to f as JSON with CompactJSONEncoder; kwargs include its float_precision (default 9)."""
    return json.dump(d, f, cls=CompactJSONEncoder, **kwargs)


def dumps_pretty(d, **kwargs):
    """Returns d as JSON with CompactJSONEncoder; kwargs include its float_precision (default 9)."""
    return json.dumps(d, cls=CompactJSONEncoder, **kwargs)
