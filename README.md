# LangGraph Workflows

A collection of Jupyter notebooks, a Streamlit chatbot app, and LangSmith tracing examples exploring core **LangGraph** and **LangChain** workflow patterns—from basic sequential chains to parallel execution, conditional branching, iterative refinement loops, state persistence, multi-turn chat, RAG, and observability.

## Repository Contents

### 1. [`sequential/`](./sequential)
Linear `StateGraph` workflows where nodes execute one after another.
- [`bmi_workflow.ipynb`](./sequential/bmi_workflow.ipynb) — Non-LLM two-step workflow (`BMIState`) that computes BMI (`calculate_bmi`) and assigns a category label (`label_bmi`).
- [`simple_llm_workflow.ipynb`](./sequential/simple_llm_workflow.ipynb) — Single-node Q&A workflow (`llmState`) querying `ChatOpenAI` (`gpt-4o-mini`) via `llmqa`.
- [`prompt_chaining.ipynb`](./sequential/prompt_chaining.ipynb) — Two-step LLM prompt chain (`blogState`) that drafts a blog outline (`create_outline`) and expands it into a full blog post (`create_blog`).

### 2. [`Parellel/`](./Parellel)
Fan-out / fan-in workflows where independent nodes execute concurrently before merging into a final node.
- [`simple_parallel_workflow.ipynb`](./Parellel/simple_parallel_workflow.ipynb) — Non-LLM parallel workflow (`bState`) computing cricket batting stats (`calculate_sr`, `calculate_bpb`, `calculate_bp`) in parallel and combining them in `summary`.
- [`parallelization_workflow.ipynb`](./Parellel/parallelization_workflow.ipynb) — Parallel essay evaluator (`upState`) using `gpt-4o-mini` with Pydantic structured output (`eval_schema`) across `evaluate_language`, `evaluate_analysis`, and `evaluate_thought`, accumulating scores with `operator.add` before `final_evaluation`.

### 3. [`conditional workflows/`](./conditional%20workflows)
Workflows using `add_conditional_edges` to route execution dynamically based on state.
- [`non_llm_based_workflow.ipynb`](./conditional%20workflows/non_llm_based_workflow.ipynb) — Quadratic equation solver (`quadState`) that computes the discriminant (`calc_d`) and branches via `check_condition` to `real_roots`, `repeated_roots`, or `no_real_roots`.
- [`llm_based_workflow.ipynb`](./conditional%20workflows/llm_based_workflow.ipynb) — Customer review handler (`reviewState`) using structured outputs (`senti_schema`, `diagnosis_schema`) to detect sentiment (`find_sentiment`) and route via `check_sentiment` to either `positive_response` or `run_diagnosis` → `negative_response`.

### 4. [`iterative workflows/`](./iterative%20workflows)
Cyclic graphs that loop until quality criteria or iteration limits are met.
- [`post_generator.ipynb`](./iterative%20workflows/post_generator.ipynb) — Tweet generator–evaluator–optimizer loop (`tweetState`) combining `gpt-4o` (`generate`, `optimize`) and `gpt-4o-mini` with structured `tweeteval` (`evaluate`), looping via `route_evaluation` until `Approved` or `max_iter` is reached.

### 5. [`persistence/`](./persistence)
Checkpointing and state history inspection across graph executions.
- [`persistence.ipynb`](./persistence/persistence.ipynb) — Joke generator and explainer (`jokeState`) configured with `InMemorySaver` and `thread_id`, demonstrating `get_state` and `get_state_history`.

### 6. [`chatbot/`](./chatbot)
Stateful multi-turn chatbot built with LangGraph's `add_messages` reducer and `MemorySaver` checkpointer, plus a Streamlit UI.
- [`chatbot.ipynb`](./chatbot/chatbot.ipynb) — Interactive CLI chatbot prototype (`chatState`, `chat_node`, `MemorySaver`, `gpt-4o-mini`) with `thread_id`-based conversation memory.
- [`langgraph_backend.py`](./chatbot/langgraph_backend.py) — Compiled LangGraph chatbot backend (`chatbot`) exported as an importable Python module.
- [`streamlit_frontend.py`](./chatbot/streamlit_frontend.py) — Streamlit chat interface (`st.chat_message`, `st.chat_input`, `st.session_state`) connected to `langgraph_backend.py` using `chatbot.invoke`.
- [`streamlit_frontend_streaming.py`](./chatbot/streamlit_frontend_streaming.py) — Streaming Streamlit chat interface using `chatbot.stream(..., stream_mode="messages")` and `st.write_stream` for real-time token output.
- [`streamlit_frontend_threading.py`](./chatbot/streamlit_frontend_threading.py) — Multi-thread Streamlit chat interface with sidebar **New Chat** (`uuid4` thread IDs), conversation history switching via `chatbot.get_state(...)`, and real-time token streaming.
- [`chatabot with database/`](./chatbot/chatabot%20with%20database) — SQLite-persisted version of the multi-thread chatbot so conversations survive app restarts:
  - [`langgraph_backend.py`](./chatbot/chatabot%20with%20database/langgraph_backend.py) — `SqliteSaver` checkpointer backed by `chatbot.db` and `retrieve_all_threads()` helper.
  - [`streamlit_frontend_db.py`](./chatbot/chatabot%20with%20database/streamlit_frontend_db.py) — Streamlit UI loading persisted threads from SQLite on startup with streaming responses.

### 7. [`langsmith/`](./langsmith)
LangSmith observability, `@traceable` spans, RAG tracing, ReAct agents, and traced LangGraph execution.
- [`1_simple_llm_call.py`](./langsmith/1_simple_llm_call.py) — Single-step LCEL chain (`PromptTemplate | ChatOpenAI | StrOutputParser`) traced in LangSmith.
- [`2_sequential_chain.py`](./langsmith/2_sequential_chain.py) — Two-step sequential LCEL chain generating a report and a 5-point summary (`gpt-4o-mini`).
- [`3_rag_v1.py`](./langsmith/3_rag_v1.py) — Basic PDF RAG pipeline over `islr.pdf` using `PyPDFLoader`, `RecursiveCharacterTextSplitter`, `OpenAIEmbeddings` (`text-embedding-3-small`), and `FAISS`.
- [`3_rag_v2.py`](./langsmith/3_rag_v2.py) — Adds LangSmith `@traceable` spans (`load_pdf`, `split_documents`, `build_vectorstore`, `setup_pipeline`) and named query runs (`pdf_rag_query`).
- [`3_rag_v3.py`](./langsmith/3_rag_v3.py) — Groups index setup and QA under a single root `@traceable(name="pdf_rag_full_run")` trace with `tags`.
- [`3_rag_v4.py`](./langsmith/3_rag_v4.py) — Adds SHA-256 PDF fingerprinting and persistent local FAISS index caching under `.indices/`.
- [`4_agent.py`](./langsmith/4_agent.py) — ReAct agent (`create_react_agent`, `AgentExecutor`, `hub.pull("hwchase17/react")`) with `DuckDuckGoSearchRun` and a custom `get_weather_data` tool.
- [`5_langgraph.py`](./langsmith/5_langgraph.py) — Parallel LangGraph essay evaluator (`UPSCState`, `EvaluationSchema`) combining `@traceable` node spans with run `tags` and `metadata`.

## Setup

1. Create and activate a Python virtual environment, then install dependencies:
   ```bash
   pip install langgraph langgraph-checkpoint-sqlite langchain langchain-community langchain-openai langchain-core langsmith faiss-cpu pypdf duckduckgo-search python-dotenv pydantic ipykernel streamlit
   ```
2. Add a `.env` file in the root directory with your OpenAI API key (and optional LangSmith tracing variables):
   ```env
   OPENAI_API_KEY=your_api_key_here
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_ENDPOINT=https://api.smith.langchain.com
   LANGCHAIN_API_KEY=your_langsmith_api_key_here
   LANGCHAIN_PROJECT=langsmith-demo
   ```
3. Open any notebook and select your Python kernel to run the cells, run any `langsmith/*.py` script, or launch any of the Streamlit chatbot UIs:
   ```bash
   python langsmith/5_langgraph.py

   streamlit run chatbot/streamlit_frontend.py
   # with real-time token streaming:
   streamlit run chatbot/streamlit_frontend_streaming.py
   # with multi-thread conversation history & sidebar switching:
   streamlit run chatbot/streamlit_frontend_threading.py
   # with SQLite-persisted conversation threads:
   streamlit run "chatbot/chatabot with database/streamlit_frontend_db.py"
   ```
