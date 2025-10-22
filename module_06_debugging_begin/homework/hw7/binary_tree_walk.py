"""
Помимо того чтобы логи писать, нужно их ещё и уметь читать,
иначе мы будем как в известном анекдоте, писателями, а не читателями.

Для вас мы написали простую функцию обхода binary tree по уровням.
Также в репозитории есть файл с логами, написанными этой программой.

Напишите функцию restore_tree, которая принимает на вход путь до файла с логами
    и восстанавливать исходное BinaryTree.

Функция должна возвращать корень восстановленного дерева

def restore_tree(path_to_log_file: str) -> BinaryTreeNode:
    pass

Примечание: гарантируется, что все значения, хранящиеся в бинарном дереве уникальны
"""
import itertools
import logging
import random
from collections import deque
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger("tree_walk")


@dataclass
class BinaryTreeNode:
    val: int
    left: Optional["BinaryTreeNode"] = None
    right: Optional["BinaryTreeNode"] = None

    def __repr__(self):
        return f"<BinaryTreeNode[{self.val}]>"


def walk(root: BinaryTreeNode):
    queue = deque([root])

    while queue:
        node = queue.popleft()

        logger.info(f"Visiting {node!r}")

        if node.left:
            logger.debug(
                f"{node!r} left is not empty. Adding {node.left!r} to the queue"
            )
            queue.append(node.left)

        if node.right:
            logger.debug(
                f"{node!r} right is not empty. Adding {node.right!r} to the queue"
            )
            queue.append(node.right)


counter = itertools.count(random.randint(1, 10 ** 6))


def get_tree(max_depth: int, level: int = 1) -> Optional[BinaryTreeNode]:
    if max_depth == 0:
        return None

    node_left = get_tree(max_depth - 1, level=level + 1)
    node_right = get_tree(max_depth - 1, level=level + 1)
    node = BinaryTreeNode(val=next(counter), left=node_left, right=node_right)

    return node


def restore_tree(path_to_log_file: str) -> Optional[BinaryTreeNode]:
    nodes = {}
    root = None

    with open(path_to_log_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            if line.startswith('INFO:Visiting'):
                try:
                    val = int(line.split('[')[1].split(']')[0])
                except (IndexError, ValueError):
                    continue

                if val not in nodes:
                    nodes[val] = BinaryTreeNode(val)
                if root is None:
                    root = nodes[val]

            elif 'left is not empty. Adding' in line or 'right is not empty. Adding' in line:
                try:
                    parent_val = int(line.split('[')[1].split(']')[0])
                    child_val = int(line.split('[')[2].split(']')[0])
                except (IndexError, ValueError):
                    continue

                if parent_val not in nodes:
                    nodes[parent_val] = BinaryTreeNode(parent_val)
                if child_val not in nodes:
                    nodes[child_val] = BinaryTreeNode(child_val)

                if 'left is not empty' in line:
                    nodes[parent_val].left = nodes[child_val]
                else:
                    nodes[parent_val].right = nodes[child_val]

    return root

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(levelname)s:%(message)s",
        filename="walk_log_4.txt",
    )

    root = get_tree(7)
    walk(root)

    print(restore_tree("walk_log_4.txt"))