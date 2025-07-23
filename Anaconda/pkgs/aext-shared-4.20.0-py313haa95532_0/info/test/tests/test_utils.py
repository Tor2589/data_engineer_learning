import time

from aext_shared.utils import Timer


def test_timer_decorator():
    with Timer() as timer:
        time.sleep(2)

    assert 1 < timer.elapsed < 3
