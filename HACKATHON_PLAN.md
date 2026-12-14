# Hackathon Solution Plan

## Challenge

**Domain:** Retail / E-commerce  
**Problem statement:** 4  
**Title:** AI-Powered Customer Journey Friction Detection and Recovery Assistant

### Problem summary

E-commerce customers may abandon purchases because of friction such as unclear product information, delivery uncertainty, payment failures, poor recommendations, or post-purchase concerns. Businesses may observe drop-offs without understanding their causes or knowing what action to take.

### Expected outcome from the supplied statement

The solution should:
- identify customer-journey friction points;
- connect customer behavior with likely business causes;
- explain findings in a way business users can understand;
- recommend practical recovery actions;
- optionally support journey risk indicators, recommendations, assisted responses, and workflow triggers.

### Data types named in the supplied statement

Clickstream events, cart activity, payment logs, product details, customer feedback, support tickets, order status data, chat transcripts, and synthetic customer data.

Potential preprocessing includes sessionization, anonymizing customer identifiers, feedback-theme classification, and event-sequence cleaning.

## Product proposal

Build a compact **Customer Journey Friction & Recovery Dashboard**. A business user can load a sample dataset, inspect journey drop-offs, see evidence-backed friction findings, review likely causes and confidence/limitations, and view recommended recovery actions.

This is a proposed MVP design, not an additional official requirement.

## MVP scope for a 3-hour hackathon

### Must-have
1. Load a clearly documented sample/synthetic dataset.
2. Reconstruct or summarize customer journeys from timestamped events.
3. Detect observable friction signals, at minimum:
   - payment failure;
   - cart abandonment / checkout drop-off;
   - delivery delay or uncertainty when represented in data;
   - negative feedback/support concern when represented in data.
4. Show counts/rates and affected journey stages.
5. Show evidence for every detected issue (event, feedback, or order field).
6. Recommend a practical recovery action mapped to the detected issue.
7. Provide a working dashboard and a reproducible demo path.

### Stretch goals (only after must-have works)
- abandonment-risk model, if usable labels and enough representative examples exist;
- feedback theme/sentiment analysis;
- customer segment comparison;
- downloadable report or recovery queue.

### Explicitly out of scope for the first 3 hours
- microservices;
- production payment or order integrations;
- real customer outreach or automated discounts;
- claims of causal proof from correlation;
- an LLM dependency that prevents the app from running without credentials;
- complex deep-learning models without suitable data and evaluation.

## Proposed architecture

Use a single Python application to minimize integration overhead.

```text
CSV / Synthetic Events / Optional Feedback
                 |
                 v
        Data Validation & Cleaning
                 |
                 v
       Session / Journey Aggregation
                 |
                 v
       Friction Detection Rules
          |              |
          v              v
   Evidence Records   Optional NLP/ML
          |              |
          +-------+------+
                  v
       Recovery Recommendation Mapper
                  |
                  v
        Streamlit Dashboard
       KPIs / Journey / Findings /
       Evidence / Recommended Actions
```

### Proposed technology choices

| Layer | Proposed choice | Reason / caveat |
|---|---|---|
| Language | Python | All three members are comfortable with Python. |
| UI | Streamlit | Fast single-app dashboard development. |
| Data processing | pandas, NumPy | Event cleaning and aggregation. |
| Charts | Plotly | Interactive business visualizations. |
| Baseline detection | Transparent Python rules | Works with small or synthetic data and is explainable. |
| Optional ML | scikit-learn | Use only if labels/data support a meaningful evaluation. |
| Optional text analysis | TF-IDF / lightweight sentiment or theme rules | Use only if feedback text is present and time permits. |
| Persistence | CSV initially; SQLite only if needed | Avoid database setup unless it adds clear value. |
| Tests | pytest | Small unit tests for parsing, detection, and recommendations. |

These are recommendations, not organizer-mandated technologies. Confirm any separate event rules, deployment requirements, or restrictions with the organizers.

## Critical integrity rules

- Clearly label synthetic/demo data as synthetic.
- Never present a rule-based risk score as a trained ML prediction.
- Do not claim a customer abandoned because of a specific cause unless the event data supports it. Use labels such as "observed signal" and "possible contributing factor".
- Show the evidence behind every finding.
- Do not claim conversion uplift or recovered revenue without measured experiment results.
- Anonymize customer identifiers in demo outputs.
- Keep the app usable without external API keys or internet access; internet may be used for installation/research but must not be a runtime dependency for the core demo.

## Three-hour execution schedule

| Elapsed time | Target |
|---|---|
| 0–15 min | Confirm rules, agree schema, assign files, create a tiny end-to-end sample |
| 15–45 min | Data loading/validation and first friction detector |
| 45–85 min | Journey aggregation, evidence records, recovery mapping |
| 85–125 min | Dashboard and integration |
| 125–155 min | Tests, bug fixes, and realistic demo data |
| 155–175 min | Demo rehearsal and explanation |
| 175–180 min | Freeze changes and submit |

## Definition of done

- The app launches from documented commands in a clean environment.
- A sample dataset loads successfully.
- At least two friction types are detected with visible supporting evidence.
- Each finding maps to a practical recovery suggestion.
- Dashboard metrics reconcile with the underlying sample records.
- Tests for core detection and recommendation logic pass.
- The demo clearly distinguishes observed evidence, inferred causes, and optional model outputs.
- Known limitations and synthetic-data use are disclosed.

## Open questions to confirm with organizers

- Are there required deliverable formats, hosting rules, or a prescribed tech stack?
- Is external API use permitted, and are there restrictions on public datasets?
- Are there judging criteria or scoring weights beyond the supplied solution expectations?
- Must the solution be deployed, or is a local live demo acceptable?
