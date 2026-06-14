from statistics import mean, median, stdev
from timeit import timeit
from collections.abc import Callable


def bench(*fns: Callable, runs: int = 5, number: int = 1_000_000) -> None:
    """Run the given functions using :py:func:`timeit.timeit`.

    :param fns: The various test functions
    :param runs: The number of benchmark runs
    :param number: Directly taken from timeit.timeit, the number of times to call the test function per run
    :returns: None

    Lorem Ipsum
    """

    summary = []
    outer_timings = []
    for fn in fns:
        print(fn.__name__)
        print('-' * 72)
        timings = []
        for i in range(runs):
            timings.append(timeit(fn, number=number))
            print(f'{i}: {timings[-1]}')

        outer_timings.append((fn.__name__, mean(timings), median(timings)))
        summary.append(
            f'{outer_timings[-1][0]}: '
            f'mean={outer_timings[-1][1]:.5f}  '
            f'median={outer_timings[-1][2]:.5f}  '
            f'stdev={stdev(timings):.5f}')
        print(summary[-1], end='\n\n')

    ordered_means = sorted(outer_timings, key=lambda x: x[1])
    ordered_medians = sorted(outer_timings, key=lambda x: x[2])

    outer_mean = mean([_[1] for _ in outer_timings])
    outer_median = median([_[2] for _ in outer_timings])
    outer_stdev = (stdev([_[1] for _ in outer_timings]),
                   stdev([_[2] for _ in outer_timings]))

    print(f"""{'=' * 72}
{'\n'.join(summary)}

Mean over runs: {outer_mean:.5f} --> {', '.join([_[0] for _ in ordered_means])}
Median over runs: {outer_median:.5f} --> {', '.join([_[0] for _ in ordered_medians])}
Stdev over means runs: {outer_stdev[0]:.5f}
Stdev over medians runs: {outer_stdev[1]:.5f}

""")
