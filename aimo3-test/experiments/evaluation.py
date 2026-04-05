import os
import csv
import json
import logging
from datetime import datetime
from typing import Dict, Any

class EvalLogger:
    """
    A unified framework for evaluating models and logging the results
    to help in analyzing errors and calculating scores.
    """
    def __init__(self, log_dir: str = "outputs"):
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

    def log_problem(self, problem_id: str, expected: str, predicted: str, is_correct: bool, raw_response: str = ""):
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

    def save_summary(self) -> Dict[str, Any]:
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


def run_evaluation(solver, filepath: str = "../data/reference.csv", log_dir: str = "../outputs"):
    """
    Decoupled evaluation loop that operates on any solver adhering to the BaseSolver interface.
    """
    eval_logger = EvalLogger(log_dir=log_dir)
    eval_logger.logger.info(f"Loading data from {filepath}...")
    
    if not os.path.exists(filepath):
        eval_logger.logger.error(f"Data file {filepath} not found.")
        return None

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                problem_id = row['id']
                latex_problem = row['problem']
                expected_answer = str(row['answer']).strip()

                try:
                    predicted_answer = solver.solve(latex_problem)
                    # Pull raw response if it exists for deeper logging
                    raw_response = getattr(solver, '_last_raw_response', "")
                except Exception as e:
                    eval_logger.logger.error(f"Solver threw an exception for problem {problem_id}: {e}")
                    predicted_answer = None
                    raw_response = str(e)

                is_correct = str(predicted_answer) == expected_answer
                eval_logger.log_problem(
                    problem_id=problem_id, 
                    expected=expected_answer, 
                    predicted=str(predicted_answer), 
                    is_correct=is_correct,
                    raw_response=raw_response
                )

        summary = eval_logger.save_summary()
        return summary
    except Exception as exc:
        eval_logger.logger.error(f"Error during evaluation loop: {exc}")
        return None


if __name__ == "__main__":
    # Smoke test example running the refactored baseline zero-shot solver
    import sys
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from solvers.zero_shot_baseline import ZeroShotBaseline
    
    print("Evaluating ZeroShotBaseline...")
    solver_instance = ZeroShotBaseline()
    run_evaluation(solver_instance, log_dir="outputs", filepath="data/smoke_test.csv")
