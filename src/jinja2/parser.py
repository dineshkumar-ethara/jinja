"""Parse tokens from the lexer into nodes for the compiler."""
import typing
import typing as t
from . import nodes
from .exceptions import TemplateAssertionError
from .exceptions import TemplateSyntaxError
from .lexer import describe_token
from .lexer import describe_token_expr
if t.TYPE_CHECKING:
    import typing_extensions as te
    from .environment import Environment
_ImportInclude = t.TypeVar('_ImportInclude', nodes.Import, nodes.Include)
_MacroCall = t.TypeVar('_MacroCall', nodes.Macro, nodes.CallBlock)
_statement_keywords = frozenset(['for', 'if', 'block', 'extends', 'print', 'macro', 'include', 'from', 'import', 'set', 'with', 'autoescape'])
_compare_operators = frozenset(['eq', 'ne', 'lt', 'lteq', 'gt', 'gteq'])
_math_nodes: t.Dict[str, t.Type[nodes.Expr]] = {'add': nodes.Add, 'sub': nodes.Sub, 'mul': nodes.Mul, 'div': nodes.Div, 'floordiv': nodes.FloorDiv, 'mod': nodes.Mod}

class Parser:
    """This is the central parsing class Jinja uses.  It's passed to
    extensions and can be used to parse expressions or statements.
    """

    def __init__(self, environment: 'Environment', source: str, name: t.Optional[str]=None, filename: t.Optional[str]=None, state: t.Optional[str]=None) -> None:
        self.environment = environment
        self.stream = environment._tokenize(source, name, filename, state)
        self.name = name
        self.filename = filename
        self.closed = False
        self.extensions: t.Dict[str, t.Callable[['Parser'], t.Union[nodes.Node, t.List[nodes.Node]]]] = {}
        for extension in environment.iter_extensions():
            for tag in extension.tags:
                self.extensions[tag] = extension.parse
        self._last_identifier = 0
        self._tag_stack: t.List[str] = []
        self._end_token_stack: t.List[t.Tuple[str, ...]] = []

    def fail(self, msg: str, lineno: t.Optional[int]=None, exc: t.Type[TemplateSyntaxError]=TemplateSyntaxError) -> 'te.NoReturn':
        """Convenience method that raises `exc` with the message, passed
        line number or last line number as well as the current name and
        filename.
        """
        pass

    def _fail_ut_eof(self, name: t.Optional[str], end_token_stack: t.List[t.Tuple[str, ...]], lineno: t.Optional[int]) -> 'te.NoReturn':
        pass

    def fail_unknown_tag(self, name: str, lineno: t.Optional[int]=None) -> 'te.NoReturn':
        """Called if the parser encounters an unknown tag.  Tries to fail
        with a human readable error message that could help to identify
        the problem.
        """
        pass

    def fail_eof(self, end_tokens: t.Optional[t.Tuple[str, ...]]=None, lineno: t.Optional[int]=None) -> 'te.NoReturn':
        """Like fail_unknown_tag but for end of template situations."""
        pass

    def is_tuple_end(self, extra_end_rules: t.Optional[t.Tuple[str, ...]]=None) -> bool:
        """Are we at the end of a tuple?"""
        pass

    def free_identifier(self, lineno: t.Optional[int]=None) -> nodes.InternalName:
        """Return a new free identifier as :class:`~jinja2.nodes.InternalName`."""
        pass

    def parse_statement(self) -> t.Union[nodes.Node, t.List[nodes.Node]]:
        """Parse a single statement."""
        pass

    def parse_statements(self, end_tokens: t.Tuple[str, ...], drop_needle: bool=False) -> t.List[nodes.Node]:
        """Parse multiple statements into a list until one of the end tokens
        is reached.  This is used to parse the body of statements as it also
        parses template data if appropriate.  The parser checks first if the
        current token is a colon and skips it if there is one.  Then it checks
        for the block end and parses until if one of the `end_tokens` is
        reached.  Per default the active token in the stream at the end of
        the call is the matched end token.  If this is not wanted `drop_needle`
        can be set to `True` and the end token is removed.
        """
        pass

    def parse_set(self) -> t.Union[nodes.Assign, nodes.AssignBlock]:
        """Parse an assign statement."""
        pass

    def parse_for(self) -> nodes.For:
        """Parse a for loop."""
        pass

    def parse_if(self) -> nodes.If:
        """Parse an if construct."""
        pass

    def parse_with(self) -> nodes.With:
        pass

    def parse_autoescape(self) -> nodes.Scope:
        pass

    def parse_block(self) -> nodes.Block:
        pass

    def parse_extends(self) -> nodes.Extends:
        pass

    def parse_import_context(self, node: _ImportInclude, default: bool) -> _ImportInclude:
        pass

    def parse_include(self) -> nodes.Include:
        pass

    def parse_import(self) -> nodes.Import:
        pass

    def parse_from(self) -> nodes.FromImport:
        pass

    def parse_signature(self, node: _MacroCall) -> None:
        pass

    def parse_call_block(self) -> nodes.CallBlock:
        pass

    def parse_filter_block(self) -> nodes.FilterBlock:
        pass

    def parse_macro(self) -> nodes.Macro:
        pass

    def parse_print(self) -> nodes.Output:
        pass

    @typing.overload
    def parse_assign_target(self, with_tuple: bool=..., name_only: 'te.Literal[True]'=...) -> nodes.Name:
        pass

    @typing.overload
    def parse_assign_target(self, with_tuple: bool=True, name_only: bool=False, extra_end_rules: t.Optional[t.Tuple[str, ...]]=None, with_namespace: bool=False) -> t.Union[nodes.NSRef, nodes.Name, nodes.Tuple]:
        pass

    def parse_assign_target(self, with_tuple: bool=True, name_only: bool=False, extra_end_rules: t.Optional[t.Tuple[str, ...]]=None, with_namespace: bool=False) -> t.Union[nodes.NSRef, nodes.Name, nodes.Tuple]:
        """Parse an assignment target.  As Jinja allows assignments to
        tuples, this function can parse all allowed assignment targets.  Per
        default assignments to tuples are parsed, that can be disable however
        by setting `with_tuple` to `False`.  If only assignments to names are
        wanted `name_only` can be set to `True`.  The `extra_end_rules`
        parameter is forwarded to the tuple parsing function.  If
        `with_namespace` is enabled, a namespace assignment may be parsed.
        """
        pass

    def parse_expression(self, with_condexpr: bool=True) -> nodes.Expr:
        """Parse an expression.  Per default all expressions are parsed, if
        the optional `with_condexpr` parameter is set to `False` conditional
        expressions are not parsed.
        """
        pass

    def parse_condexpr(self) -> nodes.Expr:
        pass

    def parse_or(self) -> nodes.Expr:
        pass

    def parse_and(self) -> nodes.Expr:
        pass

    def parse_not(self) -> nodes.Expr:
        pass

    def parse_compare(self) -> nodes.Expr:
        pass

    def parse_math1(self) -> nodes.Expr:
        pass

    def parse_concat(self) -> nodes.Expr:
        pass

    def parse_math2(self) -> nodes.Expr:
        pass

    def parse_pow(self) -> nodes.Expr:
        pass

    def parse_unary(self, with_filter: bool=True) -> nodes.Expr:
        pass

    def parse_primary(self) -> nodes.Expr:
        pass

    def parse_tuple(self, simplified: bool=False, with_condexpr: bool=True, extra_end_rules: t.Optional[t.Tuple[str, ...]]=None, explicit_parentheses: bool=False) -> t.Union[nodes.Tuple, nodes.Expr]:
        """Works like `parse_expression` but if multiple expressions are
        delimited by a comma a :class:`~jinja2.nodes.Tuple` node is created.
        This method could also return a regular expression instead of a tuple
        if no commas where found.

        The default parsing mode is a full tuple.  If `simplified` is `True`
        only names and literals are parsed.  The `no_condexpr` parameter is
        forwarded to :meth:`parse_expression`.

        Because tuples do not require delimiters and may end in a bogus comma
        an extra hint is needed that marks the end of a tuple.  For example
        for loops support tuples between `for` and `in`.  In that case the
        `extra_end_rules` is set to ``['name:in']``.

        `explicit_parentheses` is true if the parsing was triggered by an
        expression in parentheses.  This is used to figure out if an empty
        tuple is a valid expression or not.
        """
        pass

    def parse_list(self) -> nodes.List:
        pass

    def parse_dict(self) -> nodes.Dict:
        pass

    def parse_postfix(self, node: nodes.Expr) -> nodes.Expr:
        pass

    def parse_filter_expr(self, node: nodes.Expr) -> nodes.Expr:
        pass

    def parse_subscript(self, node: nodes.Expr) -> t.Union[nodes.Getattr, nodes.Getitem]:
        pass

    def parse_subscribed(self) -> nodes.Expr:
        pass

    def parse_call_args(self) -> t.Tuple[t.List[nodes.Expr], t.List[nodes.Keyword], t.Optional[nodes.Expr], t.Optional[nodes.Expr]]:
        pass

    def parse_call(self, node: nodes.Expr) -> nodes.Call:
        pass

    def parse_filter(self, node: t.Optional[nodes.Expr], start_inline: bool=False) -> t.Optional[nodes.Expr]:
        pass

    def parse_test(self, node: nodes.Expr) -> nodes.Expr:
        pass

    def subparse(self, end_tokens: t.Optional[t.Tuple[str, ...]]=None) -> t.List[nodes.Node]:
        pass

    def parse(self) -> nodes.Template:
        """Parse the whole template into a `Template` node."""
        pass