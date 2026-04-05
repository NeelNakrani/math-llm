# Kaggle Notebook Setup

## Deliverables
- The core logic mapped in `solvers/` and `experiments/` must be importable in your Kaggle Notebook.
- In Kaggle, we recommend using their GitHub integration to clone the repo, or zipping the directories and uploading them as a Kaggle Dataset called `aimo3-source-code`.

## Steps to Achieve Online Execution

1. **Create Notebook**: Go to the AIMO Competition page -> Code -> New Notebook.
2. **Setup Accelerator**: On the right-hand panel, set the Internet toggle to ON (needed to download weights from HuggingFace like `distilgpt2`), and select an Accelerator (GPU T4x2 or P100).
3. **Upload Codebase**: 
   - *Option A*: Drag & Drop this project folder into a Kaggle Dataset. Then attach the dataset to the notebook via "+ Add Data".
   - *Option B (Recommended)*: Connect your notebook to GitHub via "File" > "Link to GitHub".
4. **Understand Data Input**: The Kaggle automated test loop operates on `/kaggle/input/predictive-mathematical-olympiad/`. Wait for the competition rules to outline if it expects submission.csv generation or via their AI Evaluation API.
5. **Execution Cell Example**: 
   ```python
   import sys
   import os

   # Point to where your solvers code lives either from git or dataset
   sys.path.append("/kaggle/working/repo-name") # Change based on setup

   from experiments.evaluation import EvalLogger
   from solvers.zero_shot_baseline import DEFAULT_MODEL_NAME, load_text_generation_model, _build_zero_shot_prompt, _extract_final_answer

   # Standard kaggle structure
   import pandas as pd

   # Example data path
   test_df = pd.read_csv('/kaggle/input/predictive-mathematical-olympiad/train.csv').head()

   # Initialize logger and model
   logger = EvalLogger(log_dir="/kaggle/working/outputs")
   model = load_text_generation_model(DEFAULT_MODEL_NAME)

   submission = []
   for idx, row in test_df.iterrows():
       problem_id = row['id']
       latex_problem = row['problem']
       
       prompt = _build_zero_shot_prompt(latex_problem)
       raw_response = model.generate(prompt, max_new_tokens=256)
       pred = _extract_final_answer(raw_response)
       
       submission.append({'id': problem_id, 'answer': pred if pred is not None else 0})

   pd.DataFrame(submission).to_csv('/kaggle/working/submission.csv', index=False)
   ```
