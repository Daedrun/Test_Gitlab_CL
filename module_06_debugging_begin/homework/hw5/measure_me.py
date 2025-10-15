"""
Каждый лог содержит в себе метку времени, а значит, правильно организовав логирование,
можно отследить, сколько времени выполняется функция.

Программа, которую вы видите, по умолчанию пишет логи в stdout. Внутри неё есть функция measure_me,
в начале и в конце которой пишется "Enter measure_me" и "Leave measure_me".
Сконфигурируйте логгер, запустите программу, соберите логи и посчитайте среднее время выполнения функции measure_me.
"""
import logging
import random
import time
from typing import List

logger = logging.getLogger(__name__)
logging.basicConfig(level="DEBUG", format="%(asctime)s - %(message)s", handlers=[logging.StreamHandler()])

def get_data_line(sz: int) -> List[int]:
    try:
        logger.debug("Enter get_data_line")
        return [random.randint(-(2 ** 31), 2 ** 31 - 1) for _ in range(sz)]
    finally:
        logger.debug("Leave get_data_line")


def measure_me(nums: List[int]) -> List[List[int]]:
    logger.debug("Enter measure_me")
    start_time = time.time()
    results = []
    nums.sort()

    for i in range(len(nums) - 2):
        logger.debug(f"Iteration {i}")
        left = i + 1
        right = len(nums) - 1
        target = 0 - nums[i]
        if i == 0 or nums[i] != nums[i - 1]:
            while left < right:
                s = nums[left] + nums[right]
                if s == target:
                    logger.debug(f"Found {target}")
                    results.append([nums[i], nums[left], nums[right]])
                    logger.debug(
                        f"Appended {[nums[i], nums[left], nums[right]]} to result"
                    )
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif s < target:
                    logger.debug(f"Increment left (left, right) = {left, right}")
                    left += 1
                else:
                    logger.debug(f"Decrement right (left, right) = {left, right}")

                    right -= 1
    end_time = time.time()

    execution_time = end_time - start_time
    logger.debug(f"Leave measure_me")

    return results


if __name__ == "__main__":
    total_time = 0
    logging.basicConfig(level="DEBUG")
    for it in range(15):
        data_line = get_data_line(10 ** 3)
        start_time = time.time()
        measure_me(data_line)
        end_time = time.time()

        execution_time = end_time - start_time
        total_time += execution_time

        logger.info(f"Run {it + 1} execution time: {execution_time:.4f} seconds")

    average_time = total_time / 15
    logger.info(f"Average execution time for 15 runs: {average_time:.4f} seconds")
