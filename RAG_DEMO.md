# RAG-Style IPO Filing Preview Demo

**IT Altitudes Inc. | Preview-only educational demonstration**

This example demonstrates a lightweight retrieval-augmented workflow over the 50-row public preview:

1. **Retrieve:** TF-IDF lexical similarity ranks preview records against a question or search phrase.
2. **Augment:** The top records and their SEC filing links are assembled as source context.
3. **Generate (optional):** The OpenAI Responses API can draft an answer constrained to those retrieved records and asked to cite them as `[R1]`, `[R2]`, etc.

This is a lightweight local retrieval example, not a production RAG system, vector database, semantic embedding index, or full-corpus search engine.

## Setup

```bash
pip install -r requirements.txt
```

Retrieval only (no API key required):

```bash
python rag_ipo_demo.py "Find recent manufacturing company filings" --top-k 5
```

Optional answer synthesis:

**Windows PowerShell**

```powershell
$env:OPENAI_API_KEY="your-api-key"
python rag_ipo_demo.py "Which manufacturing filings are in the retrieved sample?" --generate
```

**macOS / Linux**

```bash
export OPENAI_API_KEY="your-api-key"
python rag_ipo_demo.py "Which manufacturing filings are in the retrieved sample?" --generate
```

Optional model override:

```bash
export OPENAI_MODEL="gpt-6.2-astra"
```

Never commit API keys to GitHub. When `--generate` is used, retrieved preview text is sent to OpenAI for answer generation. Review your organization's data-handling requirements before enabling this feature.

## Example questions

- `Find 2026 filings in Services`
- `Show manufacturing companies filed in July 2026`
- `Find Data I/O Corp`
- `Find filings in Finance Insurance and Real Estate`

## Data and limitations

- Source file: `IPO_Dataset_50_Row_Buyer_Preview.csv`
- Corpus size: 50 preview rows only
- Search method: scikit-learn TF-IDF unigram/bigram lexical similarity
- The ranking score is a text-relevance score, not a confidence or probability.
- Retrieval cannot discover information absent from the preview's five fields.
- The demo cannot establish that a registration filing resulted in a completed IPO.
- SEC filing links should be checked at source for authoritative details.
- Generated responses can still be wrong; inspect retrieved records and original filings.

The full 5,000-record buyer kit is not included in this public demo corpus.
