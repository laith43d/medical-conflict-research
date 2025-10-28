"""DSPy module for checking medicine conflicts using Google Gemini."""
import dspy
from typing import List
import json


class MedicineConflictSignature(dspy.Signature):
    """Signature for medicine conflict checking."""
    
    medicines: str = dspy.InputField(
        desc="Comma-separated list of medicine names to check for conflicts"
    )
    
    analysis: str = dspy.OutputField(
        desc=(
            "JSON object with conflict analysis containing: "
            "has_conflicts (boolean), conflicts (array of objects with medicines, "
            "severity, description, recommendation), and analysis_summary (string)"
        )
    )


class ConflictChecker(dspy.Module):
    """DSPy module for checking conflicts between medicines."""
    
    def __init__(self):
        super().__init__()
        self.predictor = dspy.ChainOfThought(MedicineConflictSignature)
    
    def forward(self, medicines: List[str]) -> dict:
        """
        Check for conflicts between the given medicines.
        
        Args:
            medicines: List of medicine names to check
            
        Returns:
            Dictionary with conflict analysis
        """
        # Join medicines into a comma-separated string
        medicines_str = ", ".join(medicines)
        
        # Get prediction from the model
        prediction = self.predictor(medicines=medicines_str)
        
        # Parse the JSON response
        try:
            analysis = json.loads(prediction.analysis)
            
            # Ensure all required fields are present
            if "has_conflicts" not in analysis:
                analysis["has_conflicts"] = False
            if "conflicts" not in analysis:
                analysis["conflicts"] = []
            if "analysis_summary" not in analysis:
                analysis["analysis_summary"] = "Analysis completed."
            
            return analysis
            
        except json.JSONDecodeError:
            # If JSON parsing fails, create a default response
            return {
                "has_conflicts": False,
                "conflicts": [],
                "analysis_summary": "Unable to parse conflict analysis. Please try again."
            }
