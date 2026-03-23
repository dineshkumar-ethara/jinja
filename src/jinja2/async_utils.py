import inspect
import typing as t
from functools import WRAPPER_ASSIGNMENTS
from functools import wraps
from .utils import _PassArg
from .utils import pass_eval_context
V = t.TypeVar('V')

def async_variant(normal_func):
    pass
_common_primitives = {int, float, bool, str, list, dict, tuple, type(None)}

async def auto_await(value: t.Union[t.Awaitable['V'], 'V']) -> 'V':
    pass

async def auto_aiter(iterable: 't.Union[t.AsyncIterable[V], t.Iterable[V]]') -> 't.AsyncIterator[V]':
    pass

async def auto_to_list(value: 't.Union[t.AsyncIterable[V], t.Iterable[V]]') -> t.List['V']:
    pass