import os
import json
import logging
from datetime import datetime

class EvalLogger:
    """
    A unified framework for evaluating models and logging the results
    to help in analyzing errors and calculating scores.
    """
    def __init__(self, log_dir="outputs"):
        os.makedirs(log_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.log_file = os.path.join(log_dir, f"eval_run_{timestamp}.json")
        self.results = []
        
        # Setup python logging instance
        self.logger = logging.getLogger("EvalLogger")
        self.logger.setLevel(logging.INFO)
        
        # Prevent adding multiple handlers if instantiated multiple times
        if not self.logger.handlers:
            # File Handler
            fh = logging.FileHandler(os.path.join(log_dir, f"run_{timestamp}.log"))
            fh.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
            
            # Stream Handler (Console)
            ch = logging.StreamHandler()
            ch.setFormatter(logging.Formatter('%(levelname)s: %(message)s'))
            
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)

    def log_problem(self, problem_id, expected, predicted, is_correct, raw_response=""):
        """Logs a single problem's result during inference."""
        res = {
            "problem_id": problem_id,
            "expected": expected,
            "predicted": predicted,
            "is_correct": is_correct,
            "raw_response": raw_response
        }
        self.results.append(res)
        self.logger.info(
            f"Problem {problem_id} | True: {expected} | Pred: {predicted} | Correct: {is_correct}"
        )

    def save_summary(self):
        """Calculates final metrics and flushes to the JSON log file."""
        total = len(self.results)
        correct = sum([1 for r in self.results if r["is_correct"]])
        accuracy = (correct / total) if total > 0 else 0
        
        summary = {
            "total": total,
            "correct": correct,
            "accuracy": accuracy,
            "problems": self.results
        }
        
        with open(self.log_file, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=4)
        
        self.logger.info(f"Saved evaluation detailed results to {self.log_file}")
        self.logger.info(f"Final Score: {correct}/{total} ({accuracy * 100:.2f}%)")
        return summary
