import logging

logger = logging.getLogger(__name__)

def verify_status_code(actual, expected):
    try:
        assert actual == expected
        logger.info(f" Status code matched: {actual}")
    except AssertionError:
        logger.error(f"Status code mismatch! Expected: {expected}, Actual: {actual}")
        raise


def verify_equal(actual, expected, message=""):
    try:
        assert actual == expected
        logger.info(f"Values matched: {actual}")
    except AssertionError:
        logger.error(f"Values not matched! Expected: {expected}, Actual: {actual}. {message}")
        raise


def verify_true(condition, message="Condition failed"):
    try:
        assert condition
        logger.info("Condition is True")
    except AssertionError:
        logger.error(f"{message}")
        raise


def verify_in(item, container):
    try:
        assert item in container
        logger.info(f"'{item}' found in response")
    except AssertionError:
        logger.error(f"'{item}' NOT found in response")
        raise


def verify_not_none(value, message="Value is None"):
    try:
        assert value is not None
        logger.info("Value is not None")
    except AssertionError:
        logger.error(f"{message}")
        raise


