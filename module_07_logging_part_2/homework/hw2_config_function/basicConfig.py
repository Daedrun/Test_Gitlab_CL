#Я сделал всё не правильно, да?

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
        }
    },
    "loggers": {
        "calc_logger": {
            "handlers": ["console"],
            "level": "DEBUG",
            "propagate": False
        },
        "logic_logger": {
            "handlers": ["console"],
            "level": "DEBUG",
            "propagate": False
        }
    },
    "root": {
        "level": "WARNING",
        "handlers": ["console"]
    },
}