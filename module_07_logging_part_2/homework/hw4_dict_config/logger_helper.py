import logging
from logging.config import dictConfig

#Моё лицо на этом задании представьте. Я тут с гуглом и нейронкой сижу, постигаю логерство и всё такое, а оказывается, я это должен был сделать только тут

class LevelFileHandler(logging.FileHandler):
    def __init__(self, filename, level_to_write, **kwargs):
        super().__init__(filename, **kwargs)
        self.level_to_write = level_to_write

    def emit(self, record):
        if record.levelno == self.level_to_write:
            super().emit(record)


basic_config = {
    "version": 1,
    "formatters": {
        "base": {
            "format": "%(levelname)s | %(name)s | %(asctime)s | %(lineno)d | %(message)s"
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "DEBUG",
            "formatter": "base",
            "stream": "ext://sys.stdout"
        },
        "info_handler": {
            "class": "logger_helper.LevelFileHandler",
            "level": "INFO",
            "formatter": "base",
            "filename": "info.log",
            "mode": "a",
            "encoding": "utf-8",
            "level_to_write": logging.INFO
        },
        "warning_handler": {
            "class": "logger_helper.LevelFileHandler",
            "level": "WARNING",
            "formatter": "base",
            "filename": "warning.log",
            "mode": "a",
            "encoding": "utf-8",
            "level_to_write": logging.WARNING
        },
        "error_handler": {
            "class": "logger_helper.LevelFileHandler",
            "level": "ERROR",
            "formatter": "base",
            "filename": "error.log",
            "mode": "a",
            "encoding": "utf-8",
            "level_to_write": logging.ERROR
        }
    },
    "loggers": {
        "calc_logger": {
            "handlers": ["console", "info_handler", "warning_handler", "error_handler"],
            "level": "DEBUG",
            "propagate": False
        },
        "logic_logger": {
            "handlers": ["console", "info_handler", "warning_handler", "error_handler"],
            "level": "DEBUG",
            "propagate": False
        }
    }
}


def get_logger(name: str):
    dictConfig(basic_config)
    return logging.getLogger(name)
