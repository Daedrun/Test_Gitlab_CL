"""
С помощью команды ps можно посмотреть список запущенных процессов.
С флагами aux эта команда выведет информацию обо всех процессах, запущенных в системе.

Запустите эту команду и сохраните выданный результат в файл:

$ ps aux > output_file.txt

Столбец RSS показывает информацию о потребляемой памяти в байтах.

Напишите функцию get_summary_rss, которая на вход принимает путь до файла с результатом выполнения команды ps aux,
а возвращает суммарный объём потребляемой памяти в человекочитаемом формате.
Это означает, что ответ надо перевести в байты, килобайты, мегабайты и так далее.
"""

#I'll write in my broken Inglish, becouse I didn't install russian keyboard. I'll do it later. Also, I think it will good training  ¯\_(ツ)_/¯

def get_summary_rss(ps_output_file_path: str) -> str:
    """
        function returns summary amount of the consumed memory

        :units: data units of measurement
        :count: the number to divide the memory by
        :return: int
        """
    units = ['B', 'Kb', 'Mb', 'Gb', 'Tb']
    count = 1024

    total_rss_kb = 0
    with open(ps_output_file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()[1:]

        for line in lines:
            columns = line.split()
            if len(columns) < 6:
                continue  # pass incorrect lines
            try:
                rss_kb = int(columns[5])  # RSS in Kb
                total_rss_kb += rss_kb
            except ValueError:
                continue  # pass not numbers

        total_bytes = total_rss_kb * count  # Go to Bites

        size = float(total_bytes)
        unit_index = 0

        while size >= count and unit_index < len(units) - 1:
            size /= count
            unit_index += 1

        # Round
        size_rounded = int(round(size))

    return f"{size_rounded} {units[unit_index]}"


if __name__ == '__main__':
    path: str = 'output_file.txt'
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)
