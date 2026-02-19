class ComversaError(Exception):
    """Base exception for Comversa Automation."""
    pass

class FileNotFoundError(ComversaError):
    """Raised when a required file is not found."""
    pass

class DataProcessingError(ComversaError):
    """Raised when there is an error processing data."""
    pass

class ConfigurationError(ComversaError):
    """Raised when there is a configuration error."""
    pass
