"""
Strategy factory

Creates and manages sorting strategy instances.
"""

from typing import Dict, Type, Any
from .base import SortingStrategy
from .alphabetical import AlphabeticalStrategy
from .date_based import DateBasedStrategy
from .size_based import SizeBasedStrategy
from .file_type import FileTypeStrategy


class StrategyFactory:
    """Factory class for creating sorting strategy instances."""
    
    _strategies: Dict[str, Type[SortingStrategy]] = {
        'alphabetical': AlphabeticalStrategy,
        'date': DateBasedStrategy,
        'size': SizeBasedStrategy,
        'file_type': FileTypeStrategy,
    }
    
    @classmethod
    def create_strategy(cls, strategy_name: str, config: Dict[str, Any] = None) -> SortingStrategy:
        """Create a sorting strategy instance.
        
        Args:
            strategy_name: Name of the strategy to create
            config: Configuration dictionary for the strategy
            
        Returns:
            Strategy instance
            
        Raises:
            ValueError: If strategy_name is not supported
        """
        if strategy_name not in cls._strategies:
            available_strategies = ', '.join(cls._strategies.keys())
            raise ValueError(f"Unknown strategy '{strategy_name}'. Available strategies: {available_strategies}")
        
        strategy_class = cls._strategies[strategy_name]
        strategy = strategy_class(config)
        
        # Validate configuration
        if not strategy.validate_config():
            required_keys = strategy.get_required_config_keys()
            raise ValueError(f"Invalid configuration for strategy '{strategy_name}'. Required keys: {required_keys}")
        
        return strategy
    
    @classmethod
    def get_available_strategies(cls) -> Dict[str, Dict[str, str]]:
        """Get information about all available strategies.
        
        Returns:
            Dictionary mapping strategy names to their info
        """
        strategies = {}
        for name, strategy_class in cls._strategies.items():
            # Create a temporary instance to get properties
            # Provide default config for strategies that need it
            if name == 'alphabetical':
                temp_instance = strategy_class({'files_per_folder': 10})
            else:
                temp_instance = strategy_class()
            
            strategies[name] = {
                'name': temp_instance.name,
                'description': temp_instance.description,
                'required_config': temp_instance.get_required_config_keys(),
                'optional_config': temp_instance.get_optional_config_keys(),
            }
        return strategies
    
    @classmethod
    def register_strategy(cls, name: str, strategy_class: Type[SortingStrategy]) -> None:
        """Register a new strategy.
        
        Args:
            name: Strategy name
            strategy_class: Strategy class to register
        """
        if not issubclass(strategy_class, SortingStrategy):
            raise ValueError(f"Strategy class must inherit from SortingStrategy")
        
        cls._strategies[name] = strategy_class
    
    @classmethod
    def is_strategy_available(cls, strategy_name: str) -> bool:
        """Check if a strategy is available.
        
        Args:
            strategy_name: Name of the strategy to check
            
        Returns:
            True if strategy is available, False otherwise
        """
        return strategy_name in cls._strategies


__all__ = ['StrategyFactory']
