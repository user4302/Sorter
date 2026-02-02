"""
Sorter - Smart file organization tool

A powerful file organization utility with multiple sorting strategies
including alphabetical, date-based, size-based, and metadata-driven organization.
"""

__version__ = "1.6.0"
__author__ = "Sorter Team"

from .core.organizer import MediaFileOrganizer
from .core.models import OrganizationResult

__all__ = ['MediaFileOrganizer', 'OrganizationResult']
