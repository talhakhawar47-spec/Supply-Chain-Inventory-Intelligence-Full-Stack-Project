"""Logging utility for structured application logs."""
import logging


def configure_logging() -> None:
    """Configure root logger once at startup.

    Format includes timestamp, level, logger and message to help support audits.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    """Get a namespaced logger instance."""
    return logging.getLogger(name)
