# Institutional Stock Analysis Committee

## Overview
The **Institutional Stock Analysis Committee** is a sophisticated multi-agent AI system engaged in deep-dive fundamental and geopolitical analysis for stock investment. Powered by [crewAI](https://crewai.com), this project simulates a high-level hedge fund investment committee where specialized agents collaborate to produce a comprehensive **Investment Dossier**.

Unlike simple summarization tools, this crew employs distinct personas—from a cynical forensic accountant to a geopolitical strategist—to rigorously debate and analyze a specific stock ticker (`stock_ticker`) before reaching a final Buy/Sell/Hold recommendation.

## The Crew (Agents)
The system is composed of five specialized agents, each with a unique perspective and mandate:

1.  **Senior Geopolitical Strategist**:
    *   **Role**: Investigates global political risks, trade wars, sanctions, and supply chain vulnerabilities.
    *   **Focus**: Locates manufacturing hubs, analyzes exposure to geopolitical friction (e.g., US/China trade restrictions), and assesses raw material security.
    *   **Output**: Geopolitical Risk Matrix.

2.  **Chief Macroeconomist**:
    *   **Role**: Analyzes the broader economic environment.
    *   **Focus**: Interest rates, inflation trends, GDP growth, and sector rotation. Determines if the "macro tide" is rising or falling for the specific industry.
    *   **Output**: Macro Impact Report.

3.  **Forensic Accountant**:
    *   **Role**: Audits the financial health of the company with a skeptical eye.
    *   **Focus**: Free Cash Flow, Debt-to-Equity ratios, Profit Margins, and Insider Trading activity. Looks for red flags and discrepancies.
    *   **Output**: Financial Health Scorecard.

4.  **Competitive Intelligence Officer**:
    *   **Role**: Maps the competitive landscape and threats.
    *   **Focus**: Competitor analysis, patent filings, disruptive technologies, and market share shifts. Identifies the "Moat" and existential threats.
    *   **Output**: Competitive Landscape Analysis.

5.  **Chief Investment Officer (CIO)**:
    *   **Role**: The decision-maker.
    *   **Focus**: Synthesizes all reports into a single, cohesive narrative. Weighs risks vs. rewards to make the final call.
    *   **Output**: The Final **Investment Dossier** (Buy/Sell/Hold).

## Prerequisites
-   **Python**: >=3.10 <3.14
-   **UV**: Recommended for dependency management (or pip).
-   **API Keys**:
    -   `OPENAI_API_KEY`: For the LLM (default: gpt-4o-mini).
    -   `SERPLY_API_KEY`: For web search capabilities (used by research agents).

## Installation

1.  **Install UV** (if not already installed):
    ```bash
    pip install uv
    ```

2.  **Install Dependencies**:
    Navigate to the project root and run:
    ```bash
    crewai install
    ```

3.  **Configure Environment**:
    Create a `.env` file in the root directory and add your keys:
    ```env
    OPENAI_API_KEY=your_openai_key_here
    SERPLY_API_KEY=your_serply_key_here
    ```

## Usage

To run the crew and analyze a stock:

1.  **Edit the Input**:
    Open `src/institutional_stock_analysis_committee/main.py` and update the `stock_ticker` in the `inputs` dictionary:
    ```python
    def run():
        inputs = {
            'stock_ticker': 'NVDA' # Example: NVIDIA
        }
        InstitutionalStockAnalysisCommitteeCrew().crew().kickoff(inputs=inputs)
    ```

2.  **Run the Crew**:
    ```bash
    crewai run
    ```

The agents will begin their research, and the final output will be generated as a comprehensive markdown report (the Investment Dossier).

## Customization
-   **Agents**: Modify `src/institutional_stock_analysis_committee/config/agents.yaml` to tweak agent personas or goals.
-   **Tasks**: Modify `src/institutional_stock_analysis_committee/config/tasks.yaml` to change the specific questions the agents ask.
-   **Logic**: Update `src/institutional_stock_analysis_committee/crew.py` to change the LLM model, add new tools, or adjust the process (e.g., from sequential to hierarchical).

## Support
For support with CrewAI, visit the [official documentation](https://docs.crewai.com).
