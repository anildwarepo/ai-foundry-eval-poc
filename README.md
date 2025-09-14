# Azure AI Foundry Evaluation POC

## Prerequisites

- Azure AI Foundry resource and project
- Azure OpenAI resource with a **gpt-4o** deployment (gpt-5 is **not** supported yet)
- Python **3.11+**
- Dependencies installed: `pip install -r requirements.txt`
- Azure CLI login: `az login`
- **Azure AI User** role assigned to your user on the Foundry resource
- A configured `.env` file based on `.env.sample`

## Setup

1. Clone the repository

   ```bash
   git clone https://github.com/yourusername/ai-foundry-eval-poc.git
   cd ai-foundry-eval-poc
   ```

2. Create and activate a virtual environment (optional but recommended)

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install the required packages

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.sample` to `.env` and fill in the required values

   ```bash
   cp .env.sample .env
   ```

5. Update `data_folder` with your dataset and ensure it’s in the correct format, then (optionally) clean files:

   ```bash
   python clean_eval_data_files.py
   ```

6. Run the main script to evaluate the model

   ```bash
   python run_evaluations_aoai_graders.py
   ```

7. Check the results in **Azure AI Foundry → Evaluations**.

## Notes

- Ensure your dataset is properly formatted and cleaned before running evaluations.
- Monitor Azure AI Foundry for any issues or errors during the evaluation process.

![user logs](image.png)
