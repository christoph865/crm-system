"""
Custom middleware for CRM application.
"""

import logging
import traceback
from django.http import JsonResponse
from django.shortcuts import render
from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger(__name__)


class ExceptionHandlingMiddleware(MiddlewareMixin):
    """
    Middleware to handle exceptions and log them properly.
    Catches unhandled exceptions and returns appropriate error responses.
    """
    
    def process_exception(self, request, exception):
        """
        Process unhandled exceptions.
        Log the exception and return appropriate error response.
        """
        # Log the full exception with traceback
        logger.error(
            f"Unhandled exception in {request.method} {request.path}",
            exc_info=True,
            extra={
                'request_path': request.path,
                'request_method': request.method,
                'user': str(request.user) if request.user.is_authenticated else 'Anonymous',
                'status_code': 500,
                'exception_type': type(exception).__name__,
                'exception_message': str(exception),
            }
        )
        
        # Return appropriate response based on content type
        if self._is_json_request(request):
            return JsonResponse({
                'status': 'error',
                'message': 'An unexpected error occurred',
                'error_code': 'INTERNAL_SERVER_ERROR',
            }, status=500)
        
        # For regular web requests, return rendered error page
        return render(request, 'crm_app/500.html', status=500)
    
    @staticmethod
    def _is_json_request(request):
        """Check if request expects JSON response."""
        return request.headers.get('Accept', '').startswith('application/json')


class SecurityHeadersMiddleware(MiddlewareMixin):
    """
    Middleware to add security headers to all responses.
    Implements security best practices.
    """
    
    def process_response(self, request, response):
        """
        Add security headers to the response.
        """
        # Content Security Policy
        response['Content-Security-Policy'] = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' cdn.jsdelivr.net cdn.plot.ly; "
            "style-src 'self' 'unsafe-inline' cdn.jsdelivr.net fonts.googleapis.com; "
            "font-src 'self' fonts.gstatic.com; "
            "img-src 'self' data: https:; "
            "connect-src 'self'; "
            "frame-ancestors 'none';"
        )
        
        # Prevent MIME type sniffing
        response['X-Content-Type-Options'] = 'nosniff'
        
        # Enable XSS protection
        response['X-XSS-Protection'] = '1; mode=block'
        
        # Clickjacking protection (also set by Django's XFrameOptionsMiddleware)
        response['X-Frame-Options'] = 'DENY'
        
        # Referrer Policy
        response['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        
        # Feature Policy / Permissions Policy
        response['Permissions-Policy'] = (
            'geolocation=(), microphone=(), camera=(), payment=(), usb=(), magnetometer=(), gyroscope=(), accelerometer=()'
        )
        
        # HSTS (only in production)
        if not request.META.get('DEBUG', False):
            response['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        
        return response


class AuditLoggingMiddleware(MiddlewareMixin):
    """
    Middleware to log sensitive actions for audit trail.
    """
    
    # Actions that should be logged
    SENSITIVE_METHODS = ['POST', 'PUT', 'PATCH', 'DELETE']
    
    def process_view(self, request, view_func, view_args, view_kwargs):
        """
        Log sensitive operations before they execute.
        """
        if request.method in self.SENSITIVE_METHODS:
            # Extract data to log
            user = str(request.user) if request.user.is_authenticated else 'Anonymous'
            action = f"{request.method} {request.path}"
            
            # Log the action
            logger.info(
                f"Audit: {action}",
                extra={
                    'user': user,
                    'action': action,
                    'method': request.method,
                    'path': request.path,
                    'ip_address': self._get_client_ip(request),
                }
            )
        
        return None
    
    @staticmethod
    def _get_client_ip(request):
        """Get client IP address from request."""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
