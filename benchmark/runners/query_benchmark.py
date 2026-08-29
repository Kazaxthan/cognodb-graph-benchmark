import time

from benchmark.metrics.statistics import calculate_metrics


def run_benchmark(adapter, query, iterations=100):

    results=[]

    for i in range(iterations):

        start=time.time()

        adapter.run_query(query)

        end=time.time()

        results.append(
            (end-start)*1000
        )


    return calculate_metrics(results)