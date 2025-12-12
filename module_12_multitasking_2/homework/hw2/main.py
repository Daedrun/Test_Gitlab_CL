import subprocess
import getpass

def process_count(username: str) -> int:
    # количество процессов, запущенных из-под
    # текущего пользователя username
    result = subprocess.run([f"ps -u {username} | wc -l"],shell=True,  capture_output=True, text=True).stdout.strip()
    if result.isdigit():
        return int(result)
    else:
        return 0

def total_memory_usage(root_pid: int) -> float:
    # суммарное потребление памяти древа процессов
    # с корнем root_pid в процентах
    def get_children(pid):
        try:
            out = subprocess.check_output(
                ["ps", "-o", "pid=", "--ppid", str(pid)],
                text=True
            )
            return [int(x) for x in out.split() if x.isdigit()]
        except subprocess.CalledProcessError:
            return []

    all_pids = [root_pid]
    queue = [root_pid]

    while queue:
        current = queue.pop()
        children = get_children(current)
        for ch in children:
            if ch not in all_pids:
                all_pids.append(ch)
                queue.append(ch)

    total_mem = 0.0

    for pid in all_pids:
        try:
            out = subprocess.check_output(
                ["ps", "-o", "%mem=", "-p", str(pid)],
                text=True
            ).strip()

            if out:
                total_mem += float(out)
        except subprocess.CalledProcessError:
            pass
    return total_mem


print(process_count(getpass.getuser())) # Изначально я хотел засунуть в консоль $USER, но потом увидел что команда принимает на вход имя юзера. И узнал о такой прикольно функции :3
print(total_memory_usage(1))
