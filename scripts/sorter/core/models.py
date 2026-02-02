"""
Data models for Sorter

Contains data classes and result objects used throughout the application.
"""

class OrganizationResult:
    """Data class to store organization operation results.
    
    Attributes:
        success (bool): Whether the operation completed successfully
        files_moved (int): Number of files successfully moved
        files_failed (int): Number of files that failed to move
        folders_created (int): Number of folders created
        errors (list): List of error messages
    """
    
    def __init__(self):
        self.success = False
        self.files_moved = 0
        self.files_failed = 0
        self.folders_created = 0
        self.errors = []
        
    def __str__(self):
        """String representation of the result."""
        status = "✅ SUCCESS" if self.success else "❌ FAILED"
        return f"{status}: {self.files_moved} files moved, {self.files_failed} failed, {self.folders_created} folders created"
        
    @property
    def total_files(self):
        """Total number of files processed."""
        return self.files_moved + self.files_failed
        
    @property
    def success_rate(self):
        """Success rate as a percentage."""
        if self.total_files == 0:
            return 100.0
        return (self.files_moved / self.total_files) * 100

__all__ = ['OrganizationResult']
