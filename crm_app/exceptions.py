"""
Custom exception handlers for DRF API.
"""

import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler for DRF that returns consistent error responses.
    
    Args:
        exc: The exception instance
        context: Additional context information
    
    Returns:
        Response: Formatted error response or None
    """
    
    # Call the default exception handler first to get the standard error response.
    response = exception_handler(exc, context)
    
    # Log the exception
    logger.warning(
        f"API Exception: {exc.__class__.__name__}",
        extra={
            'exception_type': exc.__class__.__name__,
            'exception_message': str(exc),
            'view': context.get('view').__class__.__name__ if context.get('view') else 'Unknown',
            'request': context.get('request').path if context.get('request') else 'Unknown',
        }
    )
    
    # Customize the response if we got one back
    if response is not None:
        # Ensure consistent error response format
        if 'detail' in response.data:
            response.data = {
                'status': 'error',
                'message': str(response.data.get('detail', 'An error occurred')),
                'error_code': response.status_code,
            }
        else:
            response.data = {
                'status': 'error',
                'message': 'An error occurred',
                'details': response.data,
                'error_code': response.status_code,
            }
    
    return response
