from async_cats import measure_async
from threads import measure_threads
from processes import measure_processes

COUNTS = [10, 50, 100]

results = []

for count in COUNTS:
    results.append((
        count,
        measure_threads(count),
        measure_processes(count),
        measure_async(count),
    ))

print(results)
