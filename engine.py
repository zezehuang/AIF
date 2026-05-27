import os
import asyncio
from typing import Dict, Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from openai import AsyncOpenAI

app = FastAPI(title="AlphaSynthesis Layer 1 Engine")

# Initialize Async OpenAI Client (Ensure OPENAI_API_KEY is in your environment variables)
client = AsyncOpenAI(api_key=os.environ.get("OPENAI_API_KEY", "mock-key-if-testing"))

# --- 1. DEFINE STRUCURED AI OUTPUT SCHEMAS ---
class VectorAnalysis(BaseModel):
    sentiment_score: float = Field(..., description="Sentiment score from -1.0 (Very Bearish) to 1.0 (Very Bullish)")
    status_tag: str = Field(..., description="Short tag e.g., 'NLP Vector Active', 'Surging Input'")
    extraction_summary: str = Field(..., description="A 1-2 sentence hyper-dense distillation of the vector's data.")

class FundamentalSynthesis(BaseModel):
    unified_thesis: str = Field(..., description="Comprehensive macro-to-micro synthesized investment thesis.")
    ai_signal: str = Field(..., description="Overall conviction level: Strong Bullish, Neutral, Bearish, etc.")
    confidence_score: float = Field(..., description="Overall system confidence score percentage (0.0 to 100.0)")
    
    # The 7 Core Vectors Required by Layer 1
    earnings_calls: VectorAnalysis
    sec_filings: VectorAnalysis
    investor_presentations: VectorAnalysis
    news_sentiment: VectorAnalysis
    supply_chain_signals: VectorAnalysis
    macro_data: VectorAnalysis
    industry_trends: VectorAnalysis

# --- 2. RAW DATA INGESTION SIMULATOR (Layer 1 Inputs) ---
def fetch_raw_vector_data(ticker: str) -> Dict[str, str]:
    """
    In production, this function connects to your web scrapers, SEC EDGAR parsers,
    Bloomberg/Reuters terminal APIs, and alternative data pipelines.
    """
    # Simulated raw unstructured pull for NVDA as an example
    return {
        "earnings_transcript": "CEO noted 30% sequential growth expected next quarter. Headwinds in lagging consumer lines offset by infinite demand for next-gen B200 clusters. Gross margins stable at 75%.",
        "sec_filing_10q": "Note 4: Unearned revenue under deferred cloud infrastructure execution agreements rose by $1.2B. R&D spending capitalized at an aggressive rate.",
        "investor_deck_slides": "Slide 14: Targeting 35% CAGR in autonomous robotics and edge-computing enterprise segments by late 2026. TAM expanded by $100B.",
        "news_media_stream": "Geopolitical tensions threaten chip export restrictions to East Asian markets causing temporary pre-market volatility. Institutional accumulation noted at support levels.",
        "supply_chain_alt_data": "Sub-tier foundry inventory levels dropped 14% month-over-month. Equipment lead times extended to 11 months, verifying high demand velocity.",
        "macro_economic_data": "Fed hints at sticky inflation metrics requiring rates to stay higher for longer. Core CPI remains at 3.1%, flattening retail purchasing power indexes.",
        "industry_competitive_overlay": "Hyperscaler cloud CapEx tracking up 22% year-over-year. Competitors missing critical execution deadlines, causing localized market share migration to the incumbent."
    }

# --- 3. CORE ANALYSIS ROUTE ---
@app.get("/api/analyze/{ticker}", response_model=FundamentalSynthesis)
async def analyze_fundamental_layer(ticker: str):
    ticker = ticker.upper()
    
    # Step 1: Gather raw, disparate data across all 7 points
    try:
        raw_inputs = fetch_raw_vector_data(ticker)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to ingest raw data vectors: {str(e)}")

    # Step 2: Construct the financial reasoning prompt
    system_prompt = (
        "You are ALPHA_SYNTHESIS, an elite hedge fund quantitative AI. Your task is to ingest "
        "7 distinct, unstructured data streams for a stock ticker, identify cross-layer correlations, "
        "isolate noise from structural realities, and output a highly reliable structured synthesis matrix."
    )
    
    user_prompt = f"""
    Analyze the following raw fundamental data vectors for target ticker: {ticker}.
    
    VECTOR 1 (Earnings): {raw_inputs['earnings_transcript']}
    VECTOR 2 (SEC Filings): {raw_inputs['sec_filing_10q']}
    VECTOR 3 (Investor Decks): {raw_inputs['investor_deck_slides']}
    VECTOR 4 (News Stream): {raw_inputs['news_media_stream']}
    VECTOR 5 (Supply Chain): {raw_inputs['supply_chain_alt_data']}
    VECTOR 6 (Macro Context): {raw_inputs['macro_economic_data']}
    VECTOR 7 (Industry Trends): {raw_inputs['industry_competitive_overlay']}
    
    Synthesize these layers. Correlate claims from investor relations against cold hard truths in the supply chain and SEC footnotes.
    """

    # Step 3: Execute LLM reasoning with guaranteed structured output matching our UI
    try:
        response = await client.beta.chat.completions.parse(
            model="gpt-4o", # Using gpt-4o for complex financial reasoning & structured output support
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format=FundamentalSynthesis, # Enforces strict JSON Schema matching our Pydantic model
            temperature=0.2 # Lower temperature ensures analytical consistency over creative prose
        )
        
        # Step 4: Extract and return the parsed JSON response
        return response.choices[0].message.parsed

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI Synthesis Engine failure: {str(e)}")

# To run this server, execute the following command in your terminal:
# uvicorn engine.py:app --reload