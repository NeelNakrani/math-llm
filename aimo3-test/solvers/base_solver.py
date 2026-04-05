from abc import ABC, abstractmethod
from typing import Optional

class BaseSolver(ABC):
    """
    Abstract interface for all solvers within the evaluation framework.
    """
    
    @abstractmethod
    def solve(self, problem_latex: str) -> Optional[str]:
        """
        Receives a math problem formatted in LaTeX, performs reasoning,
        and returns the final numerical string extracted from the output.
        
        Args:
            problem_latex (str): The text/LaTeX string of the problem.
            
        Returns:
            Optional[str]: The final answer as a string, or None if it could not be extracted.
        """
        pass
